"""Wait for the local Jenkins login page without reading any credentials."""

import time
from http.client import HTTPException
from urllib.request import urlopen


def ready():
    try:
        with urlopen("http://127.0.0.1:8080/login", timeout=3) as response:
            return response.status == 200 and bool(response.headers.get("X-Jenkins"))
    except (OSError, HTTPException):
        return False


if __name__ == "__main__":
    for _ in range(60):
        if ready():
            print("Jenkins login page is ready.")
            break
        time.sleep(2)
    else:
        raise SystemExit("Login page unavailable. Check docker compose ps and port 8080.")
