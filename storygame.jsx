import React, { useEffect, useRef } from 'react';
import Phaser from 'phaser';

class StoryScene extends Phaser.Scene {
  constructor() {
    super({ key: 'StoryScene' });
  }

  preload() {
    this.load.image('background', '/assets/background.png');
    this.load.image('character', '/assets/character.png');
  }

  create() {
    // Add background
    this.add.image(400, 300, 'background');
    
    // Add character
    const character = this.add.image(100, 400, 'character');
    
    // Story text
    const storyText = this.add.text(400, 100, 'Welcome to the Heritage Story!', {
      fontSize: '24px',
      fill: '#ffffff',
      backgroundColor: '#000000',
      padding: { x: 10, y: 5 }
    }).setOrigin(0.5);
    
    // Interactive elements
    const nextButton = this.add.text(400, 500, 'Next Part', {
      fontSize: '20px',
      fill: '#00ff00',
      backgroundColor: '#333333',
      padding: { x: 15, y: 10 }
    })
    .setOrigin(0.5)
    .setInteractive();
    
    nextButton.on('pointerdown', () => {
      this.scene.start('QuizScene');
    });
  }
}

class QuizScene extends Phaser.Scene {
  constructor() {
    super({ key: 'QuizScene' });
  }

  create() {
    this.add.text(400, 100, 'Quiz Time!', {
      fontSize: '32px',
      fill: '#ffffff'
    }).setOrigin(0.5);
    
    // Quiz implementation would go here
  }
}

const StoryGame = ({ setPoints }) => {
  const gameRef = useRef(null);

  useEffect(() => {
    const config = {
      type: Phaser.AUTO,
      width: 800,
      height: 600,
      parent: 'game-container',
      scene: [StoryScene, QuizScene],
      backgroundColor: '#2c3e50'
    };

    gameRef.current = new Phaser.Game(config);

    return () => {
      if (gameRef.current) {
        gameRef.current.destroy(true);
      }
    };
  }, []);

  return (
    <div className="story-game">
      <h2>Interactive Heritage Story</h2>
      <div id="game-container"></div>
    </div>
  );
};

export default StoryGame;