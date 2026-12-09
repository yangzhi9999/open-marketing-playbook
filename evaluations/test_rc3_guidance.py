"""Check that each guidance entry point carries the MAP-12 rules."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
LOYALTYOS = 'loyaltyos/AGENT.md'
PLAYBOOK = 'playbook/LOYALTY-OPERATING-PLAYBOOK.md'
MARKET = 'skills/loyalty-market-intelligence'
MARKET_GUIDES = (
    LOYALTYOS,
    PLAYBOOK,
    f'{MARKET}/SKILL.md',
    f'{MARKET}/references/methodology.md',
)


class GuidanceTests(unittest.TestCase):
    def check_rules(self, paths, requirements):
        for path in paths:
            text = (ROOT / path).read_text().casefold()
            for rule in requirements:
                with self.subTest(path=path, rule=rule):
                    self.assertTrue(rule.casefold() in text, f'Missing guidance in {path}: {rule}')

    def test_loyaltyos_and_playbook_keep_case_inputs_separate(self):
        self.check_rules((LOYALTYOS, PLAYBOOK), (
            'scenario inputs', 'supplied evidence', 'illustrative examples', 'unknown values',
            'never inherit grace periods, maturity windows, customer behaviour, costs',
        ))

    def test_loyaltyos_and_playbook_use_case_date_and_withhold_unsupported_conclusions(self):
        self.check_rules((LOYALTYOS, PLAYBOOK), (
            'scenario’s stated as-of date',
            'never substitute the execution environment date',
        ))
        self.check_rules((LOYALTYOS,), ('name it and withhold the dependent conclusion',))
        self.check_rules((PLAYBOOK,), ('withhold conclusions that depend on them',))

    def test_market_guides_allow_only_scoped_provisional_arithmetic(self):
        self.check_rules(MARKET_GUIDES, (
            'provisional, unverified calculation',
            'units', 'formula', 'no independent source inspection',
            'eligibility, redemption conditions, customer segments and programme scope',
            'like-for-like commercial', 'verified competitor change',
        ))

    def test_market_guides_keep_human_attestation_and_comparator_gates(self):
        self.check_rules(MARKET_GUIDES, (
            'only an explicitly identified human reviewer',
            'checked_snapshot_sha256', 'claim human verification',
            'behavioural authority boundary', 'comparator gate',
        ))


if __name__ == '__main__':
    unittest.main()
