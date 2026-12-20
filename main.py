#!/usr/bin/env python3
"""Emit the missed-meeting excuse for the make.fun harness."""

from pathlib import Path

LINE = "Sorry — my calendar reminded me so politely, I mistook it for a suggestion."
LIMIT = 150


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the excuse must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if "\n" in cleaned or "  " in cleaned:
        raise ValueError("the excuse must be one clean line")
    if not cleaned.endswith("suggestion."):
        raise ValueError("the suggestion punchline went missing")
    if "politely" not in cleaned:
        raise ValueError("the polite reminder went missing")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
