# Loyalty Playbook example: did fewer contracts renew?

A fictional, no-code worked example. You need only this page and a calculator or pencil and paper. Return to the [quickstart](../QUICKSTART.md) when you finish.

## Check that both groups had time to renew

A subscription team is reviewing contracts as of **7 December 2026**. Count each eligible contract due in the period once. A renewal counts if it happens within the seven-day grace period in this example. The [fictional renewal records](../../loyaltyos/examples/renewal.json) use the same rule for both groups.

| Contracts due | Dates (2026) | Renewed / eligible | Renewal rate |
|---|---|---:|---:|
| Prior 28-day group | 1–28 October | 120 / 200 | **60%** |
| Current 28-day group | 29 October–25 November | 100 / 200 | **50%** |

The records say both groups had their full follow-up. Data are complete through 7 December, at least seven days after even the last due date in each group. The groups do not overlap and use the same definition, `renewal-v1`.

Divide renewals by eligible contracts for each group. Then subtract the rates: **50% − 60% = −10 percentage points**. This describes what happened in the two groups. It does not tell you why or show that an offer would help.

## Fill in the weekly review

Use the [weekly review template](../../playbook/templates/weekly-review.md). Here is one way to record the decision:

- **Reporting period and source:** Review as of 7 December 2026. Use only the complete-through date and aggregate counts in the fictional records above. The meeting is weekly; the two measurement windows are 28 days each.
- **Finding:** 120/200 versus 100/200 under the same rule and seven-day follow-up. Renewal was down 10 percentage points. Two groups alone do not show whether this is a lasting pattern or a seasonal difference.
- **Decision and alternative:** Keep the current offer. Ask the lifecycle lead to check whether due dates and renewals were captured consistently before proposing an intervention. A blanket discount is an alternative, but its cost and effect are unknown.
- **Owner, measure and guardrail:** Lifecycle lead. At the next review, compare the same count and rate once there is another group with full follow-up. Do not spend or contact customers for this check.
- **Missing information and approval:** We do not know the cause, the effect of an offer, or whether there was a material shift in who was due to renew. Pause the numeric comparison if definitions or follow-up cannot be reconciled. Get approval before testing a change. No competitor finding is needed here. **Draft only; no action taken.**

## What to do when a number is missing

The separate [renewal smoke task](../SMOKE-TASKS.md#lifecycle-review) gives counts but omits the required follow-up window and the date through which data are complete for each group. State the supplied counts, ask for those two inputs, and **withhold the numeric rate comparison**. Do not borrow the seven-day grace period from this page.
