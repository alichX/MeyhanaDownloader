import json
import os
import sys
from pathlib import Path


def get_history_path() -> Path:
    base_dir = Path(os.environ.get("APPDATA")) / "MeyhanaDownloader"

    base_dir.mkdir(parents=True, exist_ok=True)
    return base_dir / "cache.json"


def load_history() -> dict:
    path = get_history_path()
    if not path.exists():
        # 👇 Создаем пустой файл, если его нет
        with open(path, "w", encoding="utf-8") as f:
            json.dump({}, f)
        return {}

    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"Ошибка чтения истории: {e}")
        return {}

def save_to_history(url: str, info: dict):
    history = load_history()

    # Сохраняем данные карточки и формат (MP3/MP4)
    history[url] = info

    path = get_history_path()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)
