"""Offline scenario comparison. Python 3 standard library only."""
import json
import re
import sys
from decimal import Context, Decimal, InvalidOperation, ROUND_HALF_EVEN, localcontext
from fractions import Fraction
from pathlib import Path

RATES = ('active_share', 'gross_margin_rate', 'reward_eligible_sales_share', 'earn_rate', 'redemption_share')
FIELDS = RATES + ('spend_per_active', 'cost_per_face_unit', 'fee_payers', 'net_fee_per_payer', 'other_costs')

def number(value, field):
    if isinstance(value, bool) or not isinstance(value, (str, int, float, Decimal)):
        raise ValueError(f'{field}: expected a number')
    if isinstance(value, str) and not re.fullmatch(r'(?:0|[1-9][0-9]*)(?:\.[0-9]+)?', value):
        raise ValueError(f'{field}: expected canonical nonnegative decimal text')
    try:
        v = Decimal(str(value))
    except InvalidOperation as e:
        raise ValueError(f'{field}: invalid number') from e
    if not v.is_finite() or v < 0 or v > Decimal('1e15'):
        raise ValueError(f'{field}: expected finite nonnegative value <= 1e15')
    if not v:
        return Decimal(0)
    # Remove trailing fractional zeroes without using the ambient context.
    t = v.as_tuple()
    stop, exponent = len(t.digits), t.exponent
    while exponent < 0 and t.digits[stop - 1] == 0:
        stop -= 1
        exponent += 1
    if exponent < -8:
        raise ValueError(f'{field}: at most eight meaningful fractional digits')
    return Decimal((t.sign, t.digits[:stop], exponent))


def scenario_inputs(n, raw):
    if not isinstance(raw, dict) or set(raw) != set(FIELDS):
        raise ValueError('scenario: missing or unexpected fields')
    x = {k: number(raw[k], k) for k in FIELDS}
    for k in RATES:
        if x[k] > 1:
            raise ValueError(f'{k}: expected decimal fraction between 0 and 1')
    if x['fee_payers'] > n or x['fee_payers'] != x['fee_payers'].to_integral_value():
        raise ValueError('fee_payers: must be a whole count within cohort')
    return x


def scenario(n, raw):
    return calculate(n, scenario_inputs(n, raw))


def calculate(n, x):
    sales = n * x['active_share'] * x['spend_per_active']
    gross = sales * x['gross_margin_rate']
    rewards = sales * x['reward_eligible_sales_share'] * x['earn_rate'] * x['redemption_share'] * x['cost_per_face_unit']
    fees = x['fee_payers'] * x['net_fee_per_payer']
    return {'sales': sales, 'gross_contribution': gross, 'reward_cost': rewards, 'fee_contribution': fees, 'other_costs': x['other_costs'], 'net_contribution': gross + fees - rewards - x['other_costs']}

def break_even(n, proposed, target):
    """Find where proposed net reaches baseline over the closed interval [0, 1]."""
    at_zero = calculate(n, {**proposed, 'active_share': 0})['net_contribution']
    at_one = calculate(n, {**proposed, 'active_share': 1})['net_contribution']
    slope = at_one - at_zero
    result = {
        'slope': 'positive' if slope > 0 else 'negative' if slope < 0 else 'zero',
        'status': 'unattainable',
        'threshold_active_share_exact': None,
        'qualifying_direction': None,
    }
    if slope == 0 and target == at_zero:
        result['status'] = 'all_shares_equal_baseline'
    elif min(at_zero, at_one) > target:
        result['status'] = 'all_shares_exceed_baseline'
    elif slope and min(at_zero, at_one) <= target <= max(at_zero, at_one):
        threshold = Fraction(target - at_zero) / Fraction(slope)
        result.update(
            status='threshold_within_bounds',
            threshold_active_share_exact=str(threshold),
            qualifying_direction='at_or_above' if slope > 0 else 'at_or_below',
        )
    return result


def compare(raw):
    if not isinstance(raw, dict) or set(raw) != {'currency','horizon','eligible_customers','baseline','proposed'}:
        raise ValueError('input: missing or unexpected fields')
    for k in ('currency','horizon'):
        if not isinstance(raw[k], str) or not raw[k].strip():
            raise ValueError(f'{k}: nonempty label required')
    n = number(raw['eligible_customers'], 'eligible_customers')
    if n == 0 or n != n.to_integral_value():
        raise ValueError('eligible_customers: positive whole count required')
    with localcontext(Context(prec=120, rounding=ROUND_HALF_EVEN)):
        inputs = {k: scenario_inputs(n, raw[k]) for k in ('baseline', 'proposed')}
        b, p = (calculate(n, inputs[k]) for k in ('baseline', 'proposed'))
        delta = p['net_contribution'] - b['net_contribution']

        def display(v):
            return format(v.quantize(Decimal('0.01')), 'f')

        warnings = [
            f'{k}_fee_payers_exceed_modeled_active_customers'
            for k, x in inputs.items() if x['fee_payers'] > n * x['active_share']
        ]
        return {
            'currency': raw['currency'], 'horizon': raw['horizon'],
            'baseline': {k: display(v) for k, v in b.items()},
            'proposed': {k: display(v) for k, v in p.items()},
            'scenario_difference': display(delta),
            'break_even': break_even(n, inputs['proposed'], b['net_contribution']),
            'warnings': warnings,
            'rounding': 'Amounts are rounded independently for display. Net and difference use unrounded amounts.',
            'status': 'scenario_not_forecast',
        }


def unique_pairs(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError(f'duplicate JSON field: {k}')
        result[k] = v
    return result

if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('usage: economics.py input.json')
        data = json.loads(Path(sys.argv[1]).read_text(), parse_float=Decimal, object_pairs_hook=unique_pairs)
        print(json.dumps(compare(data), indent=2))
    except (ValueError, OSError, ArithmeticError) as e:
        print(f'Invalid input: {e}', file=sys.stderr)
        sys.exit(2)
