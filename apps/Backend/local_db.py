import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent.parent
DATA_DIR = PROJECT_ROOT / ".localdata"
DATA_FILE = DATA_DIR / "local_demo.json"
DEFAULT_DATA = {"accounts": [], "etfs": [], "ai_etfs": []}


def init_db():
    DATA_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        save_data(DEFAULT_DATA)


def load_data():
    init_db()
    with DATA_FILE.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_data(payload):
    DATA_DIR.mkdir(exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)
