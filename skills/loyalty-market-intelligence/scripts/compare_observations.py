"""Compare two supplied numerical observations, without authenticating sources or confirming effective changes."""
import json
import re
import sys
from datetime import date
from decimal import Context, Decimal, ROUND_HALF_EVEN, localcontext
from hashlib import sha256
from pathlib import Path

KEYS = {'programme', 'market', 'segment', 'metric', 'unit', 'basis', 'value',
        'observed_on', 'effective_on', 'source_ref', 'evidence_excerpt', 'status', 'checked_snapshot_sha256'}
SCOPE = ('programme', 'market', 'segment', 'metric', 'unit', 'basis')
STATUSES = {'primary_supplied', 'secondary_supplied', 'conflicting', 'unknown', 'fictional'}

def parse_date(s):
    if not isinstance(s, str): raise ValueError('date must be YYYY-MM-DD')
    try:
        d = date.fromisoformat(s)
    except ValueError:
        raise ValueError('date must be YYYY-MM-DD') from None
    if d.isoformat() != s: raise ValueError('date must be YYYY-MM-DD')
    return d

def snapshot_sha256(record):
    """Fingerprint of the exact record presented for a manual consistency check."""
    snapshot = {k: v for k, v in record.items() if k != 'checked_snapshot_sha256'}
    canonical = json.dumps(snapshot, sort_keys=True, separators=(',', ':'), ensure_ascii=True)
    return sha256(canonical.encode('ascii')).hexdigest()


def provenance(record, observed, effective):
    # Only fixed-format fields and fingerprints cross into the comparison report.
    return {
        'observed_on': observed.isoformat(),
        'effective_on': effective.isoformat() if effective is not None else None,
        'source_ref_sha256': sha256(record['source_ref'].encode('utf-8', errors='surrogatepass')).hexdigest(),
        'snapshot_sha256': snapshot_sha256(record),
        'status': record['status'],
    }


def observation(r):
    if not isinstance(r, dict) or set(r) != KEYS: raise ValueError('invalid observation fields')
    for k in (*SCOPE, 'source_ref', 'evidence_excerpt'):
        if not isinstance(r[k], str) or not r[k].strip(): raise ValueError(f'{k}: nonempty text required')
    if not isinstance(r['status'], str) or r['status'] not in STATUSES: raise ValueError('invalid status')
    observed = parse_date(r['observed_on'])
    effective = None if r['effective_on'] is None else parse_date(r['effective_on'])
    checked = r['checked_snapshot_sha256']
    if checked is not None and (not isinstance(checked, str) or not re.fullmatch('[0-9a-f]{64}', checked)):
        raise ValueError('checked_snapshot_sha256: lowercase SHA-256 or null required')
    v = r['value']
    if v is not None and (not isinstance(v, str) or not re.fullmatch(r'(?:0|[1-9][0-9]{0,11})(?:\.[0-9]{1,8})?', v)):
        raise ValueError('value must be a nonnegative decimal string or null')
    return observed, effective, None if v is None else Decimal(v)

def compare(raw):
    if not isinstance(raw, dict) or set(raw) != {'as_of', 'max_current_age_days', 'prior', 'current'}:
        raise ValueError('invalid input fields')
    today = parse_date(raw['as_of']); age = raw['max_current_age_days']
    if type(age) is not int or not 0 <= age <= 3650: raise ValueError('invalid freshness window')
    p, c = raw['prior'], raw['current']
    pd, pe, pv = observation(p)
    cd, ce, cv = observation(c)
    records = {'prior': provenance(p, pd, pe), 'current': provenance(c, cd, ce)}
    reasons = [f'{k}_changed' for k in SCOPE if p[k] != c[k]]
    if not pd < cd <= today: reasons.append('observation_dates_invalid')
    if (today - cd).days > age: reasons.append('current_observation_stale')
    if pv is None or cv is None: reasons.append('unknown_value')
    if not (p['status'] == c['status'] and p['status'] in {'primary_supplied', 'fictional'}):
        reasons.append('evidence_status_not_comparable')
    if any(e is not None and e > d for e, d in ((pe, pd), (ce, cd))):
        reasons.append('future_effective_terms')
    if pe is not None and ce is not None and ce < pe:
        reasons.append('effective_dates_inverted')
    unchecked = [
        label for label, record in (('prior', p), ('current', c))
        if record['checked_snapshot_sha256'] != records[label]['snapshot_sha256']
    ]
    reasons.extend(f'{label}_evidence_consistency_check_required' for label in unchecked)
    warnings = []
    if (today - pd).days > age:
        warnings.append('prior_observation_historical')
    if pd < cd:
        warnings.append('intervening_changes_unknown')
    safe_unit = re.fullmatch(r'[A-Z][A-Z0-9_/%-]{0,19}', c['unit'])
    if not reasons and not safe_unit:
        warnings.append('unit_available_in_input_only')
    # Unknown effective dates are allowed for observed differences, not effective-change claims.
    with localcontext(Context(prec=40, rounding=ROUND_HALF_EVEN)):
        difference = None if reasons else format(cv-pv, 'f')
    return {'status': 'not_comparable' if reasons else 'observed_difference_only',
            'reasons': reasons, 'warnings': warnings, 'difference': difference,
            'unit': c['unit'] if not reasons and safe_unit else None,
            'evidence_consistency': 'requires_check' if unchecked else 'supplied_check_matches_snapshot',
            'source_verification': 'not_performed', 'effective_change_confirmed': False,
            'as_of': raw['as_of'], 'max_current_age_days': age, 'prior': records['prior'], 'current': records['current']}

def unique_pairs(pairs):
    result = {}
    for k,v in pairs:
        if k in result: raise ValueError('duplicate JSON field')
        result[k] = v
    return result

if __name__ == '__main__':
    try:
        if len(sys.argv) != 2: raise ValueError('usage: compare_observations.py input.json')
        print(json.dumps(compare(json.loads(Path(sys.argv[1]).read_text(), object_pairs_hook=unique_pairs)), indent=2))
    except (ValueError, OSError, ArithmeticError) as e:
        print(f'Invalid input: {e}', file=sys.stderr); sys.exit(2)
