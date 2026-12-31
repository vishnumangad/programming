# Habit Tracker

A Python-based habit tracking application built using the Pixela API. It allows users to track their daily activities, visualize their progress through a contribution-style graph.

## Features

- Create a personal Pixela account.
- Create a custom activity graph.
- Update previously recorded daily quantities.
- Delete existing daily records.
- Visualize ativity progress through Pixela.

## Technologies Used

- Python
- Requests
- python-dotenv
- Pixela API

## Project Structure

```text
habit-tracker/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```
**Authentication:**

Requests are authenticated using the `X-USER-TOKEN` HTTP header.

### Available Operations

| Operation | HTTP Method | Purpose |
|---|---|---|
| Create Pixel | POST | Record a daily contribution |
| Update Pixel | PUT | Modify an existing daily record |
| Delete Pixel | DELETE | Remove a daily record |

## How It Works

1. Loads Pixela credentials from environment variables.
2. Identifies the graph using the configured graph ID.
3. Generates the date for the activity.
4. Sends the appropriate API request.
5. Updates the Pixela graph with the requested operation.

## Security

Sensitive credentials are stored in a `.env` file and excluded from Git tracking using `.gitignore`.

## Author

Developed as a Python API integration and automation project.
