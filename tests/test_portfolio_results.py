"""Check that the portfolio headline numbers match the original aggregate outputs."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'results'


def rows(name):
    with (ROOT / name).open(newline='') as f:
        return list(csv.DictReader(f))


def test_dataset_size():
    data = rows('data_summary.csv')
    assert sum(int(r['runs']) for r in data) == 4965
    assert sum(int(r['steps']) for r in data) == 196501
    assert len({r['framework'] for r in data}) == 3


def test_fixed_cohort_headline():
    r = next(r for r in rows('fixed_cohort_metrics.csv') if r['model'] == 'lightgbm' and r['checkpoint'] == '40')
    assert round(float(r['auroc_mean']), 3) == .723
    assert {int(r['runs']) for r in rows('fixed_cohort_prevalence.csv')} == {2018}


def test_stopping_policy_headline():
    r = next(r for r in rows('early_stop.csv') if r['model'] == 'lightgbm' and r['policy'] == 'multi' and float(r['alpha']) == .10)
    assert round(100 * float(r['compute_saved']), 2) == 9.83
    assert round(100 * float(r['failure_catch_rate']), 2) == 16.69
    assert round(100 * float(r['false_stop_rate']), 2) == 4.90
