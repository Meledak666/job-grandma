import os

LINE = "Grandma, I run a funeral home's Facebook page, posting 'Happy Monday' at nine for 4,000 followers who only came to read the obituaries."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
