# Loyalty Playbook quickstart for marketers

## Try it without code or AI

Pick the decision you need to make. Each fictional example shows the inputs, the arithmetic and what you can decide from it. Read it in your browser, then copy the linked template somewhere private to try it yourself.

| I want to… | Work through an example | Copy a template |
|---|---|---|
| **Design an offer** | [Should a café launch 5% cashback?](examples/cafe-cashback.md) Compare contribution with and without cashback. | [Programme charter](../playbook/templates/programme-charter.md) and [decision log](../playbook/templates/decision-log.md) |
| **Review renewals** | [Did fewer contracts renew?](examples/renewal-review.md) Check whether both groups had enough time to renew before comparing rates. | [Weekly review](../playbook/templates/weekly-review.md) |
| **Benchmark an offer** | [Should we respond to a lower observed membership fee?](examples/competitor-benchmark.md) Compare the terms before deciding whether to act. | [Market benchmark](../playbook/templates/market-benchmark.md) |

Use fictional data to practise. For real work, use a private copy and only authorised, non-confidential aggregate figures. Note what helped or was unclear in the [private feedback worksheet](PILOT-FEEDBACK.md).

## Optional AI assistance

If you already have a supported host installed, check the [host evidence](EVALUATION.md#historical-host-checks), download and extract the source ZIP as described below, and open the extracted folder in the host. Keep global skills and existing workspaces separate.

For an ordinary AI chat or a host that cannot find a native skill, attach or paste the files on the relevant row. Copy the matching fictional prompt from [the smoke tasks](SMOKE-TASKS.md). Ask for advice only, then check the assumptions and arithmetic yourself. The renewal and market prompts use different inputs from the worked pages; don't carry assumptions or results across cases.

| Workflow | Files to provide manually |
|---|---|
| Design an offer | [Programme design skill](../skills/loyalty-programme-design/SKILL.md), [model choices](../skills/loyalty-programme-design/references/models.md), [economics](../skills/loyalty-programme-design/references/economics.md) and [proposal template](../skills/loyalty-programme-design/assets/proposal-template.md) |
| Review renewals | [Advisory instructions](../loyaltyos/AGENT.md), [operating playbook](../playbook/LOYALTY-OPERATING-PLAYBOOK.md) and [weekly review template](../playbook/templates/weekly-review.md) |
| Benchmark an offer | [Market intelligence skill](../skills/loyalty-market-intelligence/SKILL.md), [benchmark methodology](../skills/loyalty-market-intelligence/references/methodology.md) and [benchmark worksheet](../skills/loyalty-market-intelligence/assets/benchmark-worksheet.md) |

Never upload customer records, credentials or confidential business data. Use the [business worksheet](../loyaltyos/business-context.md) with fictional inputs or in a private, authorised copy.

Claude Code uses `.claude/skills/` and `CLAUDE.md`. Codex and Antigravity use `.agents/skills/` and `AGENTS.md`. These files are project-local guidance. Host settings determine actual permissions. Manual reading does not establish native invocation.

Host documentation for follow-up: [Claude Code skills](https://code.claude.com/docs/en/skills), [Codex skills](https://developers.openai.com/plugins/concepts/skills), [Antigravity skills](https://antigravity.google/docs/skills/) and [Antigravity plans](https://antigravity.google/pricing).

## Optional calculators

Only run these commands if you authorise local execution. No extra packages or API keys are needed. You can use the worked pages without installing anything.

1. Download the [GitHub source ZIP](https://github.com/yangzhi9999/open-marketing-playbook/archive/refs/heads/main.zip) and extract it.
2. Open a terminal in the extracted `open-marketing-playbook-main` folder, where you can find `README.md`. Run `python3 --version`; you need Python 3.9 or newer.
3. From that folder, copy and run one line at a time. Each command reads the named fictional JSON file and prints its result in the terminal.

```sh
python3 -I -B skills/loyalty-programme-design/scripts/economics.py docs/examples/cafe-cashback.json
python3 -I -B loyaltyos/scripts/weekly_metrics.py loyaltyos/examples/renewal.json
python3 -I -B skills/loyalty-market-intelligence/scripts/compare_observations.py skills/loyalty-market-intelligence/assets/example.json
```

| Command | What you should see |
|---|---|
| Café cashback | Annual net contribution of **SGD 30,000.00** without cashback and **SGD 25,000.00** with cashback, a difference of **−SGD 5,000.00**. Break-even active share is `3/5` (**60%**) with spend per buyer and other inputs held fixed. This is a scenario, not a sales forecast or a measured effect. |
| Renewal | **60.00% → 50.00%**, a change of **−10.00 percentage points**. See the [expected JSON](../evaluations/weekly-example-result.json). It describes the two periods, not why renewals fell. |
| Museum membership | An observed annual fee difference of **−SGD 15**. See the [expected JSON](../evaluations/market-example-result.json). The helper neither verifies the source nor confirms an effective change date. The fixture's prefilled digests are examples only, not real human attestations. |

The design skill also ships a [separate 10,000-customer example](../skills/loyalty-programme-design/assets/example.json) with different assumptions. Its **−SGD 10,000.00** result is not the café result.
