# Licences and provenance

Open Marketing Playbook is the project. Loyalty Playbook is its first toolkit. The approved project subtitle is “Community-built playbooks, calculators and AI skills for marketers.”

## Copyright and attribution

Copyright 2026 Javier Ng Yang Zhi. Javier Ng Yang Zhi is the founding creator and rights holder of the original material to which he holds applicable rights. Contributors retain copyright in their contributions and license them under the terms below. Credit contributors by the names they have approved for publication.

For reuse of the CC BY 4.0 material, a suggested credit is “Loyalty Playbook, part of Open Marketing Playbook, by Javier Ng Yang Zhi, licensed under CC BY 4.0.” Include the source, a licence link or copy, supplied credit and notices, and an indication of changes. For Apache 2.0 material, follow the redistribution terms in the licence, including retention of applicable notices and marking modified files as required.

## Licence scope

Each path is assigned one applicable project licence for its original material.

| Paths | Applicable terms |
|---|---|
| `playbook/LOYALTY-OPERATING-PLAYBOOK.md` and `playbook/templates/**` | [Creative Commons Attribution 4.0 International](../LICENSES/CC-BY-4.0.txt) |
| `docs/examples/cafe-cashback.md`, including its "Copy this for another offer" worksheet | [Creative Commons Attribution 4.0 International](../LICENSES/CC-BY-4.0.txt) |
| `docs/examples/cafe-cashback.json`, `docs/examples/competitor-benchmark.md` and `docs/examples/renewal-review.md` | [Creative Commons Attribution 4.0 International](../LICENSES/CC-BY-4.0.txt) |
| `skills/**`, `.agents/skills/**`, `.claude/skills/**` | [Apache License 2.0](../LICENSE), including every skill's Markdown, embedded templates, reference files and examples |
| `loyaltyos/**`, `tools/**`, `evaluations/**`, `AGENTS.md`, `CLAUDE.md` | Apache 2.0, including the advisory worksheet, code, host adapters, tests, fixtures and historical evaluation protocol |
| All other project files | Apache 2.0 by default, including general documentation and feedback guidance in `docs/**`, root documentation, `.github/**`, `.gitignore` and `SHA256SUMS` |
| `LICENSE`, `LICENSES/CC-BY-4.0.txt` | Standard licence texts reproduced unchanged from the Apache-2.0 and CC-BY-4.0 entries in SPDX license-list-data. Each text carries its own terms. |

The matching benchmark worksheets are assigned by path. `playbook/templates/market-benchmark.md` is CC BY 4.0. `skills/loyalty-market-intelligence/assets/benchmark-worksheet.md` and its two host copies are Apache 2.0. Edits to the shared worksheet require contribution rights for both scopes. The skill's proposal template is also Apache 2.0. See [contribution terms](../CONTRIBUTING.md#rights).

## Linked sources and local review

The four numbered notes in the [operating guide](../playbook/LOYALTY-OPERATING-PLAYBOOK.md#templates-and-references) point to McKinsey and BCG for background, PostHog for experimentation documentation, IFRS for accounting follow-up, and Singapore's PDPC for Do Not Call guidance. The [quickstart](QUICKSTART.md#optional-ai-assistance) links host documentation for follow-up. Titles and links identify external sources. The project licences cover the original local material only. External pages, their rights and the current accuracy of the links or guidance were outside the local review.

The candidate was screened locally across narrative files, citations, templates, code, examples and contribution material. The review found no incorporated third-party passages, figures, logos or additional notices requiring retention. Quotes and source records used in examples are fictional. This conclusion is limited to the inspected files and the approved rights declaration. If a rights issue is identified, withhold the affected material until resolved.

## Baseline and changes

This candidate derives from the frozen v0.4 RC3 archive (SHA-256 `2e8c71589696e758659fe19bfb2248fc2bdfd47df4b9f98d8a292186ecfa34a2`) via beta staging (SHA-256 `be29def5d9703647325ff9f005eaf6b6bf01346919194d99c6edffcf87d6c82c`). The earlier Claude pilot archive was `18bd42e80ae5c24b6ec02fd185549e9a1c4f156dabf3e5127c641b7ed9b1bf2e`. See [the historical host checks](EVALUATION.md#historical-host-checks) for tested layouts.

This candidate updates current display names, licences, onboarding, contribution and disclosure guidance, and compatibility wording. It removes internal product planning references from current guidance. It retains the `loyaltyos/` technical path, skill IDs, version markers, offline behaviour, and historical benchmark results and limits. The original regression tests, visible fictional fixtures and development protocol are retained. Historical names in those records describe their original snapshot. The candidate omits private release and operator material and held-out material.

`skills/` is canonical. `.claude/skills/` and `.agents/skills/` reproduce its files. The 21 historical core hashes below describe the frozen RC3 and unedited staging baseline. Four canonical core files changed for presentation and licence wording, including removal of internal product references. Use the [candidate manifest](../SHA256SUMS) for current hashes.

The initial public beta wording updates the README and operating guide. The guide now points to the PDPC advisory PDF and explains the scope of the external references. The roadmap omits a proposed health check.

## Historical RC3 core fingerprints

```text
e06ed873ba51ecf709760e8a779d3c22ce256d84299864ce6bdd56f811ef5f16  loyaltyos/AGENT.md
7704f23e48eec939f5a31f066bae7c01540e2a5fc824dcf7bae7d077c3c4e8cb  loyaltyos/business-context.md
87e8a8f75ba40055cf78819d122b759f273e88516b7aa51dde3c6627fcb9ec36  loyaltyos/examples/renewal.json
0cce1e6736194b6239a603312b8379bb7a96786d4bb27be9973b9c31478a23c5  loyaltyos/scripts/weekly_metrics.py
09c3e38cfed15aa7f6133544b49e4369cf373216ca3ce77630c0c74ff2569c61  playbook/LOYALTY-OPERATING-PLAYBOOK.md
3a0325996412b3c7d253d50901b7af47b80028d200c6e012486748982bfdf021  playbook/templates/campaign-experiment.md
e78b0faca45f18fa373e59e44cc8ecb46137662bdfcb7b267fe4d4b60a93e3fe  playbook/templates/decision-log.md
8008bb7cee43427d1138156631a69cb1ff3dfe0fcaca3e0c37b3f5522a1874fc  playbook/templates/market-benchmark.md
78ee9383b5a9651039b34344f3e3d7c014c5cf9bbd3260751d5c114e3d579c2b  playbook/templates/programme-charter.md
05684388eae51d2e687182c50e003e054ab70020b7251c25ebda5c98a1aeedb9  playbook/templates/weekly-review.md
d31ed45cea833474dd0400765eb9ecc6a018d371ea3ee41764000b9dfe496aaa  skills/loyalty-market-intelligence/SKILL.md
8008bb7cee43427d1138156631a69cb1ff3dfe0fcaca3e0c37b3f5522a1874fc  skills/loyalty-market-intelligence/assets/benchmark-worksheet.md
323af8d6146dcf209c951e5b2db8b6505b2b78ee50122818e8825ce39618cafc  skills/loyalty-market-intelligence/assets/example.json
d48595eefef9828229f3c9a4a2a4e64e6cb2a40e7640f67444661407e3b220ee  skills/loyalty-market-intelligence/references/methodology.md
f327cdc4ec2d0634076e453f36e075491e55c28a8acd7811683aebb1581af246  skills/loyalty-market-intelligence/scripts/compare_observations.py
cc4e118c98ac01c42d211aba76c072ddaf902597c4ccfeedde67f76276f88e5e  skills/loyalty-programme-design/SKILL.md
2da82652fff92f6a45841d401513dcd4b051cd772a51669eabf475521903952e  skills/loyalty-programme-design/assets/example.json
b75a881a1534819b9ccef1ec5a3dc2132e77383667edad8c80a82b96aa187096  skills/loyalty-programme-design/assets/proposal-template.md
fcbe816bc1907cb968aa4602f539635f888cfa04d7e6c7ac25ad0b5a69eec584  skills/loyalty-programme-design/references/economics.md
0d2ae44e33a649eddbc862faeeb9b178cf2591717ecff8418960c1bf7dbb711b  skills/loyalty-programme-design/references/models.md
00e502e2f2074ce953591dbdc0014b074cda591e8289872b1d5ac01fbab5742e  skills/loyalty-programme-design/scripts/economics.py
```
