# -*- coding: utf-8 -*-

import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from email.utils import formataddr
from dotenv import load_dotenv
from ceidg_constants import (DEFAULT_EMAIL_MESSAGE, DEFAULT_EMAIL_SUBJECT, SENDER_FRIENDLY_NAME,
                            RECIPIENTS_FRIENDLY_NAME, RECIPIENTS_TECH_ADDRESS)

def send_email(attachment_path, subject = DEFAULT_EMAIL_SUBJECT, body = DEFAULT_EMAIL_MESSAGE):
    # Read variables from .env
    load_dotenv()
    sender = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASS")
    recipients = os.getenv("EMAIL_TO", "")
    recipients = [addr.strip() for addr in recipients.split(",") if addr.strip()]
    
    # --- SPRAWDZENIA (assert) ---
    assert sender, "Brak EMAIL_USER w pliku .env!"
    assert password, "Brak EMAIL_PASS w pliku .env!"
    assert recipients, "Brak adresów odbiorców w EMAIL_TO!"
    assert all(isinstance(r, str) for r in recipients), "Lista odbiorców musi zawierać stringi!"

    msg = MIMEMultipart()
    msg["From"] = formataddr((SENDER_FRIENDLY_NAME, sender))
    msg["To"] = formataddr((RECIPIENTS_FRIENDLY_NAME, RECIPIENTS_TECH_ADDRESS))
    msg["BCC"] = ", ".join(recipients)
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    # attachment
    if os.path.exists(attachment_path):
        with open(attachment_path, "rb") as f:
            part = MIMEApplication(f.read(), "pdf")
            part.add_header(
                "Content-Disposition",
                f"attachment; filename={os.path.basename(attachment_path)}"
            )
            msg.attach(part)

    # wysyłka przez Gmail SMTP
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)

    print(f"Email sent to {RECIPIENTS_FRIENDLY_NAME}")

