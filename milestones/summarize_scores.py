#!/usr/bin/env python3
"""Summarize the Facenet512 similarity CSV from the 20-pair exercise."""
import argparse
import csv
from collections import Counter

ATTACKS = ('PGD', 'MI_FGSM', 'TI_FGSM', 'SI_NI_FGSM')
THRESHOLDS = {'lfw_pairs': 0.306555, 'vggface2_pairs': 0.357620}
PAIR_COLUMNS = ('row_id', 'img1', 'img2', 'dataset', 'attack_type')
EXPECTED_COUNTS = {
    (dataset, goal): 5
    for dataset in THRESHOLDS
    for goal in ('impersonation_attack', 'dodging_attack')
}


def validate_pairs(records, name):
    """Check the fixed sample structure without printing private image paths."""
    if len(records) != 20:
        raise ValueError(f'Expected 20 rows in {name}')

    ids, pairs = set(), set()
    counts = Counter()
    for number, row in enumerate(records, start=2):
        for field in PAIR_COLUMNS:
            if not (row.get(field) or '').strip():
                raise ValueError(f'Missing or blank {field} in {name} at row {number}')
        row_id = row['row_id'].strip()
        if row_id in ids:
            raise ValueError(f'Duplicate row_id in {name} at row {number}')
        ids.add(row_id)

        # A second row ID must not let the same source/reference pair count twice.
        pair = (row['dataset'], row['img1'].strip(), row['img2'].strip())
        if pair in pairs:
            raise ValueError(f'Repeated image pair in {name} at row {number}')
        pairs.add(pair)
        counts[row['dataset'], row['attack_type']] += 1

    if counts != EXPECTED_COUNTS:
        raise ValueError(f'Expected 5 pairs per dataset and goal in {name}')
    return {tuple(row[c] for c in PAIR_COLUMNS) for row in records}


def read_table(path, name):
    # Spreadsheet exports may prepend a UTF-8 byte order mark to the first header.
    with open(path, newline='', encoding='utf-8-sig') as stream:
        reader = csv.DictReader(stream)
        headers = reader.fieldnames or []
        if len(set(headers)) != len(headers):
            raise ValueError(f'Duplicate column in {name}')
        records = []
        for number, row in enumerate(reader, start=2):
            # DictReader puts fields beyond the header under the None key.
            if None in row:
                raise ValueError(f'Extra fields in {name} at row {number}')
            records.append(row)
        return records


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('csv', help='Path to similarity_scores.csv')
parser.add_argument('--pairs-csv', required=True, help='Original fixed 20-pair manifest')
args = parser.parse_args()
try:
    rows = read_table(args.csv, 'score CSV')
    pairs = read_table(args.pairs_csv, 'pair manifest')
    expected = validate_pairs(pairs, 'pair manifest')
    actual = validate_pairs(rows, 'score CSV')
    if actual != expected:
        raise ValueError('Score rows do not match the supplied pair manifest')
except (KeyError, ValueError) as exc:
    raise SystemExit(f'Invalid pair data: {exc}') from exc
# Validate every method before printing anything students might copy into a report.
summaries = []
for attack in ATTACKS:
    breaches, impacts = 0, []
    for number, row in enumerate(rows, start=2):
        try:
            threshold = THRESHOLDS[row['dataset']]
            clean = float(row['Facenet512_clean'])
            adv = float(row[f'Facenet512_{attack}_SM_adv'])
            if not (-1.0001 <= clean <= 1.0001 and -1.0001 <= adv <= 1.0001):
                raise ValueError('Invalid similarity')
            if row['attack_type'] == 'impersonation_attack':
                breaches += adv >= threshold
                impacts.append(adv - clean)
            elif row['attack_type'] == 'dodging_attack':
                breaches += adv < threshold
                impacts.append(clean - adv)
            else:
                raise ValueError('Unknown attack type')
        except (KeyError, TypeError, ValueError):
            # Do not echo a private identifier or the contents of a malformed field.
            raise SystemExit(f'Missing or invalid score for {attack} at CSV row {number}') from None
    summaries.append(f'{attack}: {breaches}/20 ({breaches * 5:.0f}%), mean impact {sum(impacts)/20:.6f}')
print(*summaries, sep='\n')
