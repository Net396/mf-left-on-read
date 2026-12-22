"""Entry: the funniest excuse for leaving someone on read.

One standalone sentence, written to entry.txt. A dead
phone, a charger in another room, and a walk that
somehow became a life decision.
"""
import os

TEXT = (
    "I left you on read because my phone was at 1%, the "
    "charger was in the other room, and that six-step walk felt "
    "like a commitment ceremony."
)


def check_line(line):
    # Believable setup, absurd escalation at the end.
    assert "on read" in line
    assert line.endswith("commitment ceremony.")
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT) <= 280, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
