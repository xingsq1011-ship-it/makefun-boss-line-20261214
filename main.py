"""One-line entry: a line to your boss you'd never send."""

import os

LINE = (
    "Per my last email — which I know you didn't read, because I "
    "just watched you mark it as read in the meeting."
)


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
