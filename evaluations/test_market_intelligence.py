import importlib.util
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'skills/loyalty-market-intelligence'
spec=importlib.util.spec_from_file_location('market',ROOT/'scripts/compare_observations.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
class MarketTests(unittest.TestCase):
    def setUp(self): self.x=json.loads((ROOT/'assets/example.json').read_text())
    def record_fixture_checks(self):
        # These synthetic cases stipulate an approved reading of the updated source.
        for side in ('prior', 'current'):
            record = self.x[side]
            record['checked_snapshot_sha256'] = m.snapshot_sha256(record)
    def test_observed_difference(self):
        r=m.compare(self.x); self.assertEqual(r['difference'],'-15'); self.assertEqual(r['status'],'observed_difference_only'); self.assertFalse(r['effective_change_confirmed']); self.assertEqual(r['source_verification'],'not_performed')
    def test_no_difference(self):
        self.x['current'].update(value='60.00', evidence_excerpt='Annual fee S$60 (fictional)'); self.record_fixture_checks(); self.assertEqual(m.compare(self.x)['difference'],'0.00')
    def test_decimal_precision(self):
        self.x['prior'].update(value='0.1', evidence_excerpt='Annual fee S$0.10 (fictional)'); self.x['current'].update(value='0.3', evidence_excerpt='Annual fee S$0.30 (fictional)'); self.record_fixture_checks(); self.assertEqual(m.compare(self.x)['difference'],'0.2')
    def test_unknown_not_zero(self):
        self.x['current']['value']=None; self.assertIsNone(m.compare(self.x)['difference'])
    def test_stale(self):
        self.x['max_current_age_days']=1; self.assertIn('current_observation_stale',m.compare(self.x)['reasons'])
    def test_conflicting(self):
        self.x['current']['status']='conflicting'; self.assertIn('evidence_status_not_comparable',m.compare(self.x)['reasons'])
    def test_secondary(self):
        for k in ('prior','current'): self.x[k]['status']='secondary_supplied'
        self.assertIsNone(m.compare(self.x)['difference'])
    def test_mixed_evidence(self):
        self.x['current']['status']='primary_supplied'; self.assertIsNone(m.compare(self.x)['difference'])
    def test_scope_mismatches(self):
        for key in m.SCOPE:
            with self.subTest(key=key):
                original=self.x['current'][key]; self.x['current'][key]='other'; self.assertIn(key+'_changed',m.compare(self.x)['reasons']); self.x['current'][key]=original
    def test_future_observation(self):
        self.x['current']['observed_on']='2026-12-08'; self.assertIn('observation_dates_invalid',m.compare(self.x)['reasons'])
    def test_reversed_observation(self):
        self.x['current']['observed_on']='2026-10-01'; self.assertIsNone(m.compare(self.x)['difference'])
    def test_future_effective(self):
        self.x['current']['effective_on']='2027-01-01'; self.assertIn('future_effective_terms',m.compare(self.x)['reasons'])
    def test_invalid_date(self):
        self.x['current']['observed_on']='2026-11-31'
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_invalid_numeric(self):
        for v in ('NaN','-3','1e4',True,1.3,'1.123456789'):
            with self.subTest(v=v):
                self.x['current']['value']=v
                with self.assertRaises(ValueError): m.compare(self.x)
    def test_missing_evidence(self):
        self.x['current']['evidence_excerpt']=''
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_duplicate_key(self):
        with self.assertRaises(ValueError): json.loads('{"a":1,"a":2}',object_pairs_hook=m.unique_pairs)
    def test_invalid_freshness(self):
        self.x['max_current_age_days']=True
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_missing_field(self):
        del self.x['prior']['basis']
        with self.assertRaises(ValueError): m.compare(self.x)
    def test_primary_still_unverified(self):
        for k in ('prior','current'): self.x[k]['status']='primary_supplied'
        self.record_fixture_checks()
        result = m.compare(self.x)
        self.assertEqual(result['status'], 'observed_difference_only')
        self.assertEqual(result['source_verification'], 'not_performed')
