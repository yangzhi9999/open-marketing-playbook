import copy
import importlib.util
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'loyaltyos'
spec=importlib.util.spec_from_file_location('weekly_metrics',ROOT/'scripts/weekly_metrics.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
class Tests(unittest.TestCase):
    def setUp(self): self.x=json.loads((ROOT/'examples/renewal.json').read_text())
    def test_example(self):
        r=m.compare(self.x); self.assertEqual((r['prior_percent'],r['current_percent'],r['change_pp'],r['status']),('60.00','50.00','-10.00','descriptive_only'))
    def test_zero_rate(self):
        self.x['current']['numerator']=0; self.assertEqual(m.compare(self.x)['change_pp'],'-60.00')
    def test_zero_denominator(self):
        self.x['current'].update(numerator=0,denominator=0); r=m.compare(self.x); self.assertIsNone(r['change_pp']); self.assertIn('zero_denominator',r['reasons'])
    def test_immature(self):
        self.x['current']['mature']=False; self.assertIn('immature_cohort',m.compare(self.x)['reasons'])
    def test_definition(self):
        self.x['current']['definition_version']='v2'; self.assertIn('definition_version_changed',m.compare(self.x)['reasons'])
    def test_cohort(self):
        self.x['current']['cohort_rule']='all members'; self.assertIn('cohort_rule_changed',m.compare(self.x)['reasons'])
    def test_length(self):
        self.x['current']['end']='2026-11-26'; self.assertIn('different_period_lengths',m.compare(self.x)['reasons'])
    def test_overlap(self):
        self.x['current']['start']='2026-10-28'; self.assertIn('periods_overlap_or_out_of_order',m.compare(self.x)['reasons'])
    def test_overcount(self):
        self.x['current']['numerator']=201
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_boolean(self):
        self.x['current']['numerator']=True
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_negative(self):
        self.x['current']['numerator']=-1
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_fraction(self):
        self.x['current']['numerator']=0.5
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_invalid_date(self):
        self.x['current']['end']='2026-11-31'
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_reverse_date(self):
        self.x['current']['end']='2026-10-01'
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_unknown_field(self):
        self.x['prior']['other']=1
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_duplicate_key(self):
        with self.assertRaises(ValueError): json.loads('{"a":1,"a":2}',object_pairs_hook=m.unique_pairs)
    def test_missing_field(self):
        del self.x['prior']['mature']
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_unrounded_difference(self):
        self.x['prior'].update(numerator=1,denominator=3); self.x['current'].update(numerator=2,denominator=3)
        self.assertEqual(m.compare(self.x)['change_pp'],'33.33')
