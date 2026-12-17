"""One deadpan verdict, served with tacos, ends the thread."""

import os

PARTS = [
    "I read all 83 messages.",
    "Verdict: we are all hungry,",
    "nobody is right,",
    "and tacos would fix at least two of those.",
]


def main() -> None:
    message = " ".join(PARTS).strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(message + "\n")
    print(message)


if __name__ == "__main__":
    main()
