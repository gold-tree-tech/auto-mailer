"""AI service that renders prompts and optionally calls OpenAI."""

from typing import Dict

from app.integrations.openai import get_openai_client


class AIService:
    def __init__(self) -> None:
        self.client = get_openai_client()

    def render_prompt(self, prompt: str, data: Dict[str, str]) -> str:
        rendered = prompt
        for key, value in (data or {}).items():
            rendered = rendered.replace(f"{{{{{key}}}}}", str(value))
        return rendered

    def generate(self, prompt: str, data: Dict[str, str]) -> str:
        """Generate text from a prompt and data.

        If OpenAI is configured, call the model; otherwise, return the rendered prompt
        as a deterministic fallback (useful for local/dev and tests).
        """
        rendered = self.render_prompt(prompt, data)

        if not self.client:
            return rendered

        # Minimal example call; adjust model/params as needed
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": rendered},
                ],
                temperature=0.7,
                max_tokens=200,
            )
            return response.choices[0].message.content or rendered
        except Exception:
            # Fallback to rendered prompt if the API call fails
            return rendered


