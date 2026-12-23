# FEN Validator

English | [Español](README.es.md)

A small PyQt5 desktop app that checks a chess position written in
[FEN](https://en.wikipedia.org/wiki/Forsyth%E2%80%93Edwards_Notation) as you type and draws the board.
When the text is wrong, it says which row or field is wrong and why, instead of only rejecting it.
The checks are built on regular expressions. The interface is in Spanish.

![The app showing a Scholar's Mate position as valid, with its board drawn](docs/valid-position.png)

*Built-in example "Pastor" (Scholar's Mate).*

![The app listing the unexpected characters in rows 2, 4 and 5 of an invalid FEN](docs/invalid-fen.png)

*Built-in example "Posicion Erronea": each row with unexpected characters is listed.*

## Run it

Requires Python 3.10 or later. The app itself was run on Windows 11 with Python 3.10.

```bash
git clone --depth 1 https://github.com/santig005/FEN-Validator.git
cd FEN-Validator
python -m venv .venv
.venv\Scripts\activate        # Linux or macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Type a FEN, or use one of the four example buttons.

## What it checks

`rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1`

| Part | Rule |
| --- | --- |
| Position | 8 rows separated by `/`; only piece letters and digits 1-8; each row adds up to 8 squares; no consecutive digits |
| Side to move | `w` or `b` |
| Castling | `-`, or any of `KQkq` in that order |
| En passant | `-`, or a square on rank 3 or 6 |
| Halfmove clock | an integer from 0, without leading zeros |
| Move number | an integer from 1 |

The checks run in that order: rows first, and the other five fields only once the position is well formed.

The validator does not depend on the interface, so it can be used on its own:

```python
>>> from fen_validator import validar
>>> validar("8/7/8/8/8/8/8/8 w - - 0 1").error
'En fila 2 falta(n) 1 casilla(s)\n'
```

## Limitations

- **It checks the notation, not the chess.** A position with no kings, or with pawns on the first rank, is
  accepted if it is written correctly. The "Reinas en su color" example, a board full of queens, relies on this.
- It does not check fields against each other, such as castling rights against where the rooks are.
- Extra spaces between fields are accepted.

## Tests

The tests cover the validator, not the window, and do not need PyQt5.

```bash
pip install pytest
python -m pytest
```

## Project layout

```text
app.py              window: reads the text, draws the board, shows the errors
fen_validator.py    validation, with no Qt dependency
untitled.ui         window layout (Qt Designer)
assets/             piece images and the illustrations shown for a valid FEN
tests/              validator tests
app.spec            PyInstaller recipe for a single executable
```

To build the executable: `pip install pyinstaller`, then `pyinstaller app.spec`. It is written to `dist/`.
