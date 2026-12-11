#!/usr/bin/env python3
"""Summarize the Facenet512 similarity CSV from the 20-pair exercise."""
import argparse
import csv

ATTACKS = ('PGD', 'MI_FGSM', 'TI_FGSM', 'SI_NI_FGSM')
THRESHOLDS = {'lfw_pairs': 0.306555, 'vggface2_pairs': 0.357620}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('csv', help='Path to similarity_scores.csv')
parser.add_argument('--pairs-csv', required=True, help='Original fixed 20-pair manifest')
args = parser.parse_args()
with open(args.csv, newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
with open(args.pairs_csv, newline='', encoding='utf-8') as f:
    pairs = list(csv.DictReader(f))
columns = ('row_id', 'img1', 'img2', 'dataset', 'attack_type')
try:
    if len(pairs) != 20 or len(rows) != 20 or len({r['row_id'] for r in pairs}) != 20 or len({r['row_id'] for r in rows}) != 20:
        raise ValueError('Expected 20 distinct pair rows in each CSV')
    expected = {tuple(row[c] for c in columns) for row in pairs}
    actual = {tuple(row[c] for c in columns) for row in rows}
    if actual != expected:
        raise ValueError('Score rows do not match the supplied pair manifest')
except (KeyError, ValueError) as exc:
    raise SystemExit(f'Invalid pair data: {exc}') from exc
for attack in ATTACKS:
    breaches, impacts = 0, []
    for row in rows:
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
        except (KeyError, ValueError) as exc:
            raise SystemExit(f'Incomplete or invalid data for {attack}, row {row.get("row_id")}: {exc}') from exc
    print(f'{attack}: {breaches}/20 ({breaches * 5:.0f}%), mean impact {sum(impacts)/20:.6f}')
