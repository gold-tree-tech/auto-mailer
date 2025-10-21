"""Collaboration sending endpoints."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from pathlib import Path

from app.services.mailer import Mailer
from app.utils.email import extract_name_from_email


router = APIRouter()


class SendEmailRequest(BaseModel):
    target_email: EmailStr
    name: str | None = None
    github_url: str | None = None


class SendEmailResponse(BaseModel):
    status: str
    message: str | None = None


@router.post("/collaboration/invitation/template", response_model=SendEmailResponse)
async def send_collaboration_email(payload: SendEmailRequest) -> SendEmailResponse:
    try: 
        html_body = template_path.read_text(encoding="utf-8")
        # personalize
        guessed_name = payload.name or extract_name_from_email(payload.target_email) or "there"
        company = payload.company_name or "Our Company"
        html_body = html_body.replace("{{name}}", guessed_name).replace("{{company_name}}", company)
        Mailer().send_html_email(
            to_email=payload.target_email,
            subject="We value your feedback",
            html_body=html_body,
            plain_fallback="Please view this email in an HTML-capable email client."
        )
        return SendEmailResponse(status="sent", message="Feedback email sent successfully")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send feedback email: {e}")
    