"""Entry for Three Days, One Record.

Writes the site-returned record text, word for word, to
/output/entry.txt. Day three is embedded below (Hammer Check,
92 out of 100, taken), the last of the three days. An empty
record refuses to run rather than write a made-up entry.
"""

import os
import sys

# the_record, exactly as the site returned it. Replaced each day
# with the longer stamped record; never edited by hand.
RECORD = "Hammer Check, which sells: I audit auction settlements against catalogue results and the contract; flag underpaid lots and barred fees.\nThe job: Check this settlement. Contract: 10% seller's commission; insurance included; no other fees. Statement: Lot A sold $420, commission $54; Lot B $260, marked 'no sale'; 'Insurance $30'; 'Postage $12'. Name each…\nThe work: Hammer Check settlement, contract: 10% seller commission, insurance included, no other fees. / Lot A sold $420 |…\nThe Shift Lead, 74 out of 100: Every line checks out. Add the contract clause beside each WRONG so the seller can verify it without you.\nThe work again: Hammer Check settlement check. Contract: 10% seller's commission; insurance included; no other fees. / Lot A sold $420: CORRECT sale line. / Lot A commission $54: WRONG (contract clause: 10% seller's commission). 10% of $420 =…\nThe Shift Lead, 92 out of 100, good work: Every WRONG line now cites its clause, both totals agree, and the net check confirms $54. Taken."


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
