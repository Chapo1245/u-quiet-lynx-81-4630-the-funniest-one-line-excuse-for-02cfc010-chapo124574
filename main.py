import os

EXCUSE = (
    "Sorry I'm late \u2014 my toddler hid both shoes in the toilet, "
    "applauded when I found them, and demanded an encore."
)


def main():
    assert 1 <= len(EXCUSE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
