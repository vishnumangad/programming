# French Flash Card App

A Python-based flashcard application designed to help users learn French vocabulary through interactive flashcards.

The application displays a random French word and automatically flips the card after 3 seconds to reveal its English translation. Users can mark words they already know, and those words are automatically removed from future learning sessions.

## Features

- Random French word selection.
- Automatic card flipping after 3 seconds.
- Displays English translations on the reverse side.
- Interactive buttons to mark words as known or unknown.
- Automatically saves learning progress.
- Previously learned words are removed from the learning list.
- Retains progress between application sessions.

## Technologies Used

- Python
- Tkinter – GUI development
- Pandas – CSV data handling
- Random – Random word selection

## Project Structure

```text
French-Flash-Card/
│
├── main.py
│
├── data/
│   ├── french_words.csv
│   └── words_to_learn.csv
│
└── images/
    ├── card_front.png
    ├── card_back.png
    ├── right.png
    └── wrong.png
```

## How It Works

1. The application loads French vocabulary from a CSV file.
2. A random French word is selected and displayed.
3. After 3 seconds, the flashcard automatically flips to reveal its English translation.
4. Users can select:
   - **Right Button:** Marks the word as known and removes it from the remaining learning list.
   - **Wrong Button:** Moves to another random word without removing the current word.
5. Learning progress is saved in `words_to_learn.csv`.

## Learning Objectives

This project provides practical experience with:

- Building graphical user interfaces using Tkinter.
- Working with dictionaries and lists.
- Reading and writing CSV files using Pandas.
- Implementing random selection.
- Using functions and event-driven programming.
- Managing application state and persistent data.

## Author

Vishnu
