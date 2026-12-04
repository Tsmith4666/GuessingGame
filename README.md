# Number Masters: Python Guessing Game

A menu-driven number guessing game written in Python. It started as a class assignment at Sampson Community College (Fall 2025) and was later expanded into a full game with scoring, hints, a leaderboard, and saved player statistics.

## Two versions

| File | Description |
|------|-------------|
| `GuessingGame.py` | The original assignment: three difficulty levels, input validation, and a play-again option |
| `NumberMasters.py` | The expanded version, with hints, scoring, a leaderboard, and saved statistics |

## Features

**Original version**
- Easy, Medium, and Hard difficulty levels
- Input validation for non-numeric entries
- Shows all of your guesses at the end of each round
- Play-again prompt

**Expanded version (Number Masters)**
- Hot/cold hints that tell you how close each guess is, plus too-high and too-low feedback
- Rejects out-of-range numbers and repeated guesses
- Scoring that rewards winning with fewer guesses
- Top-10 leaderboard, with the top 5 shown in the Hall of Fame
- Player statistics: games played, win percentage, average attempts, highest score, and fewest attempts in a win
- Statistics saved to a JSON file, so they carry over between sessions
- Handles a missing or corrupted save file by starting a fresh one

## Difficulty levels

| Mode | Number range | Attempts |
|------|--------------|----------|
| Easy | 1-10 | 3 |
| Medium | 1-50 | 5 |
| Hard | 1-100 | 5 |

## How to run

1. Install Python 3.
2. Download or clone this repository.
3. In a terminal, go to the project folder and run:


No extra libraries are needed. The game uses only Python's standard library.

## Saved data

Number Masters saves your statistics and leaderboard in `number_masters_stats.json`, created in the same folder the first time you finish a game. Delete that file to reset your stats.

## Concepts practiced
Functions, loops, conditionals, input validation, exception handling (`try/except`), lists, dictionaries, reading and writing JSON files, and sorting with lambda functions.

## Author
Tracey Smith
