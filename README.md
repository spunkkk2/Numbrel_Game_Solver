# Numbrel Solver

A desktop helper for the **Numbrel** math puzzle — a Wordle-style game where you guess a hidden 8-character equation. Enter your color feedback from each guess, and the solver finds every valid equation that still fits.

## Features

- **8-cell equation builder** — mirror the game board with digits and operators (`+`, `-`, `*`, `/`, `=`)
- **Color feedback modes** per cell:
  - **Green** — fixed value (correct digit/operator in the right spot)
  - **Orange** — must appear somewhere else in the equation
  - **Gray** — cannot appear anywhere in the equation
  - **White** — unknown / wildcard
- **Brute-force solver** — generates all valid equations that match your constraints
- **Win odds** — shows how many solutions remain and your estimated success rate
- **Auto-type** — types the suggested equation when you press `W` (useful when playing in a browser)
- **Always on top** — keep the solver visible while you play

## Requirements

- Python 3.8+
- [easygui](https://github.com/robertlugg/easygui)
- [keyboard](https://github.com/boppreh/keyboard)
- Tkinter (included with most Python installs on Windows)

```bash
pip install easygui keyboard
```

The app also needs UI assets in `assets/frame0/` (PNG images for buttons and entry fields). Make sure that folder is included when you clone or download the project.

## Usage

1. Run the solver:

```bash
python numbrel.py
```

2. Fill in the 8 cells to match your current guess on the game board.
3. Mark each cell with the correct color using the buttons below it (green, orange, gray, or reset to white).
4. Click **Generate** to see all remaining valid equations.
5. Optionally use **Auto-type** and press `W` to enter the first suggestion into the game.

## How it works

The solver treats unknown cells as placeholders and tries every allowed digit or operator for each position. Each candidate equation is checked for:

- Exactly one `=` sign
- No invalid operator pairs (e.g. `++`, `=*`)
- Correct arithmetic on both sides of the equation
- All orange and gray constraints from your feedback

Valid equations are printed to the console and the first match is shown in the UI.

## License

MIT
