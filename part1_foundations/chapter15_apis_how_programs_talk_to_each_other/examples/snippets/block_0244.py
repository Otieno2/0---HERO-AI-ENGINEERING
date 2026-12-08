import os

API_KEY = os.environ.get("EXAMPLE_API_KEY")
if not API_KEY:
    raise RuntimeError("EXAMPLE_API_KEY is not set")
