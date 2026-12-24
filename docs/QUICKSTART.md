# Loyalty Playbook quickstart for marketers

## Try it without code or AI

A fictional café serves 1,000 eligible customers. Half buy each year and each active customer spends SGD 200. The café has a 30% gross margin and is considering 5% cashback on all purchases. Assume everyone redeems at face value, purchases stay the same, and there are no other new costs.

1. Open the [programme charter](../playbook/templates/programme-charter.md) and write down what the cashback should achieve. Use a private copy for any real work.
2. Follow the [commercial economics section](../playbook/LOYALTY-OPERATING-PLAYBOOK.md#4-commercial-economics). Annual sales are SGD 100,000. Compare SGD 30,000 of baseline contribution with SGD 25,000 after cashback costs.
3. Make the call, then write down what would change it. Work through the [café cashback example](examples/cafe-cashback.md) to see the break-even threshold and why higher sales can still lose contribution. Use the [decision log](../playbook/templates/decision-log.md) to record what you would need to learn before committing. Compare cashback with leaving the programme unchanged.
4. Note what helped or was unclear in the [feedback worksheet](PILOT-FEEDBACK.md). Use fictional or rights-cleared, anonymised material if you later share feedback.

## Optional AI assistance

1. Check the [host evidence](EVALUATION.md#historical-host-checks). Extract to a dedicated local folder and open it in an already installed host. Keep your global skills and existing workspaces separate.
2. Ask a fictional question in your own words. The [smoke tasks](SMOKE-TASKS.md) contain three complete examples.
3. If the host cannot find a native skill, ask it to read the relevant `skills/<name>/SKILL.md` and linked references. For lifecycle questions, use the [advisory instructions](../loyaltyos/AGENT.md) and playbook. You can also provide those materials manually in a normal AI chat.
4. Review the answer and check its assumptions and calculations. Use the [business worksheet](../loyaltyos/business-context.md) with fictional inputs or in a private, authorised copy.

Claude Code uses `.claude/skills/` and `CLAUDE.md`. Codex and Antigravity use `.agents/skills/` and `AGENTS.md`. These files are project-local guidance. Host settings determine actual permissions. Manual reading does not establish native invocation.

Host documentation for follow-up: [Claude Code skills](https://code.claude.com/docs/en/skills), [Codex skills](https://developers.openai.com/plugins/concepts/skills), [Antigravity skills](https://antigravity.google/docs/skills/) and [Antigravity plans](https://antigravity.google/pricing).

## Optional calculators

Only run these commands if you authorise local execution. Use Python 3.9+; no packages or API keys needed.

```sh
python3 -I -B skills/loyalty-programme-design/scripts/economics.py skills/loyalty-programme-design/assets/example.json
python3 -I -B loyaltyos/scripts/weekly_metrics.py loyaltyos/examples/renewal.json
python3 -I -B skills/loyalty-market-intelligence/scripts/compare_observations.py skills/loyalty-market-intelligence/assets/example.json
```

The fictional example outputs are −10,000 scenario difference, −10 percentage points renewal change, and −15 observed market difference. The market fixture's prefilled digests are examples only, not real human attestations.
