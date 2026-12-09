# Open Marketing Playbook | v0.4 RC3 initial public beta

**Community-built playbooks, calculators and AI skills for marketers.**

## First toolkit: Loyalty Playbook

A portable advisory toolkit for loyalty, membership and lifecycle marketers: design sustainable programmes, review performance and understand competitor offers. It combines practitioner guidance with AI skills and transparent offline calculations.

See [licences and provenance](docs/PROVENANCE.md) for terms. Community submissions will open after private vulnerability reporting and a private conduct contact are verified. [Security reporting](SECURITY.md) is pending activation and receipt verification.

## What you can do today

| Workflow | Included capability |
|---|---|
| Design or change a membership programme | Reward economics, break-even scenarios, migration and measurement |
| Review performance | Loyalty Playbook weekly decision brief, cohort comparability, priorities |
| Benchmark a competitor | Market intelligence nominal calculations, evidence checks and commercial caveats |
| Learn or contribute | Operating Playbook, templates and practitioner feedback |

Try asking: “What needs to be true for a 5% cashback programme to break even?” Start with fictional or authorised non-confidential aggregate figures. The agent is advisory only; it does not connect to your CRM, send campaigns, or schedule anything.

## Get started

Start with the [manual quickstart](docs/QUICKSTART.md) and its fictional café example. You can use the playbook and templates without code or an AI account. The quickstart also covers optional host and calculator use.

| Host | Current evidence |
|---|---|
| Claude Code | MAP-14A validated six checks in the earlier project-scoped pilot layout only. See [the exact scope](docs/EVALUATION.md#historical-host-checks). Runtime on this beta is unverified. |
| Codex | Experimental. Earlier staging passed deterministic offline checks and isolated native discovery of both skills. Authenticated live invocation is unverified. |
| Google Antigravity (Gemini) and persistent hosts | Unverified. |
| Other agents and ordinary chat | Portable guidance only; native integration not validated |

## Explore

- [Loyalty Playbook guide](playbook/LOYALTY-OPERATING-PLAYBOOK.md)
- [Loyalty advisory instructions](loyaltyos/AGENT.md) and [business context worksheet](loyaltyos/business-context.md)
- [Programme design skill](skills/loyalty-programme-design/SKILL.md) and [Market intelligence skill](skills/loyalty-market-intelligence/SKILL.md)
- [Contribution guide](CONTRIBUTING.md), [roadmap](ROADMAP.md), [feedback worksheet](docs/PILOT-FEEDBACK.md)
- [Evaluation evidence and limitations](docs/EVALUATION.md) and [security and private disclosure](SECURITY.md)

## Contribute a marketing decision

No coding needed. When contributions open, bring a rights-cleared, anonymised practitioner experience, decision or piece of feedback. Describe what you wanted to achieve, your options and constraints, what you decided, what happened if shareable, and what the toolkit could do better. Use fictionalised or authorised aggregate information only. Budget caps, reward stacking and tier-upgrade rules are welcome scenario topics. See the [contribution guide](CONTRIBUTING.md).

## Local verification

From the folder root, with Python 3.9+:

```sh
python3 -I -B -m unittest discover -s evaluations -p 'test_*.py'
python3 -I -B tools/check_skill_copies.py
```

`skills/` is the source of truth. Keep both host copies identical after any reviewed change. Do not edit a copy in isolation. See contribution guide. The examples and visible checks are not blind evaluations.

## Limits

Scenario calculations are not forecasts or causal measurements. Missing data stays unknown. Human verification is required for checked market records; the helper cannot authenticate the reviewer. Models can still make mistakes. Follow your organisation's privacy, legal and finance policies; never upload customer records, credentials or confidential business data. No autonomous execution, persistent memory, scheduled workflows, production integration or financial commitment is included in this beta.
