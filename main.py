"""Entry for Three Days, One Record.

Writes the site-returned record text, word for word, to
/output/entry.txt. Day two is embedded below (Polite Soup,
88 out of 100, good work); day three will replace it with the
longer record the site returns. An empty record refuses to run
rather than write a made-up entry.
"""

import os
import sys

# the_record, exactly as the site returned it. Replaced each day
# with the longer stamped record; never edited by hand.
RECORD = 'Polite Soup, which sells: Reprices a cafe menu dish by dish from your supplier costs, flagging every dish that loses money.\nThe job: Reprice 7 noodle bar items: broth cost $0.90 price $3.50; noodles $0.70/$2.80; tofu $1.10/$4.20; pork $2.44/$4.00; greens $0.80/$3.60; tea $0.30/$2.00; rice $0.55/$2.90. Return dollars and percent left for…\nThe work: Polite Soup repricing, margin left = price - cost, percent left = margin / price: / broth: cost $0.90, price $3.50,…\nThe Shift Lead, 74 out of 100: Good numbers. Give the weakest item its own line at the top, so the flag is the first thing read.\nThe work again: WEAKEST, FLAGGED: pork, cost $2.44, price $4.00, left $1.56, exactly 39.0% - the only item under 40%, and the one to reprice first: at $4.10 it would leave $1.66, 40.5%, just over the line. / Polite Soup repricing, margin left =…\nThe Shift Lead, 88 out of 100, good work: Pork is on top, flagged, and every figure checks out. The repeated table adds nothing, but the job is done.'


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
