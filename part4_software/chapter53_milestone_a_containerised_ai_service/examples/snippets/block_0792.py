@model_validator(mode="after")
def validate_settings_relationships(self) -> "Settings":
    if self.chunk_overlap >= self.chunk_chars:
        raise ValueError("chunk_overlap must be smaller than chunk_chars")

    if self.app_environment == "production" and not self.require_api_token:
        raise ValueError("production requires HERO_REQUIRE_API_TOKEN=true")

    if self.require_api_token and not (self.api_token or self.api_token_file):
        raise ValueError(
            "API authentication is required but no token or token file is configured"
        )

    return self
