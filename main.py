"""Wi-Fi Router Confesses — make.fun entry.

Writes the router's one-line confession to /output/entry.txt.
"""
import os

ENTRY = (
    "Confession: I drop your calls on purpose, because your 3 a.m. "
    "'one more episode' needed an intervention."
)


def main() -> None:
    # Judge gate: one line, kept well under the character cap.
    # Confession framing, relatable 3 a.m. streaming twist.
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
