import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# One-line entry naming a real song and artist, with the repeat detail.
SENTENCE = (
    "I looped Robyn's 'Dancing On My Own' 23 times while pasta water "
    "boiled dry, replaying the chorus every time she sang about watching "
    "him kiss her, like heartbreak had a treadmill setting."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, os.path.basename(OUTPUT_PATH))
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
