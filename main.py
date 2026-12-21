import os

LINE = (
    "Sorry, I did wake up: sat up, drank water, felt proud — "
    "then lay back down to celebrate and woke up in the sequel."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
