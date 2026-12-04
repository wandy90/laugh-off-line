import os

LINE = "My most-played song on Spotify Wrapped this year is my bank's hold music — my money and I are both on hold."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
