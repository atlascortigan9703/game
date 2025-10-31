import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Dashboard from './components/Dashboard';
import StoryGame from './components/StoryGame';
import QuizGame from './components/QuizGame';
import Leaderboard from './components/Leaderboard';
import Login from './components/Login';
import Navbar from './components/Navbar';
import './App.css';

function App() {
  const [user, setUser] = useState(null);
  const [points, setPoints] = useState(0);

  return (
    <Router>
      <div className="App">
        {user && <Navbar user={user} points={points} />}
        <Routes>
          <Route 
            path="/login" 
            element={<Login setUser={setUser} />} 
          />
          <Route 
            path="/dashboard" 
            element={
              <Dashboard 
                user={user} 
                points={points} 
                setPoints={setPoints} 
              />
            } 
          />
          <Route 
            path="/story" 
            element={<StoryGame setPoints={setPoints} />} 
          />
          <Route 
            path="/quiz" 
            element={<QuizGame setPoints={setPoints} />} 
          />
          <Route 
            path="/leaderboard" 
            element={<Leaderboard />} 
          />
          <Route 
            path="/" 
            element={<Login setUser={setUser} />} 
          />
        </Routes>
      </div>
    </Router>
  );
}

export default App;