"""Configuration and token loading for Canvas CLI."""

import os
import sys
from pathlib import Path

URL_ENV_VAR = "CANVAS_URL"
URL_FILE = Path.home() / ".config" / "canvas" / "url"

TOKEN_ENV_VAR = "CANVAS_TOKEN"
TOKEN_FILE = Path.home() / ".config" / "canvas" / "token"


def get_canvas_url():
    """Get Canvas instance URL from environment or config file."""
    url = os.environ.get(URL_ENV_VAR)
    if url:
        return url.strip().rstrip("/")

    if URL_FILE.exists():
        return URL_FILE.read_text().strip().rstrip("/")

    print("Error: No Canvas URL configured.", file=sys.stderr)
    print(f"Set {URL_ENV_VAR} environment variable or create {URL_FILE}", file=sys.stderr)
    print(f"Example: echo 'https://your-school.instructure.com' > {URL_FILE}", file=sys.stderr)
    sys.exit(1)


def get_token():
    """Get Canvas API token from environment or config file."""
    token = os.environ.get(TOKEN_ENV_VAR)
    if token:
        return token.strip()

    if TOKEN_FILE.exists():
        return TOKEN_FILE.read_text().strip()

    print("Error: No Canvas token found.", file=sys.stderr)
    print(f"Set {TOKEN_ENV_VAR} environment variable or create {TOKEN_FILE}", file=sys.stderr)
    sys.exit(1)


CANVAS_URL = get_canvas_url()
