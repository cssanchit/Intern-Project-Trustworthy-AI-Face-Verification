"""CLI checks using only invented CSV rows. No images, models or downloads."""
import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / 'milestones' / 'summarize_scores.py'
METHODS = ('PGD', 'MI_FGSM', 'TI_FGSM', 'SI_NI_FGSM')


class SummaryTests(unittest.TestCase):
    def setUp(self):
        self.pairs = []
        for dataset in ('lfw_pairs', 'vggface2_pairs'):
            for goal in ('impersonation_attack', 'dodging_attack'):
                for _ in range(5):
                    n = len(self.pairs)
                    self.pairs.append(dict(row_id=str(n), dataset=dataset, attack_type=goal,
                                           img1=f'fake/source-{n}', img2=f'fake/reference-{n}'))

    def summarize(self, scores=None, duplicate_in=None, encoding="utf-8",
                  extra_in=None, extra_fields=()):
        # Both files intentionally share the same metadata unless testing a mismatch.
        scores = [row.copy() for row in (self.pairs if scores is None else scores)]
        for row in scores:
            row.setdefault('Facenet512_clean', 0.5)
            for method in METHODS:
                row.setdefault(f'Facenet512_{method}_SM_adv', 0.5)
        with tempfile.TemporaryDirectory() as temp:
            for name, records in [('pairs.csv', self.pairs), ('scores.csv', scores)]:
                with (Path(temp) / name).open('w', encoding=encoding, newline='') as stream:
                    fields = list(records[0])
                    if name == duplicate_in:
                        fields.append(fields[-1])
                    writer = csv.DictWriter(stream, fieldnames=fields)
                    writer.writeheader()
                    if name == extra_in:
                        writer.writerows(records[:-1])
                        # DictWriter cannot emit surplus fields; write the last row directly.
                        csv.writer(stream).writerow(
                            [records[-1].get(field, '') for field in fields] + list(extra_fields))
                    else:
                        writer.writerows(records)
            return subprocess.run(
                [sys.executable, str(SCRIPT), 'scores.csv', '--pairs-csv', 'pairs.csv'],
                cwd=temp, capture_output=True, text=True, check=False,
            )

    def assert_invalid(self, message, scores=None):
        result = self.summarize(scores)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, '')
        self.assertIn(message, result.stderr)
        self.assertNotIn('fake/', result.stderr)

    def test_balanced_sample_preserves_output_even_if_scores_reordered(self):
        result = self.summarize(reversed(self.pairs))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            f'{name}: 10/20 (50%), mean impact 0.000000' for name in METHODS
        ])

    def test_blank_identifiers_or_image_paths(self):
        for field in ('row_id', 'img1', 'img2'):
            with self.subTest(field=field):
                original = self.pairs[0][field]
                self.pairs[0][field] = '   '
                self.assert_invalid(f'Missing or blank {field}')
                self.pairs[0][field] = original

    def test_duplicate_headers_fail_without_printing_private_values(self):
        for name in ('scores.csv', 'pairs.csv'):
            with self.subTest(name=name):
                result = self.summarize(duplicate_in=name)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, '')
                self.assertIn('Duplicate column', result.stderr)
                self.assertNotIn('fake/', result.stderr)

    def test_extra_row_fields_fail_without_printing_private_values(self):
        for filename, name in [('scores.csv', 'score CSV'), ('pairs.csv', 'pair manifest')]:
            for extra_fields in [('fake/private,extra',), ('',), ('fake/extra', '')]:
                with self.subTest(filename=filename, extra_fields=extra_fields):
                    result = self.summarize(extra_in=filename, extra_fields=extra_fields)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, '')
                    self.assertEqual(result.stderr,
                                     f'Invalid pair data: Extra fields in {name} at row 21\n')

    def test_named_extra_columns_and_quoted_values_remain_valid(self):
        expected = self.summarize()
        self.assertEqual(expected.returncode, 0, expected.stderr)
        for row in self.pairs:
            row['img1'] += ', "quoted"'
            row['notes'] = 'fake/optional, "quoted"'
        result = self.summarize(encoding='utf-8-sig')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected.stdout)

    def test_utf8_bom_preserves_first_column(self):
        result = self.summarize(encoding='utf-8-sig')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, self.summarize().stdout)

    def test_duplicate_id(self):
        self.pairs[1]['row_id'] = self.pairs[0]['row_id']
        self.assert_invalid('Duplicate row_id')

    def test_repeated_pair_with_new_id(self):
        self.pairs[1] = dict(self.pairs[0], row_id='1')
        self.assert_invalid('Repeated image pair')

    def test_twenty_rows_but_wrong_group_counts(self):
        # Overall totals stay 10/10 per dataset and per goal, but cells are 4/6.
        self.pairs[0]['attack_type'], self.pairs[-1]['attack_type'] = (
            self.pairs[-1]['attack_type'], self.pairs[0]['attack_type'])
        self.assert_invalid('Expected 5 pairs per dataset and goal')

    def test_missing_score_row(self):
        self.assert_invalid('Expected 20 rows in score CSV', self.pairs[:-1])

    def test_missing_manifest_row(self):
        self.pairs.pop()
        self.assert_invalid('Expected 20 rows in pair manifest')

    def test_missing_column_in_scores(self):
        scores = [row.copy() for row in self.pairs]
        for row in scores:
            del row['img1']
        self.assert_invalid('Missing or blank img1 in score CSV', scores)

    def test_unexpected_pair_in_score_csv(self):
        scores = [row.copy() for row in self.pairs]
        scores[-1]['img2'] = 'fake/other-reference'
        self.assert_invalid('Score rows do not match', scores)

    def test_bad_score_in_last_method_suppresses_partial_report(self):
        for invalid in ('', 'NaN', '1.5', 'fake/private-path'):
            with self.subTest(value=invalid):
                scores = [row.copy() for row in self.pairs]
                scores[-1]['Facenet512_SI_NI_FGSM_SM_adv'] = invalid
                self.assert_invalid('Missing or invalid score', scores)

    def test_equality_counts_as_a_match_for_both_goals(self):
        # Vary one group at a time so opposite errors cannot cancel out.
        for goal, expected in [('impersonation_attack', 20), ('dodging_attack', 0)]:
            with self.subTest(goal=goal):
                scores = [row.copy() for row in self.pairs]
                for row in scores:
                    threshold = 0.306555 if row['dataset'] == 'lfw_pairs' else 0.357620
                    value = threshold if row['attack_type'] == goal else 0.0
                    row['Facenet512_clean'] = value
                    for method in METHODS:
                        row[f'Facenet512_{method}_SM_adv'] = value
                result = self.summarize(scores)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.count(f': {expected}/20 '), 4)


if __name__ == '__main__':
    unittest.main()
