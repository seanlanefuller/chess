# Chess Game

A chess engine with both C++ and Python implementations. The C++ version uses a minimax algorithm with alpha-beta pruning for decision-making. The Python version provides both a command-line interface and a graphical user interface.

## Project Structure

- `main.cpp`: Entry point for the C++ console chess game.
- `chess_board.cpp`/`h`: C++ implementation of the chess board state and logic.
- `chess_piece.cpp`/`h`: C++ implementation for chess pieces and their move rules.
- `chess_game.py`: Python command-line implementation of the chess engine.
- `chess_gui.py`: Graphical user interface for the chess game using Python.
- `Makefile`: Build script for the C++ version.

## Getting Started

### C++ Version

#### Build

Use the provided `Makefile` to compile the C++ source files.

```bash
make
```

#### Run

```bash
./chess
```

### Python Version

#### Command Line

```bash
python chess_game.py
```

#### GUI

```bash
python chess_gui.py
```

## Features

- Minimax AI with Alpha-Beta Pruning.
- Valid move calculation for all standard chess pieces.
- Console-based board display.
- Python GUI for an enhanced user experience.

## License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.
