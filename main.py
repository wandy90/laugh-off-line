import os

# The turn: "on hold" does double duty — the bank's hold music the narrator
# keeps hearing, and the stalled state of both the money and its owner.
LINE = "My most-played song on Spotify Wrapped this year is my bank's hold music — my money and I are both on hold."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back self-check: the sealed gate only accepts UTF-8 text of
    # 1-200 characters that is not whitespace-only, so confirm the file on
    # disk holds exactly the intended line before exiting cleanly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not hold the intended line"
    assert 1 <= len(written) <= 200, "entry.txt length outside the 1-200 gate"
    assert written.strip(), "entry.txt must not be whitespace-only"


if __name__ == "__main__":
    main()
