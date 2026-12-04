"""The One Percent Excuse: one line, spoken by the laptop, at one percent."""

LINE = "At 1%, after 1,000 cycles, I'm done going in circles for you."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
