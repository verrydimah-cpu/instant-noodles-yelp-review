import os

LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2 a.m. in yesterday's "
    "unwashed mug, essay due at nine still untouched — great seasoning, "
    "awful management. I'm dinner, not a coping strategy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
