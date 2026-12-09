import copy
import importlib.util
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / 'skills' / 'loyalty-programme-design'
spec = importlib.util.spec_from_file_location('economics', ROOT/'scripts/economics.py')
economics = importlib.util.module_from_spec(spec)
spec.loader.exec_module(economics)

class Tests(unittest.TestCase):
    def setUp(self):
        self.x = json.loads((ROOT/'assets/example.json').read_text())
    def test_example(self):
        r = economics.compare(self.x)
        self.assertEqual(r['baseline']['net_contribution'], '148000.00')
        self.assertEqual(r['proposed']['reward_cost'], '22000.00')
        self.assertEqual(r['proposed']['net_contribution'], '138000.00')
        self.assertEqual(r['scenario_difference'], '-10000.00')
    def test_identical(self):
        self.x['proposed'] = copy.deepcopy(self.x['baseline'])
        self.assertEqual(economics.compare(self.x)['scenario_difference'], '0.00')
    def test_zero_redemption(self):
        self.x['proposed']['redemption_share'] = 0
        self.assertEqual(economics.compare(self.x)['scenario_difference'], '12000.00')
    def test_fees(self):
        self.x['proposed'].update(fee_payers=100, net_fee_per_payer=60)
        self.assertEqual(economics.compare(self.x)['scenario_difference'], '-4000.00')
    def test_eligible_share(self):
        self.x['proposed']['reward_eligible_sales_share'] = '0.5'
        self.assertEqual(economics.compare(self.x)['proposed']['reward_cost'], '11000.00')
    def test_existing_rewards(self):
        self.x['baseline'].update(earn_rate='0.02', redemption_share=1)
        self.assertEqual(economics.compare(self.x)['scenario_difference'], '0.00')
    def test_cost_over_face(self):
        self.x['proposed']['cost_per_face_unit'] = 2
        self.assertEqual(economics.compare(self.x)['scenario_difference'], '-32000.00')
    def test_rate_invalid(self):
        self.x['proposed']['earn_rate'] = 5
        with self.assertRaises(ValueError): economics.compare(self.x)
    def test_missing(self):
        del self.x['proposed']['gross_margin_rate']
        with self.assertRaises(ValueError): economics.compare(self.x)
    def test_negative(self):
        self.x['proposed']['other_costs'] = -1
        with self.assertRaises(ValueError): economics.compare(self.x)
    def test_nan(self):
        self.x['proposed']['earn_rate'] = 'NaN'
        with self.assertRaises(ValueError): economics.compare(self.x)
    def test_bool(self):
        self.x['proposed']['active_share'] = True
        with self.assertRaises(ValueError): economics.compare(self.x)
    def test_payers_over_cohort(self):
        self.x['proposed']['fee_payers'] = 10001
        with self.assertRaises(ValueError): economics.compare(self.x)
    def test_fractional_payers(self):
        self.x['proposed']['fee_payers'] = '1.5'
        with self.assertRaises(ValueError): economics.compare(self.x)
    def test_zero_cohort(self):
        self.x['eligible_customers'] = 0
        with self.assertRaises(ValueError): economics.compare(self.x)
    def test_unknown_field(self):
        self.x['proposed']['bonus'] = 1
        with self.assertRaises(ValueError): economics.compare(self.x)

    def test_duplicate_json(self):
        with self.assertRaises(ValueError):
            json.loads('{"earn_rate":0.01,"earn_rate":0.10}', object_pairs_hook=economics.unique_pairs)

if __name__ == '__main__': unittest.main()
