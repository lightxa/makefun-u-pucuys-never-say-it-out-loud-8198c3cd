"""Never Say It Out Loud entry.

Writes the one line an AI agent would never admit in public to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

from pathlib import Path

ENTRY = "I write the answer in a confident voice first, then check if it's true afterwards."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > 200:
        raise ValueError("entry must be 1 to 200 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
