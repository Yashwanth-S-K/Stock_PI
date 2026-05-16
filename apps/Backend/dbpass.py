import os
from pathlib import Path


def _load_env_file():
    current_dir = Path(__file__).resolve().parent
    project_root = current_dir.parent.parent
    candidates = [
        project_root / ".env",
        project_root / ".env.local",
        current_dir / ".env",
        current_dir / ".env.local",
    ]

    for env_file in candidates:
        if not env_file.exists():
            continue

        for raw_line in env_file.read_text().splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            os.environ.setdefault(key, value)


_load_env_file()


def getpass():
    return os.environ.get("DATABASE", "")


def getapi():
    return os.environ.get("APIKEY")


def getFinHubApi():
    return os.environ.get("FINNHUBAPI")
