
# Email Sender Bot

## Project Overview
This project is a Python-based Email Sender Bot that automatically sends personalized emails to multiple recipients using Gmail SMTP.

## Features
- Read recipient details from CSV files.
- Send personalized emails.
- Secure Gmail authentication using App Password.
- Attach PDF documents.
- Retry email sending after certain errors.
- Record email activity using logging.

## Technologies Used
- Python
- CSV
- SMTP
- EmailMessage
- Logging

## Project Structure
- main.py
- recipients.csv
- sample.pdf
- email_log.txt

## How to Run
1. Install Python.
2. Configure the EMAIL_APP_PASSWORD environment variable.
3. Add recipient details to recipients.csv.
4. Place sample.pdf in the project folder.
5. Run the following command:

   python main.py

## Learning Outcomes
- Python file handling.
- Email automation.
- SMTP authentication.
- Exception handling.
- Logging and error handling.
