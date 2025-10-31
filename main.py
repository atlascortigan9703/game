from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime

app = FastAPI(title="Heritage Learning Platform API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock database
users_db = {}
stories_db = {}
quizzes_db = {}
leaderboard_db = []

# Models
class User(BaseModel):
    id: str
    username: str
    email: str
    role: str = "student"
    points: int = 0
    badges: List[str] = []

class Story(BaseModel):
    id: str
    title: str
    content: str
    region: str
    language: str
    audio_url: Optional[str] = None

class Quiz(BaseModel):
    id: str
    title: str
    questions: List[dict]
    points: int

class LeaderboardEntry(BaseModel):
    user_id: str
    username: str
    points: int
    rank: int

# Routes
@app.get("/")
async def root():
    return {"message": "Heritage Learning Platform API"}

@app.post("/users/")
async def create_user(user: User):
    users_db[user.id] = user.dict()
    return user

@app.get("/users/{user_id}")
async def get_user(user_id: str):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]

@app.get("/stories/")
async def get_stories(region: Optional[str] = None, language: Optional[str] = None):
    stories = list(stories_db.values())
    if region:
        stories = [s for s in stories if s["region"] == region]
    if language:
        stories = [s for s in stories if s["language"] == language]
    return stories

@app.post("/stories/")
async def create_story(story: Story):
    stories_db[story.id] = story.dict()
    return story

@app.get("/quizzes/")
async def get_quizzes():
    return list(quizzes_db.values())

@app.post("/quizzes/")
async def create_quiz(quiz: Quiz):
    quizzes_db[quiz.id] = quiz.dict()
    return quiz

@app.post("/submit-quiz/{quiz_id}")
async def submit_quiz(quiz_id: str, user_id: str, score: int):
    if quiz_id not in quizzes_db:
        raise HTTPException(status_code=404, detail="Quiz not found")
    
    if user_id in users_db:
        users_db[user_id]["points"] += score
    
    return {"message": "Quiz submitted", "points_earned": score}

@app.get("/leaderboard/")
async def get_leaderboard():
    entries = []
    for user in users_db.values():
        entries.append({
            "user_id": user["id"],
            "username": user["username"],
            "points": user["points"]
        })
    
    entries.sort(key=lambda x: x["points"], reverse=True)
    
    for i, entry in enumerate(entries):
        entry["rank"] = i + 1
    
    return entries[:10]

# Initialize with sample data
@app.on_event("startup")
async def startup_event():
    # Sample stories
    sample_story = Story(
        id=str(uuid.uuid4()),
        title="The Legend of the Mountain Spirit",
        content="Long ago, in the mystical mountains...",
        region="Asia",
        language="English"
    )
    stories_db[sample_story.id] = sample_story.dict()
    
    # Sample quiz
    sample_quiz = Quiz(
        id=str(uuid.uuid4()),
        title="Folklore Knowledge Test",
        questions=[
            {
                "question": "What is the main theme of the story?",
                "options": ["Love", "Bravery", "Wisdom", "All of the above"],
                "correct_answer": 3
            }
        ],
        points=100
    )
    quizzes_db[sample_quiz.id] = sample_quiz.dict()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)