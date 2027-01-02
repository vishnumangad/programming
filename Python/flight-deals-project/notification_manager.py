import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
load_dotenv()
class NotificationManager:
     def __init__(self):
        self.email = os.getenv("SMTP_EMAIL")
        self.password = os.getenv("SMTP_APP_PASSWORD")
        self.notification_email = os.getenv("NOTIFICATION_EMAIL")

     def send_email(self, message):
        email_message = MIMEText(message)
        email_message["Subject"] = "Cheaper Flight Found!"
        email_message["From"] = self.email
        email_message["To"] = self.notification_email

        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(user=self.email, password=self.password)
            connection.send_message(email_message)

        print("Email notification sent successfully!")