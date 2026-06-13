# Memory Game — Specification

## Project Overview
- **Type**: Interactive card-matching memory game
- **Core functionality**: Players flip cards to find matching pairs, testing their memory recall
- **Target users**: Casual gamers of all ages

## Visual & Rendering Specification

### Scene Setup
- Single-page application with centered game board
- Responsive grid layout adapting to difficulty level
- Dark theme with vibrant accent colors

### Color Palette
- **Background**: Deep charcoal `#0f0f0f` with subtle noise texture
- **Card backs**: Gradient from `#6366f1` to `#8b5cf6` (indigo to violet)
- **Card fronts**: Dynamic colors based on emoji pairs
- **Accents**: Neon glow effects on matched pairs
- **Text**: Off-white `#f5f5f5` with subtle shadows

### Typography
- **Primary font**: "Outfit" (Google Fonts) — geometric, modern sans-serif
- **Fallback**: system-ui, sans-serif
- **Title**: 700 weight, 2.5rem
- **Score/Stats**: 600 weight, 1.1rem
- **Buttons**: 600 weight, 1rem

### Card Design
- Rounded corners (12px)
- Box shadow for depth
- Smooth 3D flip animation (0.6s)
- Scale effect on hover (1.05x)
- Glow effect on matched cards

### Animations
- **Card flip**: 3D rotateY transform with backface-visibility
- **Match found**: Pulse + glow animation
- **Mismatch**: Subtle shake before flipping back
- **Game complete**: Confetti-style celebration animation

## Game Mechanics Specification

### Difficulty Levels
| Level | Grid | Pairs | Time (est) |
|-------|------|-------|------------|
| Easy | 4×3 | 6 | ~2 min |
| Medium | 4×4 | 8 | ~3 min |
| Hard | 5×4 | 10 | ~4 min |
| Expert | 6×4 | 12 | ~5 min |

### Scoring System
- **Base points**: 100 per match
- **Speed bonus**: +50 if matched within 2 seconds of first card flip
- **Move penalty**: -5 points per failed attempt
- **Final score**: Sum of all match bonuses minus penalties

### Game Flow
1. User selects difficulty level
2. Cards shuffle and appear face-down
3. Player clicks first card (flips face-up)
4. Player clicks second card (flips face-up)
5. If match: cards stay up, score increases
6. If no match: cards flip back after 1 second delay
7. Game ends when all pairs found
8. Display final score with option to play again

### Emoji Pairs (12 unique pairs)
🦋 🐝 🦊 🐼 🦄 🐳 🦉 🦢 🐝 🦋 🐙 🦚 🐠 🦩 🐢 🦔 🦕 🐍 🦎 🐊 🦈 🐬 🦭 🐋

## Interaction Specification

### User Controls
- **Mouse click**: Flip cards
- **Touch tap**: Mobile-friendly card flipping
- **Difficulty selector**: Dropdown or button group
- **New Game button**: Restart with current settings
- **Play Again button**: Appears on game completion

### Audio Feedback (CSS-only visual fallback)
- Match sound: Visual pulse effect
- Mismatch: Visual shake effect
- Victory: Celebration animation

## UI Components

### Header Section
- Game title "MEMORY"
- Current difficulty badge
- Timer display (MM:SS format)
- Current score display

### Game Board
- CSS Grid layout
- Cards with 8px gap
- Minimum card size: 80×80px
- Maximum card size: 120×120px

### Stats Panel
- Moves counter
- Matches found (X/Y)
- Accuracy percentage

### Footer Controls
- Difficulty selector
- New Game button

### Victory Modal
- "You Win!" message
- Final score display
- Stats summary (moves, accuracy, time)
- Play Again button

## Technical Requirements

### Dependencies
- React 18+ with hooks
- Vite for bundling
- CSS Modules or styled-components
- Framer Motion for animations (optional, can use CSS)

### Performance Targets
- Initial load: < 1 second
- Card flip animation: 60fps
- Responsive layout: < 100ms reflow

## Acceptance Criteria

1. ✅ Cards flip with smooth 3D animation
2. ✅ Matching pairs stay revealed with visual feedback
3. ✅ Non-matching pairs flip back after delay
4. ✅ Score updates correctly with bonuses/penalties
5. ✅ Timer counts up during gameplay
6. ✅ Difficulty levels change grid size appropriately
7. ✅ Victory modal appears when all pairs matched
8. ✅ Game can be restarted without page reload
9. ✅ Responsive design works on mobile and desktop
10. ✅ All animations run at 60fps without jank
