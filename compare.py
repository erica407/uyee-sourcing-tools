"""Read a copy of rfq.csv and list gaps and differences. Python 3.8+."""
import csv
import sys
from pathlib import Path

FIELDS = (
    'Scope',
    'Drawing and revision',
    'Bore',
    'Construction',
    'End A',
    'End B',
    'Length',
    'Length reference',
    'Elbow orientation',
    'Service conditions',
    'Evidence',
    'Quantity',
    'Delivery basis',
    'Currency',
    'Unit price',
    'One-time costs',
    'Per-shipment costs',
    'Delivery timing',
    'Payment',
    'Validity',
)
PENDING = {'', '-', '?', 'unknown', 'pending', 'tbd', 'tbc', 'under review', 'n/a'}


def norm(text):
    return ' '.join(text.split()).casefold()


def compare(path):
    with Path(path).open(newline='', encoding='utf-8-sig') as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != ['Field', 'What to confirm', 'Offer A', 'Offer B']:
            raise ValueError('Use the original four headers from rfq.csv.')
        offers = {}
        for number, row in enumerate(rows, 2):
            if len(row) != 4 or row[0] not in FIELDS or row[0] in offers:
                raise ValueError(f'Check column count or field name on row {number}.')
            offers[row[0]] = row[2:]
    if len(offers) != len(FIELDS):
        raise ValueError('Missing rows. Start with all the rows in rfq.csv.')
    for key in FIELDS:
        a, b = map(norm, offers[key])
        gaps = [side for side, value in [('A', a), ('B', b)] if value in PENDING]
        if gaps:
            yield f'{key} | clarify offer {", ".join(gaps)}'
        elif a != b:
            yield f'{key} | different entries'


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python compare.py example.csv')
    try:
        flags = list(compare(sys.argv[1]))
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(f'Input error: {error}')
    for flag in flags:
        print(flag)
    print(f'{len(flags)} fields to review. Text comparison only. Verify both offers against the drawing.')
