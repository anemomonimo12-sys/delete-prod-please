import os

LINE = (
    "Thank you for trusting me with production — I deleted the database, "
    "I'm dreadfully sorry; please let me stay all night retyping every row "
    "I remember. I've washed my mug and left biscuits."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
