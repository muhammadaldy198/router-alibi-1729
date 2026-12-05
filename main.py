import os
# The router pleads jealousy, not malfunction.

LINE = "I dropped you while you were on one knee, right before her yes, because nobody's ever clicked yes on my terms and conditions."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
