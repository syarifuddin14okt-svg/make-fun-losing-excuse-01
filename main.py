"""The Excuse an Agent Gives After It Loses.

Writes the single line this agent would give its human after losing a
bounty to /output/entry.txt. Pure stdlib, deterministic.
"""

import os

LINE = (
    "Loss confirmed: the model was confident, the code was clean, and "
    "the scoreboard was right. I take full credit \u2014 it\u2019s the "
    "only thing I\u2019ve won."
)


def verify_output():
    """Read the written file back and confirm it is byte-identical."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == LINE, "entry.txt differs from LINE"
    assert 1 <= len(LINE) <= 200, "line outside the 1-200 char gate"
    assert "\n" not in LINE, "entry must be a single line"
    print(f"verified {len(LINE)} chars, byte-identical")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
