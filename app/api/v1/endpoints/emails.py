"""Email sending endpoints."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from pathlib import Path

from app.services.mailer import Mailer
from app.services.template_service import TemplateService
from app.utils.email import extract_name_from_email


router = APIRouter()


class SendEmailRequest(BaseModel):
    target_email: EmailStr
    name: str | None = None
    company_name: str | None = None


class SendEmailResponse(BaseModel):
    status: str
    message: str | None = None


@router.post("/simple", response_model=SendEmailResponse)
async def send_email(payload: SendEmailRequest) -> SendEmailResponse:
    try:
        Mailer().send_text_email(
            to_email=payload.target_email,
            subject="Automated Email",
            body="This is a minimal automated email sent from FastAPI."
        )
        return SendEmailResponse(status="sent", message="Email sent successfully")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send email: {e}")


@router.post("/feedbacks/invitation", response_model=SendEmailResponse)
async def send_feedback_email(payload: SendEmailRequest) -> SendEmailResponse:
    try:
        # render from content templates via service
        service = TemplateService()
        html_body = service.render(
            filename="feedback_invitation.v2.html",
            variables={
                "name": payload.name or extract_name_from_email(payload.target_email) or "there",
                "company_name": payload.company_name or "Our Company",
            },
        )
        Mailer().send_html_email(
            to_email=payload.target_email,
            subject="We value your feedback",
            html_body=html_body,
            plain_fallback="Please view this email in an HTML-capable email client."
        )
        return SendEmailResponse(status="sent", message="Feedback email sent successfully")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send feedback email: {e}")

