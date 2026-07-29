from pathlib import Path

from app.config.settings import BASE_DIR, settings


def load_system_prompt() -> str:
    prompt_path = BASE_DIR / settings.SYSTEM_PROMPT_PATH

    print(f"BASE_DIR      : {BASE_DIR}")
    print(f"Prompt path   : {prompt_path}")
    print(f"Exists        : {prompt_path.exists()}")

    if not prompt_path.exists():
        raise FileNotFoundError(
            f"System prompt not found: {prompt_path}"
        )

    return prompt_path.read_text(encoding="utf-8").strip()