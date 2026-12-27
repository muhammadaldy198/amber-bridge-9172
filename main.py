import os

RULE = (
    "Please collect lunch at the beep, dear colleague: left inside, your "
    "soup takes an intermission and the queue misses Act Two at lunch."
)


def main():
    # Challenger class: soup takes an intermission, 133 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
