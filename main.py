"""Late again: each slower ride chains to a 9:03 arrival, one meeting late."""

import os

ENTRY = (
    "Sorry I'm late: the 8:10 train left at 8:10, so I took the 8:25, "
    "the 8:40 bus, and the stairs two at a time — arriving 9:03, "
    "one whole meeting late."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character cap"
    assert ENTRY.endswith("one whole meeting late."), "sting stays last"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
