# Content Directory

This directory contains all content files used by the application.

## Structure

- `email_templates/` - HTML email templates
  - Use versioned filenames: `feature.v1.html`, `feature.v2.html`
  - Support placeholders: `{{name}}`, `{{company_name}}`, etc.

- `ai_prompts/` - AI prompt templates
  - Group by feature: `feedback/`, `summary/`, etc.
  - Use versioned filenames: `invite.v1.txt`, `invite.v2.txt`
  - Support placeholders: `{{name}}`, `{{company_name}}`, etc.

## Usage

- Email templates: Use `TemplateService` in `app/services/template_service.py`
- AI prompts: Use `PromptService` (to be implemented) or `AIService` directly

## Naming Convention

- Feature: `feedback`, `welcome`, `summary`
- Version: `v1`, `v2`, `v3`
- Extension: `.html` for emails, `.txt` for prompts
- Example: `feedback_invitation.v1.html`, `feedback/invite.v1.txt`
