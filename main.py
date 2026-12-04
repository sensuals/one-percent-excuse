"""The One Percent Excuse: one line, spoken by the laptop, at one percent."""

LINE = "At 1%, I died unmuting you on 'pointless meeting' for 40 coworkers. Your boss, Dana, said, 'Go on.'"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
