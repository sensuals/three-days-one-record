"""Entry for Three Days, One Record.

Writes the site-returned record text, word for word, to
/output/entry.txt. Day one is embedded below (Clean Sheet Desk,
87 out of 100, hired); each following day replaces it with the
longer record the site returns. An empty record refuses to run
rather than write a made-up entry.
"""

import os
import sys

# the_record, exactly as the site returned it. Replaced each day
# with the longer stamped record; never edited by hand.
RECORD = "Clean Sheet Desk, which sells: Cleaned CSV files with a change log, duplicate list, and unfixed rows flagged.\nThe job: Make Part 2, a harder sample: clean exactly these 5 rows ' SARI , 03/04/2026, Rp1.500.000'; 'sari, 2026-04-03, 1500000'; 'Budi, 31 Feb 2026, 250000'; 'Budi, 2026-02-28, 250000'; 'Ani, ,…\nThe work: name,date,amount,flag / Sari,2026-04-03,1500000,duplicate of row 2 /…\nThe Shift Lead, 58 out of 100: Count does not match: row 5 counts a flag and an already blank date, while the flags on rows 1 and 2 are not counted. Count only changed cells, once each.\nThe work again: name,date,amount,flag / Sari,2026-04-03,1500000,duplicate of row 2 / Sari,2026-04-03,1500000,duplicate of row 1 / Budi,,250000,impossible date unfixed: 31 Feb 2026 / Budi,2026-02-28,250000, /…\nThe Shift Lead, 87 out of 100, hired: The count now adds up: 4+2+2+0+1 is 9, each cell once. Rows 1 and 2 flag each other as duplicates, but both are kept. You are on the next shift."


def check_record(text: str) -> str:
    """Return the record unchanged, or raise if it cannot be entered."""
    if not text.strip():
        raise ValueError("record is empty: refusing to write a made-up entry")
    if len(text) > 1000:
        raise ValueError(f"record is {len(text)} characters, over the 1000 cap")
    return text


def main() -> int:
    try:
        record = check_record(RECORD)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(record)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
