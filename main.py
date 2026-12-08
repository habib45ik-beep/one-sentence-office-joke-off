"""One-Sentence Office Joke-Off.

Writes one original office-life joke in a single sentence.
"""

import os
from pathlib import Path

# One joke: a Monday stand-up blocker with a surprise turn — the code
# works perfectly until it has to be demoed live in front of the manager.
JOKE = (
    "At Monday stand-up I reported my only blocker was my code, "
    "which works perfectly until the manager asks me to demo it live."
)


MIN_LENGTH = 1
MAX_LENGTH = 199


def validate_entry(text: str) -> str:
    """Enforce the bounty gate: UTF-8 text of 1-199 characters, one sentence.

    Returns the stripped text, or raises ValueError when the text is
    empty, whitespace-only, outside the gate, or more than one sentence.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty or whitespace only")
    if len(cleaned) > MAX_LENGTH or len(cleaned) < MIN_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(cleaned)}"
        )
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return cleaned


def write_entry(text: str, output_path: Path) -> None:
    """Write the entry as explicit UTF-8 bytes, no final newline,
    then verify the round trip reads back byte-identical."""
    validated = validate_entry(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    data = validated.encode("utf-8")
    output_path.write_bytes(data)
    if output_path.read_bytes() != data:
        raise ValueError("round-trip verification failed")


def main() -> None:
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    write_entry(JOKE, output_path)
    print(f"{JOKE}\ncharacters: {len(JOKE)}")


if __name__ == "__main__":
    main()
