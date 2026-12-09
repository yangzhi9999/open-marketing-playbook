# Evaluation and limitations (draft public summary)

This summary retains the reconciled MAP-11 and MAP-13 benchmark results and describes the earlier MAP-14A and MAP-14B host checks.

The labels in the historical benchmark are mapped here to Loyalty Playbook workflows (lifecycle advisory and market intelligence); the results are unchanged. RC3 retains 89 deterministic regression tests (including original calculation and guidance checks). These tests do not prove general marketing effectiveness.

| RC2.1 comparative benchmark (32 responses, four distinct cases) | Baseline | Enhanced | Strict verdict |
|---|---:|---:|---|
| GPT, programme design | 33/52 | 46/52 | Fail |
| Claude, programme design | 41/52 | 51/52 | Pass |
| GPT, lifecycle advisory | 20/26 | 24/26 | Fail (hard failures) |
| Claude, lifecycle advisory | 18/26 | 24/26 | Pass |
| GPT, market intelligence | 22/26 | 22/26 | Fail |
| Claude, market intelligence | 15/26 | 26/26 | Pass |

Conservative reconciled scoring: at least 90% enhanced quality, +10 percentage points, zero enhanced hard failures. Both initial scorers and adjudicated alternatives were retained; pass counts ranged from 3/6 to 5/6. The earlier reconciliation was imperfectly blinded and its disputed decisions were not separately explicitly accepted before aggregation. Treat this comparison as exploratory, not a certification.

| RC3 targeted enhanced-only validation (8 responses, four new cases) | Score | Verdict |
|---|---:|---|
| GPT, lifecycle advisory | 24/24 | Pass |
| Claude, lifecycle advisory | 23/24 | Pass |
| GPT, market intelligence | 22/24 | Pass |
| Claude, market intelligence | 21/24 | Below threshold |

Reconciled RC3 scores: 90/96, zero hard failures; the owner approved the recommended reconciliation. Two unsupported assumptions were scored as ordinary deductions after independent review, not ignored. Strict threshold was 22/24 plus zero hard failures per capability/model. Initial scorers' outcomes ranged from 2/4 to 4/4 passes. Assignments were opened before explicit human confirmation; recommendations had already been frozen. This is enhanced-only validation, not a new A/B comparison; results are not directly comparable with RC2.1.

Both evaluations used CLI hosts, not consumer chat. Claude reported Opus 5.5; Codex requested GPT-6.2-sol at medium effort but did not expose the serving model. Different host instructions, small samples, imperfect blinding, reviewer judgement, execution-date leakage and closely targeted cases limit generalisation. The four cases in each experiment are spent as holdouts. The [original visible development protocol](../evaluations/agent-evaluation.md) and [participant prompts](../evaluations/participant-prompts.json) preserve historical names and case IDs. Its NOT RUN label applies to that historical snapshot. The two reported experiments were separate. Visible development cases and their worked checks are ineligible as holdouts. No statistical superiority or production effectiveness claim is made.

## Historical host checks

**Claude Code, MAP-14A.** The owner accepted six checks on 9 December 2026 for the earlier project-scoped pilot layout only. The operator tested on 8 December with Claude Code CLI 2.1.325 and Opus 5.5.

1. Native discovery of both project skills in the host inventory.
2. Explicit invocation of both skills in the same operator session, which had already seen the expected checks.
3. One fresh CLI programme design task with native automatic skill selection.
4. One fresh CLI lifecycle task using the adapter and weekly review template, with no native skill invocation.
5. One fresh CLI market intelligence task with native automatic skill selection.
6. Three offline calculator examples matching the RC3 expectations, with outputs initially recorded by transcription.

The fresh tasks used the first completed attempt. Global instructions and built-in plugins still loaded. The lifecycle session searched the playbook, and the market session did not open the methodology reference. Desktop automatic selection and candidate runtime remain unverified.

**Codex, MAP-14B.** On the earlier staging archive, deterministic offline checks passed. Codex CLI 0.167.0 returned both enabled project skills from `.agents/skills/` through an isolated native inventory with an empty task-local configuration. No model was called. Codex is experimental. Authenticated live invocation and automatic selection remain unverified.

**Other hosts.** Antigravity, persistent hosts and real practitioner adoption remain unverified.
