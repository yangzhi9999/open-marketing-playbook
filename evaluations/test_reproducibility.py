"""Developer-authored checks; not independent held-out evidence."""
import copy
import importlib.util
import json
import random
import unittest
from decimal import localcontext, ROUND_UP, ROUND_DOWN, Decimal
from fractions import Fraction
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT/path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

e = load('e_rc', 'skills/loyalty-programme-design/scripts/economics.py')
w = load('w_rc', 'loyaltyos/scripts/weekly_metrics.py')
m = load('m_rc', 'skills/loyalty-market-intelligence/scripts/compare_observations.py')

def fixture(path): return json.loads((ROOT/path).read_text())
def money(x):
    # Exact rational arithmetic and Python's integer ties-to-even rounding.
    cents = round(x * 100)
    sign = '-' if x < 0 else ''
    return f'{sign}{abs(cents)//100}.{abs(cents)%100:02d}'
def oracle(n, s):
    z = {k: Fraction(str(v)) for k,v in s.items()}
    sales = n*z['active_share']*z['spend_per_active']
    gross = sales*z['gross_margin_rate']
    rewards = sales*z['reward_eligible_sales_share']*z['earn_rate']*z['redemption_share']*z['cost_per_face_unit']
    fees = z['fee_payers']*z['net_fee_per_payer']
    return gross+fees-rewards-z['other_costs']

class Reproducibility(unittest.TestCase):
    def setUp(self):
        self.a=fixture('skills/loyalty-programme-design/assets/example.json')
        self.b=fixture('loyaltyos/examples/renewal.json')
        self.c=fixture('skills/loyalty-market-intelligence/assets/example.json')
    def test_economics_context(self):
        self.a['baseline']['other_costs']='2000.005'
        expected=e.compare(self.a)
        self.assertEqual(expected['baseline']['other_costs'],'2000.00')
        for mode in (ROUND_UP, ROUND_DOWN):
            with localcontext() as ctx:
                ctx.prec=6;ctx.rounding=mode
                self.assertEqual(e.compare(self.a),expected)
    def test_weekly_context(self):
        self.b['prior'].update(numerator=1,denominator=3)
        self.b['current'].update(numerator=2,denominator=3)
        expected=w.compare(self.b)
        self.assertEqual(expected['change_pp'],'33.33')
        with localcontext() as ctx:
            ctx.prec=6;ctx.rounding=ROUND_UP
            self.assertEqual(w.compare(self.b),expected)
    def test_market_context(self):
        self.c['prior'].update(value='999999999999.12345678',
                               evidence_excerpt='Fictional fee SGD 999999999999.12345678')
        self.c['current'].update(value='0.00000001',
                                 evidence_excerpt='Fictional fee SGD 0.00000001')
        for side in ('prior', 'current'):
            record = self.c[side]
            record['checked_snapshot_sha256'] = m.snapshot_sha256(record)
        expected=m.compare(self.c)
        self.assertEqual(expected['difference'],'-999999999999.12345677')
        with localcontext() as ctx:
            ctx.prec=6;ctx.rounding=ROUND_UP
            self.assertEqual(m.compare(self.c),expected)
    def test_precision_rejected(self):
        self.a['baseline']['earn_rate']='0.123456789'
        with self.assertRaises(ValueError):e.compare(self.a)
    def test_trailing_zeroes_accepted(self):
        self.a['baseline']['earn_rate']='0.020000000000'
        self.assertEqual(e.number(self.a['baseline']['earn_rate'],'earn_rate'),Decimal('0.02'))
    def test_economics_exact_oracle(self):
        rng=random.Random(20261207)
        for i in range(100):
            x=copy.deepcopy(self.a);n=rng.randint(1,100000);x['eligible_customers']=n
            for key in ('baseline','proposed'):
                s=x[key]
                for field in e.RATES: s[field]=f'{rng.randint(0,100000000)/100000000:.8f}'
                s['spend_per_active']=f'{rng.randint(0,100000)/100:.2f}'
                s['cost_per_face_unit']=f'{rng.randint(0,300)/100:.2f}'
                s['fee_payers']=rng.randint(0,n)
                s['net_fee_per_payer']=rng.randint(0,150)
                s['other_costs']=rng.randint(0,10000)
            a,b=(oracle(n,x[k]) for k in ('baseline','proposed'))
            with self.subTest(i=i):
                out=e.compare(x)
                self.assertEqual(out['baseline']['net_contribution'],money(a))
                self.assertEqual(out['proposed']['net_contribution'],money(b))
                self.assertEqual(out['scenario_difference'],money(b-a))
    def test_large_magnitude_oracle(self):
        x=self.a;x['eligible_customers']='1000000000000000'
        for k in ('baseline','proposed'):
            x[k].update(spend_per_active='999999999999999.99999999', cost_per_face_unit='999999999999999.99999999',active_share='0.99999999', reward_eligible_sales_share='0.99999999',earn_rate='0.99999999',redemption_share='0.99999999')
        x['proposed']['other_costs']='100.005'
        n=int(x['eligible_customers']);a,b=(oracle(n,x[k]) for k in ('baseline','proposed'))
        r=e.compare(x)
        self.assertEqual(r['baseline']['net_contribution'],money(a))
        self.assertEqual(r['scenario_difference'],money(b-a))
    def test_weekly_prompt_dates(self):
        p=fixture('evaluations/participant-prompts.json')
        case=next(i for i in p['cases'] if i['id']=='LOS-01')
        for period in ('prior','current'):
            for k in ('start','end'): self.assertIn(self.b[period][k],case['prompt'])
