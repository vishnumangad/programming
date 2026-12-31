# Stock News Alert

An automated Python application that monitors daily stock prices and sends email notifications containing relevant news articles when a significant stock price change is detected.

## Features

- Retrieves daily a specific company's stock prices using the Alpha Vantage API.
- Compares the latest two available daily closing prices.
- Calculates the percentage difference between closing prices.
- Detects significant stock price changes based on a configurable threshold.
- Fetches relevant news articles using the News API.
- Sends email notifications through Gmail using SMTP.
- Stores API keys and email credentials securely using environment variables.

## Technologies Used

- Python
- Requests
- SMTP (smtplib)
- python-dotenv
- Alpha Vantage API
- News API

## APIs Used

- **Alpha Vantage:** Provides daily stock market data.
- **News API:** Retrieves relevant news articles based on the company name.

## Email Configuration

The application uses Gmail SMTP to deliver notifications.

- SMTP Server: `smtp.gmail.com`
- Port: `587`
- Security: STARTTLS
- Authentication: Gmail App Password

## Security

API keys and email credentials are stored in environment variables through a `.env` file.

## How It Works

1. Fetches a specific company's daily stock market data.
2. Extracts the latest two available closing prices.
3. Calculates the percentage difference between them.
4. Checks whether the difference exceeds the configured threshold.
5. Retrieves relevant news articles if the threshold is exceeded.
6. Sends the retrieved headlines and descriptions through email.

## Author

Developed as a Python automation project.
