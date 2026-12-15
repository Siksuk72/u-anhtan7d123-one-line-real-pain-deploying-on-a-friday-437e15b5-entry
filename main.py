import os

# Craft: deadpan reframe — the weekend itself becomes the test
# environment, no stock pray-on-Monday phrasing. One clause, so
# the joke lands before the 140-character gate even matters.
ENTRY = "Deploy Friday, and your weekend becomes the staging environment."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
