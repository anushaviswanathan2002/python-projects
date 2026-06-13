import { useState, useEffect, useCallback } from 'react';
import './App.css';

const EMOJI_PAIRS = ['🦋', '🐝', '🦊', '🐼', '🦄', '🐳', '🦉', '🦢', '🐙', '🦚', '🐠', '🦩'];

const DIFFICULTIES = {
  easy: { cols: 4, rows: 3, label: 'Easy' },
  medium: { cols: 4, rows: 4, label: 'Medium' },
  hard: { cols: 5, rows: 4, label: 'Hard' },
  expert: { cols: 6, rows: 4, label: 'Expert' },
};

function shuffleArray(array) {
  const newArray = [...array];
  for (let i = newArray.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [newArray[i], newArray[j]] = [newArray[j], newArray[i]];
  }
  return newArray;
}

function createCards(difficulty) {
  const { rows, cols } = DIFFICULTIES[difficulty];
  const pairCount = (rows * cols) / 2;
  const selectedEmojis = EMOJI_PAIRS.slice(0, pairCount);
  const cardPairs = selectedEmojis.flatMap((emoji, index) => [
    { id: index * 2, emoji, pairId: index },
    { id: index * 2 + 1, emoji, pairId: index },
  ]);
  return shuffleArray(cardPairs).map(card => ({ ...card, isFlipped: false, isMatched: false }));
}

function formatTime(seconds) {
  const mins = Math.floor(seconds / 60);
  const secs = seconds % 60;
  return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
}

function Card({ card, onClick, disabled, index }) {
  return (
    <div
      className={`card ${card.isFlipped || card.isMatched ? 'flipped' : ''} ${card.isMatched ? 'matched' : ''}`}
      onClick={() => !disabled && !card.isFlipped && !card.isMatched && onClick(card.id)}
      style={{ '--delay': `${index * 30}ms` }}
    >
      <div className="card-inner">
        <div className="card-front">
          <span className="card-emoji">{card.emoji}</span>
        </div>
        <div className="card-back">
          <span className="card-symbol">?</span>
        </div>
      </div>
    </div>
  );
}

function VictoryModal({ score, moves, accuracy, time, onPlayAgain }) {
  return (
    <div className="modal-overlay">
      <div className="modal">
        <div className="confetti">
          {[...Array(20)].map((_, i) => (
            <div key={i} className="confetti-piece" style={{ '--i': i }} />
          ))}
        </div>
        <h2>You Win!</h2>
        <div className="final-score">{score.toLocaleString()}</div>
        <div className="final-label">Points</div>
        <div className="stats-grid">
          <div className="stat">
            <span className="stat-value">{moves}</span>
            <span className="stat-label">Moves</span>
          </div>
          <div className="stat">
            <span className="stat-value">{accuracy}%</span>
            <span className="stat-label">Accuracy</span>
          </div>
          <div className="stat">
            <span className="stat-value">{formatTime(time)}</span>
            <span className="stat-label">Time</span>
          </div>
        </div>
        <button className="btn-primary" onClick={onPlayAgain}>Play Again</button>
      </div>
    </div>
  );
}

export default function App() {
  const [difficulty, setDifficulty] = useState('medium');
  const [cards, setCards] = useState([]);
  const [flippedCards, setFlippedCards] = useState([]);
  const [score, setScore] = useState(0);
  const [moves, setMoves] = useState(0);
  const [matches, setMatches] = useState(0);
  const [time, setTime] = useState(0);
  const [isPlaying, setIsPlaying] = useState(false);
  const [gameOver, setGameOver] = useState(false);
  const [lastFlipTime, setLastFlipTime] = useState(null);

  const totalPairs = (DIFFICULTIES[difficulty].rows * DIFFICULTIES[difficulty].cols) / 2;
  const accuracy = moves > 0 ? Math.round((matches / moves) * 100) : 100;

  useEffect(() => {
    let interval;
    if (isPlaying && !gameOver) {
      interval = setInterval(() => setTime(t => t + 1), 1000);
    }
    return () => clearInterval(interval);
  }, [isPlaying, gameOver]);

  useEffect(() => {
    setCards(createCards(difficulty));
  }, [difficulty]);

  useEffect(() => {
    if (matches === totalPairs && totalPairs > 0) {
      setGameOver(true);
      setIsPlaying(false);
    }
  }, [matches, totalPairs]);

  const startGame = () => {
    setCards(createCards(difficulty));
    setFlippedCards([]);
    setScore(0);
    setMoves(0);
    setMatches(0);
    setTime(0);
    setIsPlaying(true);
    setGameOver(false);
    setLastFlipTime(null);
  };

  const handleCardClick = useCallback((cardId) => {
    if (!isPlaying) {
      setIsPlaying(true);
    }

    const clickedCard = cards.find(c => c.id === cardId);
    if (!clickedCard || clickedCard.isMatched) return;

    if (flippedCards.length === 0) {
      setLastFlipTime(Date.now());
    }

    setCards(prev => prev.map(c => c.id === cardId ? { ...c, isFlipped: true } : c));
    setFlippedCards(prev => [...prev, cardId]);
  }, [cards, flippedCards, isPlaying]);

  useEffect(() => {
    if (flippedCards.length === 2) {
      const [first, second] = flippedCards;
      const firstCard = cards.find(c => c.id === first);
      const secondCard = cards.find(c => c.id === second);

      setMoves(m => m + 1);

      if (firstCard.pairId === secondCard.pairId) {
        let bonus = 100;
        if (lastFlipTime && Date.now() - lastFlipTime < 2000) {
          bonus += 50;
        }
        setScore(s => s + bonus);
        setMatches(m => m + 1);
        setCards(prev => prev.map(c => 
          c.id === first || c.id === second ? { ...c, isMatched: true } : c
        ));
        setFlippedCards([]);
      } else {
        setScore(s => Math.max(0, s - 5));
        setTimeout(() => {
          setCards(prev => prev.map(c => 
            c.id === first || c.id === second ? { ...c, isFlipped: false } : c
          ));
          setFlippedCards([]);
        }, 1000);
      }
    }
  }, [flippedCards, cards, lastFlipTime]);

  return (
    <div className="app">
      <header className="header">
        <h1>MEMORY</h1>
        <div className="header-stats">
          <div className="stat-item">
            <span className="stat-label">Difficulty</span>
            <span className="difficulty-badge">{DIFFICULTIES[difficulty].label}</span>
          </div>
          <div className="stat-item">
            <span className="stat-label">Time</span>
            <span className="stat-value">{formatTime(time)}</span>
          </div>
          <div className="stat-item">
            <span className="stat-label">Score</span>
            <span className="stat-value">{score.toLocaleString()}</span>
          </div>
        </div>
      </header>

      <div className="game-info">
        <div className="info-item">Moves: <strong>{moves}</strong></div>
        <div className="info-item">Matches: <strong>{matches}/{totalPairs}</strong></div>
        <div className="info-item">Accuracy: <strong>{accuracy}%</strong></div>
      </div>

      <div className="board-wrapper">
        <div 
          className="board"
          style={{ 
            gridTemplateColumns: `repeat(${DIFFICULTIES[difficulty].cols}, 1fr)`,
            gridTemplateRows: `repeat(${DIFFICULTIES[difficulty].rows}, 1fr)`
          }}
        >
          {cards.map((card, index) => (
            <Card
              key={card.id}
              card={card}
              index={index}
              onClick={handleCardClick}
              disabled={flippedCards.length >= 2}
            />
          ))}
        </div>
      </div>

      <div className="controls">
        <div className="difficulty-selector">
          {Object.entries(DIFFICULTIES).map(([key, { label }]) => (
            <button
              key={key}
              className={`diff-btn ${difficulty === key ? 'active' : ''}`}
              onClick={() => { setDifficulty(key); setIsPlaying(false); setGameOver(false); }}
            >
              {label}
            </button>
          ))}
        </div>
        <button className="btn-primary" onClick={startGame}>
          {isPlaying ? 'New Game' : 'Start Game'}
        </button>
      </div>

      {gameOver && (
        <VictoryModal 
          score={score} 
          moves={moves} 
          accuracy={accuracy} 
          time={time}
          onPlayAgain={startGame}
        />
      )}
    </div>
  );
}
