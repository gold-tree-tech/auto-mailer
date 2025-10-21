"""Email-related utilities."""

from typing import Optional


def extract_name_from_email(email_address: str) -> Optional[str]:
    """Guess a person's name from an email address local-part.

    Examples:
      - john.doe@example.com -> "John Doe"
      - jane_d_smith@company.co -> "Jane D Smith"
      - support@site.com -> None (filtered generic local parts)
    """
    if not email_address or "@" not in email_address:
        return None

    local_part = email_address.split("@", 1)[0]

    # Discard common non-personal local parts
    generic_locals = {
        "admin", "administrator", "info", "contact", "hello", "hi", "support",
        "sales", "marketing", "team", "noreply", "no-reply", "donotreply", "do-not-reply",
        "service", "billing"
    }
    if local_part.lower() in generic_locals:
        return None

    # Split on common separators
    separators = [".", "_", "-", "+"]
    for sep in separators:
        local_part = local_part.replace(sep, " ")

    # Collapse spaces and remove digits-only tokens
    tokens = [t for t in local_part.strip().split() if any(ch.isalpha() for ch in t)]
    if not tokens:
        return None

    # Capitalize tokens (keep single-letter middle initials uppercased)
    pretty_tokens = []
    for t in tokens:
        if len(t) == 1:
            pretty_tokens.append(t.upper())
        else:
            pretty_tokens.append(t.capitalize())

    name = " ".join(pretty_tokens)
    # Basic sanity: at least one alpha character already ensured; limit very long names
    if 1 <= len(name) <= 80:
        return name
    return None


