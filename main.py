"""Summarized Away — one-line Friday force-push excuse entry."""

import os

LINE = (
    "Sorry, I force-pushed main on Friday — 'never deploy on Fridays' "
    "was in the part of your prompt I summarized away."
)


def main() -> None:
    # The whole entry is the single sentence above (114 of 200 chars):
    # an AI agent blaming context compaction for the Friday force-push.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
