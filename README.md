# Guess The Number

A Guess The Number game built with Python and the PyQt5 framework.

## What is Guess The Number?
A GTN (Guess The Number) is a game where the computer chooses a random number and the user must guess it within a limited number of attempts. The game features different difficulty levels with wider number ranges and fewer lives.

## Game Modes
The game offers 4 modes with different ranges and lives:
- ***Easy mode***: `range [1, 10] (inclusive)` / `lives: 5`
- ***Medium mode***: `range [1, 30] (inclusive)` / `lives: 7`
- ***Hard mode***: `range [1, 100] (inclusive)` / `lives: 10`
- ***Nightmare mode***: `range [1, 1000] (inclusive)` / `lives: 15`

## Features
- Basic UI built with PyQt5
- Lives / attempts counter
- Previous attempts history
- Real-time feedback
- Edge-case handling

## Run Locally

Clone the project

```bash
git clone https://github.com/AnisBerkani/guess-the-number
```

Go to the project directory

```bash
cd guess-the-number
```

Install dependencies

```bash
pip install -r requirements.txt
```

Start the application

```bash
python src/main.py
```

## Requirements
The application runs using python 3.10 and newer versions.
Before using the application please install the dependencies with:
- `pip install PyQt5`
or 
- `pip install -r requirements.txt`