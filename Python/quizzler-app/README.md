# Quizzler

Quizzler is a Python-based quiz application built using Tkinter. It provides an interactive graphical interface where users can answer True/False questions, track their scores, and test their knowledge.

## Features

- Interactive graphical user interface built with Tkinter.
- True/False quiz questions.
- Real-time score tracking.
- Instant feedback for correct and incorrect answers.
- Question navigation.
- Displays the final score when the quiz is completed.
- Fetches quiz questions from an API.

## Technologies Used

- Python
- Tkinter
- Requests
- API Integration

## Project Structure

```text
quizzler-app/
│
├── main.py
├── question_model.py
├── quiz_brain.py
├── ui.py
├── data.py
└── README.md
```
## How It Works

1. The application fetches quiz questions from an external API.
2. Questions are processed and converted into question objects.
3. The Tkinter interface displays each question.
4. Users select True or False.
5. The application checks the answer and updates the score.
6. Once all questions are answered, the final score is displayed.

## Learning Outcomes

This project demonstrates practical implementation of:

- Object-Oriented Programming in Python.
- Working with external APIs.
- Handling JSON responses.
- Data processing.
- GUI development using Tkinter.
- Managing application logic across multiple Python modules.

## Author

Vishnu
