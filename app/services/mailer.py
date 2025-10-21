"""Mailer service to send emails over SMTP (Gmail)."""

import smtplib
import ssl
import time
from email.message import EmailMessage

from app.core.config import settings


class Mailer:
    def _send_with_retry(self, msg: EmailMessage, max_retries: int = 5, delay_seconds: float = 2.0) -> None:
        attempt = 0
        last_error: Exception | None = None
        while attempt < max_retries:
            try:
                context = ssl.create_default_context()
                with smtplib.SMTP_SSL(settings.smtp_server, settings.smtp_port, context=context) as server:
                    server.login(settings.sender_email, settings.app_password)
                    server.send_message(msg)
                return
            except Exception as e:
                last_error = e
                attempt += 1
                if attempt >= max_retries:
                    break
                time.sleep(delay_seconds)
        raise last_error if last_error else RuntimeError("Failed to send email")

    def send_text_email(self, to_email: str, subject: str, body: str) -> None:
        msg = EmailMessage()
        msg["From"] = settings.sender_email
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.set_content(body)
        self._send_with_retry(msg)

    def send_html_email(self, to_email: str, subject: str, html_body: str, plain_fallback: str | None = None) -> None:
        msg = EmailMessage()
        msg["From"] = settings.sender_email
        msg["To"] = to_email
        msg["Subject"] = subject
        # plain fallback first
        msg.set_content(plain_fallback or "Please view this message in an HTML-capable email client.")
        # add HTML alternative
        msg.add_alternative(html_body, subtype="html")

        self._send_with_retry(msg)


