# Guess the Number Game

A simple command-line number guessing game written in Python.

## Description

In this game, the computer randomly selects a number between 1 and 100. The player must guess the number. After each guess, the program provides feedback indicating whether the guess is too high or too low. The game continues until the correct number is guessed.

The program also tracks the number of attempts taken by the player and displays the total when the game is won.

## Features

* Random number generation using Python's `random` module
* User input validation
* Feedback for incorrect guesses
* Attempt counter
* Error handling for invalid input
* Simple and beginner-friendly code structure

## Requirements

* Python 3.x

## Installation

1. Clone this repository:

```bash
git clone (https://github.com/rajgolder/number-game)
```

2. Navigate to the project directory:

```bash
cd guess-the-number
```

3. Run the program:

```bash
python guess_the_number.py
```

## How to Play

1. Start the program.
2. Enter a number between 1 and 100.
3. The program will tell you whether your guess is:
   * Too high
   * Too low
   * Correct
4. Continue guessing until you find the correct number.
5. The program will display the number of attempts used.

## Example

```text
🎮 Welcome to Guess the Number!

Enter your guessed number between 1 and 100: 50
Too low!

Enter your guessed number between 1 and 100: 75
Too high!

Enter your guessed number between 1 and 100: 63
Correct! You guessed the number in 3 attempts.
```

## Concepts Practiced

This project demonstrates several fundamental Python concepts:

* Variables
* Data types
* User input
* Conditional statements (`if`, `elif`, `else`)
* Loops (`while`)
* Exception handling (`try`, `except`)
* Random number generation
* Counters
