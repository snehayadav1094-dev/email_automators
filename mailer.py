# mailer.py
import smtplib
from email.mime.text import MIMEText
from config import SMTP_CONFIG

def send_email(to_address, subject, body):
    """Send an email via SMTP."""
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = SMTP_CONFIG['username']
    msg['To'] = to_address

    try:
        with smtplib.SMTP(SMTP_CONFIG['host'], SMTP_CONFIG['port']) as server:
            server.starttls()
            server.login(SMTP_CONFIG['username'], SMTP_CONFIG['password'])
            server.send_message(msg)
        print(f"✅ Email sent to {to_address}")
        return True
    except Exception as e:
        print(f"❌ Error sending to {to_address}: {e}")
        return False
