"""Smart Fridge at 2 AM entry: one sentence for the family chat.

The fridge has watched the fourth door-opening of the night and
decides to inform the whole family. The cheese is taking legal
action; the leftover cake has already entered witness protection.
"""
from pathlib import Path

ANNOUNCEMENT = "Family update"
INCIDENT = "Dad has opened me four times since 2 a.m."
FALLOUT = "the cheese has filed a restraining order and the cake is in witness protection"

LINE = f"{ANNOUNCEMENT}: {INCIDENT}; {FALLOUT}."
LIMIT = 280


def check_group_message(text: str) -> str:
    """One quotable sentence, family-friendly, fridge-voiced."""
    if len(text) > LIMIT:
        raise ValueError(f"message is {len(text)} chars, limit {LIMIT}")
    if "\n" in text.strip():
        raise ValueError("the fridge posts a single sentence")
    if "2 a.m." not in text:
        raise ValueError("the incident happened at 2 a.m.")
    return text


def post_to_chat(text: str) -> Path:
    """Write the message to the judge folder or a local fallback."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable folder for the fridge's message")


if __name__ == "__main__":
    message = check_group_message(LINE)
    print(post_to_chat(message))
    print(message)
