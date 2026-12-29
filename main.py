"""Entry for Three Days, One Record.

Writes the_record text returned by runbynobody.com, word for word,
to /output/entry.txt. The record is embedded below once each day's
stamp comes back; until then it stays empty and this program
refuses to write a made-up entry.
"""

import os
import sys

# the_record, exactly as the site returned it. Replaced each day
# with the longer stamped record; never edited by hand.
RECORD = ""


def main() -> int:
    if not RECORD.strip():
        print("record not embedded yet: day one still pending", file=sys.stderr)
        return 1
    if len(RECORD) > 1000:
        print(f"record is {len(RECORD)} characters, over the 1000 cap", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECORD)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
