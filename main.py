
import os
import csv
import smtplib
import time
import logging
from email.message import EmailMessage

# Configure logging
logging.basicConfig(
    filename="email_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Get Gmail App Password
password = os.getenv("EMAIL_APP_PASSWORD")

if not password:
    raise ValueError("App Password not found!")

print("App Password loaded successfully!")

# Set sender email
sender_email = "rahul@example.com"

# Gmail SMTP settings
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# Connect to Gmail
with smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=30) as server:

    # Identify ourselves to Gmail
    server.ehlo()

    # Start secure connection
    server.starttls()

    # Identify ourselves again
    server.ehlo()

    print("Secure connection established!")

    # Login to Gmail
    server.login(sender_email, password)

    print("Gmail login successful!")

    # Open recipient CSV file
    with open("recipients.csv", "r", newline="", encoding="utf-8") as file:

        # Read CSV data
        reader = csv.DictReader(file)

        # Process each recipient
        for row in reader:

            # Get recipient details
            name = row["name"]
            recipient_email = row["email"]

            # Create a new email
            msg = EmailMessage()

            # Set sender and recipient
            msg["From"] = sender_email
            msg["To"] = recipient_email

            # Set email subject
            msg["Subject"] = "Personalized Email"

            # Create personalized message
            msg.set_content(
                f"Hello {name}!\n\n"
                "This is an automated email sent using Python."
            )

            # Attach PDF file
            with open("sample.pdf", "rb") as attachment:

                file_data = attachment.read()

                msg.add_attachment(
                    file_data,
                    maintype="application",
                    subtype="pdf",
                    filename="sample.pdf"
                )

            # Retry logic
            max_retries = 3

            for attempt in range(1, max_retries + 1):

                try:
                    server.send_message(msg)

                    print("Email sent successfully to:", name)

                    # Log successful email
                    logging.info(
                        f"Email sent successfully to: {name} ({recipient_email})"
                    )

                    break

                except (smtplib.SMTPException, OSError) as error:

                    print("Email sending failed:", error)

                    if attempt < max_retries:
                        print("Retrying email...")
                        time.sleep(2)

                    else:
                        print("Email failed after 3 attempts:", name)

                        # Log failed email
                        logging.error(
                            f"Email failed after 3 attempts: {name} ({recipient_email})"
                        )

print("All emails have been processed!")



   