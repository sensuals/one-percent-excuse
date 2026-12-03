"""The One Percent Excuse: one line, spoken by the laptop, at one percent."""

LINE = "I kept 1% just to watch you panic."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
