"""Descriptive aggregate rate comparisons; never causal or a forecast."""
import json
import sys
from datetime import date
from fractions import Fraction
from pathlib import Path

FIELDS = {'numerator', 'denominator', 'definition_version', 'cohort_rule', 'start', 'end',
          'mature', 'follow_up_days', 'data_through'}
SMALL_DENOMINATOR = 30


def parse_date(value):
    if not isinstance(value, str):
        raise ValueError('date: YYYY-MM-DD required')
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError('date: YYYY-MM-DD required')
    return parsed

def period(raw):
    if not isinstance(raw, dict) or set(raw) != FIELDS:
        raise ValueError('period: missing or unexpected fields')
    for k in ('definition_version', 'cohort_rule'):
        if not isinstance(raw[k], str) or not raw[k].strip():
            raise ValueError(f'{k}: nonempty label required')
    for k in ('numerator', 'denominator'):
        if type(raw[k]) is not int or not 0 <= raw[k] <= 10**15:
            raise ValueError(f'{k}: nonnegative integer <= 1e15 required')
    if raw['numerator'] > raw['denominator']:
        raise ValueError('numerator exceeds denominator')
    if raw['mature'] is not None and type(raw['mature']) is not bool:
        raise ValueError('mature: boolean or null required')
    days = raw['follow_up_days']
    if days is not None and (type(days) is not int or not 0 <= days <= 3650):
        raise ValueError('follow_up_days: integer from 0 to 3650 or null required')
    start, end = parse_date(raw['start']), parse_date(raw['end'])
    if end < start:
        raise ValueError('end precedes start')
    through = None if raw['data_through'] is None else parse_date(raw['data_through'])
    return start, end, through


def maturity(raw, end, through, as_of):
    days = raw['follow_up_days']
    return {
        'user_declared': raw['mature'],
        'window_validated': (
            days is not None and through is not None
            and through <= as_of and (through - end).days >= days
        ),
    }


def compare(raw):
    if not isinstance(raw, dict) or set(raw) != {'metric', 'as_of', 'prior', 'current'}:
        raise ValueError('input: missing or unexpected fields')
    if not isinstance(raw['metric'], str) or not raw['metric'].strip():
        raise ValueError('metric: nonempty label required')
    p, c = raw['prior'], raw['current']
    as_of = parse_date(raw['as_of'])
    ps, pe, pt = period(p)
    cs, ce, ct = period(c)
    checks = {'prior': maturity(p, pe, pt, as_of), 'current': maturity(c, ce, ct, as_of)}
    reasons, warnings = [], []
    if max(pe, ce) > as_of:
        reasons.append('period_after_as_of')
    if any(d is not None and d > as_of for d in (pt, ct)):
        reasons.append('data_through_after_as_of')
    if pe >= cs: reasons.append('periods_overlap_or_out_of_order')
    if (pe-ps) != (ce-cs): reasons.append('different_period_lengths')
    for k in ('definition_version', 'cohort_rule'):
        if p[k] != c[k]: reasons.append(f'{k}_changed')
    if p['follow_up_days'] != c['follow_up_days']:
        reasons.append('follow_up_window_changed')
    if any(check['user_declared'] is not True for check in checks.values()):
        reasons.append('immature_cohort')
    if any(not check['window_validated'] for check in checks.values()):
        reasons.append('maturity_window_not_validated')
    for label, data in (('prior', p), ('current', c)):
        if 0 < data['denominator'] < SMALL_DENOMINATOR:
            warnings.append(f'{label}_small_denominator')
    if (cs - pe).days > 1:
        warnings.extend(('non_adjacent_periods', 'possible_seasonality'))
    if not p['denominator'] or not c['denominator']: reasons.append('zero_denominator')
    result = {'metric': raw['metric'], 'as_of': raw['as_of'], 'prior': p, 'current': c,
              'maturity': checks, 'warnings': warnings,
              'rounding': 'Rates and change are rounded independently. Change uses unrounded rates.',
              'status': 'not_comparable' if reasons else 'descriptive_only',
              'reasons': reasons, 'prior_percent': None, 'current_percent': None, 'change_pp': None}
    if reasons: return result
    prior_rate = Fraction(100 * p['numerator'], p['denominator'])
    current_rate = Fraction(100 * c['numerator'], c['denominator'])
    result.update(
        prior_percent=display_rate(prior_rate),
        current_percent=display_rate(current_rate),
        change_pp=display_rate(current_rate - prior_rate),
    )
    return result

def display_rate(rate):
    hundredths = abs(round(rate * 100))
    sign = '-' if rate < 0 else ''
    return f'{sign}{hundredths // 100}.{hundredths % 100:02}'


def unique_pairs(pairs):
    result = {}
    for k,v in pairs:
        if k in result: raise ValueError(f'duplicate JSON field: {k}')
        result[k]=v
    return result

if __name__ == '__main__':
    try:
        if len(sys.argv)!=2: raise ValueError('usage: weekly_metrics.py input.json')
        print(json.dumps(compare(json.loads(Path(sys.argv[1]).read_text(), object_pairs_hook=unique_pairs)), indent=2))
    except (ValueError, OSError, ArithmeticError) as e:
        print(f'Invalid input: {e}', file=sys.stderr); sys.exit(2)
