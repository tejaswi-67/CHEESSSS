# Greedy Terminal Chess

Play chess right in your terminal against a lightweight, greedy computer
opponent. You control White; the engine plays Black and chooses each move by
looking one move ahead and favoring the resulting material balance. It is a
simple, fast opponent—not a deep-search grandmaster.

## Run

```bash
python -m pip install -r requirements.txt
python chess_game.py
```

Enter moves in standard algebraic notation, such as `e4`, `Nf3`, or `O-O`.
The board and game result are displayed in the terminal.
