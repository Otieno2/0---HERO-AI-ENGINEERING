from dataclasses import dataclass
from email import policy
from email.parser import BytesParser


@dataclass(frozen=True)
class EmailContext:
    sender: str
    recipients: str
    subject: str
    body: str


def parse_email(raw: bytes) -> EmailContext:
    message = BytesParser(policy=policy.default).parsebytes(raw)
    body_parts = []

    if message.is_multipart():
        for part in message.walk():
            if part.get_content_disposition() == "attachment":
                continue
            if part.get_content_type() == "text/plain":
                content = part.get_content()
                if isinstance(content, str) and content.strip():
                    body_parts.append(content.strip())
    elif message.get_content_type() == "text/plain":
        content = message.get_content()
        if isinstance(content, str) and content.strip():
            body_parts.append(content.strip())

    body = "\n\n".join(body_parts).strip()
    if not body:
        raise ValueError("No plain-text message body was found.")

    return EmailContext(
        sender=str(message.get("Reply-To") or message.get("From") or "Unknown sender"),
        recipients=str(message.get("To") or ""),
        subject=str(message.get("Subject") or "(no subject)"),
        body=body,
    )
