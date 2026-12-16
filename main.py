import os

LINE = "Kevin, all 14 pounds of cat, fell asleep on my legs at 6:38. I am furniture now. Furniture does not answer alarms."

def main() -> None:
    """Write the one-line snooze excuse to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
