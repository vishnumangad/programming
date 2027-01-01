# Workout Tracker

A Python-based workout tracking application that uses the Nutrition API to identify exercises, estimate calories burned, and automatically record workout details in Google Sheets through the Sheety API.

## Features

- Accepts natural-language workout descriptions.
- Identifies exercise types using the Nutrition API.
- Retrieves exercise duration and estimated calories burned.
- Automatically records workout information in Google Sheets.
- Captures the current date and time.
- Supports multiple exercise entries when returned by the API.
- Uses environment variables to protect API credentials.
- Implements Basic Authentication for Sheety.

## Technologies Used

- Python
- Requests
- Python-dotenv
- Nutrition API
- Sheety API
- Google Sheets

## Project Structure

```text
workout-tracker/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

## How It Works

1. The user enters a natural-language description of their workout.
2. The application sends the input to the Nutrition API using an HTTP POST request.
3. The API processes the description and returns exercise information in JSON format.
4. Python extracts the exercise name, duration, and estimated calories.
5. The current date and time are generated using Python's `datetime` module.
6. Each detected exercise is submitted to Google Sheets as a new row through the Sheety API.
7. Sheety authenticates the request using Basic Authentication.

## Multiple Exercises

The application can process multiple exercises if the Nutrition API returns multiple exercise objects.

However, the API may recognize only one exercise type when multiple activities are included in a single query.

For more reliable results, submit separate queries.

Example:

```text
Query 1: Ran 3k for 30 minutes
Query 2: Cycled for 50 minutes
```

Each recognized exercise is recorded as a separate row in Google Sheets.

## Learning Outcomes

This project provided practical experience with:

- REST API integration.
- HTTP GET and POST requests.
- JSON data processing.
- Environment variable management.
- Python datetime formatting.
- Basic Authentication.
- Automating Google Sheets data entry.
- Handling API responses and integration errors.

## Author

**Vishnu S.**

Computer Science and Engineering (Artificial Intelligence) Student.
