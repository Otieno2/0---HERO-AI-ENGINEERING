from pathlib import Path
from pydantic import SecretStr


def read_secret(secret: SecretStr | None, secret_file: Path | None) -> str:
    if secret is not None:
        value = secret.get_secret_value().strip()
        if value:
            return value

    if secret_file is not None:
        value = secret_file.read_text(encoding="utf-8").strip()
        if value:
            return value

    raise RuntimeError("No usable API token is configured.")
