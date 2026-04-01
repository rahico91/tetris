# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A web-based Tetris game implemented as a single self-contained HTML file (`tetris.html`). No build tools, dependencies, or server required — open directly in any browser.

## Running the Game

```bash
open tetris.html
```

## Architecture

Everything lives in `tetris.html` as a single file with three sections:

- **CSS** (`<style>`) — dark theme layout using flexbox; two side panels flanking a central `<canvas>` board; an absolutely-positioned overlay for start/game-over screens.
- **HTML** — two `<canvas>` elements for the board (300×600px, 10×20 grid at 30px/cell) plus two smaller preview canvases (next piece, hold piece).
- **JavaScript** (`<script>`) — all game logic, no external libraries.

### Key constants & data
| Name | Purpose |
|------|---------|
| `COLS / ROWS / CELL` | Board dimensions (10 × 20 cells, 30 px each) |
| `COLORS[1..7]` | One color per tetromino type |
| `PIECES[1..7]` | Matrix definitions for all 7 tetrominoes |
| `SCORES[0..4]` | Points awarded for clearing 0–4 lines at once |

### Core functions
| Function | Role |
|----------|------|
| `createGrid()` | Returns a fresh 20×10 zero-filled array |
| `randomPiece()` | Spawns a random tetromino with spawn position |
| `rotateCW / rotateCCW` | Pure matrix rotation helpers |
| `collides(p, dx, dy, mat)` | Bounds + grid collision check |
| `wallKick(p, newMat)` | Tries offsets `[0,-1,1,-2,2]` to resolve rotation collisions |
| `lock()` | Merges active piece into grid, clears lines, updates score/level, spawns next |
| `clearLines()` | Scans bottom-up, splices full rows, prepends empty rows |
| `spawnPiece()` | Moves `nextPiece` → `piece`, generates new `nextPiece`, detects game over |
| `hold()` | Swaps active piece with hold slot (once per drop) |
| `calcGhost()` | Computes ghost piece Y by dropping until collision |
| `drawCell(ctx, x, y, colorId, alpha)` | Draws one cell with a highlight shine strip |
| `drawGrid()` | Clears canvas, draws grid lines, locked cells, ghost, active piece |
| `drawPreview(pCtx, pCanvas, id)` | Renders a tetromino centered in a small preview canvas |
| `update(time)` | RAF loop — accumulates `dropCounter`, triggers auto-drop or lock |
| `startGame()` | Resets all state and starts the RAF loop |
| `endGame()` | Stops the loop, shows game-over overlay |
| `togglePause()` | Pauses/resumes by stopping/restarting the RAF loop |

### Game loop
`requestAnimationFrame` → `update(time)` accumulates delta time into `dropCounter`. When `dropCounter >= dropInterval`, the piece drops one row (or locks if blocked). `dropInterval` starts at 1000 ms and decreases by 90 ms per level (floor 50 ms).

## Git & GitHub

- Remote: `https://github.com/rahico91/tetris` (branch `main`)
- Commit all meaningful changes with descriptive messages and push to keep GitHub in sync.
