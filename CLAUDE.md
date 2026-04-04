# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This repo contains three independent projects:

| File / Folder | Description |
|---|---|
| `tetris.html` | Web-based Tetris game (single HTML file) |
| `task_tracker.html` | Browser-based task tracker UI (single HTML file) |
| `task_tracker.py` | Python Task dataclass (data model reference) |
| `pm_tasks/` | Standalone CLI task manager — has its own git repo |

---

## Tetris (`tetris.html`)

Single self-contained HTML file. Open directly in any browser:

```bash
open tetris.html
```

### Architecture
- **CSS** — dark theme, flexbox layout, two side panels flanking a central `<canvas>` board
- **HTML** — board canvas (300×600px, 10×20 grid at 30px/cell) + two preview canvases (next, hold)
- **JavaScript** — all game logic, no external libraries

### Key constants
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
| `drawGrid()` | Clears canvas, draws grid lines, locked cells, ghost, active piece |
| `update(time)` | RAF loop — accumulates `dropCounter`, triggers auto-drop or lock |
| `startGame()` | Resets all state and starts the RAF loop |
| `endGame()` | Stops the loop, shows game-over overlay |
| `togglePause()` | Pauses/resumes by stopping/restarting the RAF loop |

### Game loop
`requestAnimationFrame` → `update(time)` accumulates delta time into `dropCounter`. When `dropCounter >= dropInterval`, the piece drops one row (or locks if blocked). `dropInterval` starts at 1000 ms and decreases by 90 ms per level (floor 50 ms).

---

## Task Tracker UI (`task_tracker.html`)

Browser-based task manager. Open directly in any browser:

```bash
open task_tracker.html
```

Mirrors the `Task` data model in JavaScript. Persists tasks to `localStorage` — survives page refresh.

### Features
- Add tasks with title, priority (low/medium/high), and optional due date
- Filter by status (All / Todo / In Progress / Done)
- Sort by created date, priority, or due date
- Click status badge to cycle: Todo → In Progress → Done
- Overdue tasks highlighted in red

### Data model (JS)
```js
{ id, title, status, priority, due_date, created }
```

---

## Task Data Model (`task_tracker.py`)

Python reference model using `dataclasses`. Not directly consumed by the HTML UI — serves as the canonical field/enum definition.

```python
class Status(str, Enum):   # todo | in_progress | done
class Priority(str, Enum): # low | medium | high

@dataclass
class Task:
    title, status, priority, due_date, id
```

Run a quick sanity check:
```bash
python3 -c "from task_tracker import Task; print(Task('hello'))"
```

---

## pm-tasks CLI (`pm_tasks/`)

Standalone pip-installable CLI. Has its own git repo at `https://github.com/rahico91/pm_tasks`.

```bash
cd pm_tasks
python3 -m pm_tasks --help
```

### Package layout
```
pm_tasks/
├── pm_tasks/
│   ├── models.py       # Task dataclass, Status, Priority (P0–P3) enums
│   ├── storage.py      # load_tasks() / save_tasks() → ~/.pm-tasks/tasks.json
│   ├── formatting.py   # Rich table + ANSI color output
│   └── cli.py          # Click commands: add, list, complete, prioritize
├── tests/
│   └── test_tasks.py   # 36 pytest tests
└── pyproject.toml
```

### Commands
```bash
python3 -m pm_tasks add "Fix bug" --priority p0 --project backend
python3 -m pm_tasks list --project backend --sort-by due
python3 -m pm_tasks complete "Fix bug"
python3 -m pm_tasks prioritize "Fix bug" p1
```

### Run tests
```bash
cd pm_tasks && python3 -m pytest tests/ -v
```

---

## Git & GitHub

| Repo | Remote | Working dir |
|------|--------|-------------|
| Tetris + task tracker | `https://github.com/rahico91/tetris` | `~/Desktop/Claude_code` |
| pm-tasks CLI | `https://github.com/rahico91/pm_tasks` | `~/Desktop/Claude_code/pm_tasks` |

Commit all meaningful changes with descriptive messages and push to keep GitHub in sync.
