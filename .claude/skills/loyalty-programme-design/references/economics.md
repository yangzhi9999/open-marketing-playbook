# Commercial model (single-horizon planning approximation)

Use one currency, one time horizon and the same eligible cohort for both cases. Inputs are decimal fractions, so 0.05 means 5%. All inputs are assumptions or measured values, not fitted predictions.

- Sales = eligible customers × active share × spend per active customer (before programme rewards, net of ordinary returns).
- Pre-reward gross contribution = sales × gross margin rate (before incremental programme expenses).
- Reward cost = sales × reward-eligible sales share × face-value earn rate × expected ultimate redemption share × economic cost per face-value unit. This includes projected future redemption cost for rewards earned within the horizon; it is not an accounting liability calculation. Use 1 for economic cost per face-value unit if cash-equivalent and fully funded; use an evidenced value for other benefits.
- Fee contribution = fee payers × net membership fee per payer in the horizon (net of refunds, taxes and fee collection costs).
- Programme contribution = pre-reward gross contribution + fee contribution − reward cost − other programme costs.
- Scenario difference = proposed programme contribution − baseline programme contribution, calculated from the stated assumptions. A causal incremental contribution claim requires an appropriate comparison design and outcome evidence.

Use `other_costs` for all paid-membership benefit fulfilment. Keep this expense out of the net fee and sales-linked reward cost. Allocate any overlapping expense once. Other programme costs can also include campaign, fixed technology, migration and entitlement costs attributable to the horizon. Put common entitlement costs on both sides. Count only costs that differ when explaining the scenario difference. No discount stacking, cohort transitions, liability roll-forward, attribution or tax accounting is simulated. If differences in timing, cannibalisation, tier transitions or unobserved costs are material, report limitations and model separately before approval. A zero or positive estimate alone does not establish viability.

Fee payers and purchasing-active customers are separate counts within the same eligible cohort. The helper warns when fee payers exceed modelled active customers in either scenario. Check definitions and timing before interpreting the warning. People who choose to pay can already differ in spending and loyalty. Higher member spend alone cannot establish a purchase effect.

## Break-even on proposed active share

Compare proposed net contribution with baseline net contribution. Hold both scenarios' supplied values fixed except for proposed active share, including fee payer count, spend per active customer and costs. Write proposed net as `intercept + slope × active share`. The intercept is net fees less other costs. The slope is eligible customers times spend per active customer, multiplied by gross margin rate less sales-linked rewards per unit of sales.

For a nonzero slope, solve `(baseline net − intercept) / slope`. If the threshold is in the closed interval [0, 1], shares at or above it qualify for a positive slope. Shares at or below it qualify for a negative slope. For a threshold outside the interval, either all shares exceed baseline or the target is unattainable. With zero slope, all shares give the same result. The helper reports whether that result equals, exceeds or falls below baseline. It returns an exact fraction where a threshold exists. The model treats active share as continuous and does not forecast a feasible change in customer behaviour.

## Usage

From the skill root, if authorised: `python3 scripts/economics.py assets/example.json`. Standard library only. The tool reads a supplied JSON file and writes a JSON result to stdout. It does not call external services. Amounts and rates may use JSON numbers (including JSON exponent notation) or plain decimal strings with ASCII digits and an optional fractional part. Strings reject signs, redundant leading zeros, whitespace, underscores and exponent notation. Rates must be between zero and one; economic cost per face unit can exceed one. Negative inputs are rejected; use a separate explicit adjustment model if necessary. Fee payers must be whole customers no greater than the cohort. Inputs are bounded to 1e15 and at most eight meaningful fractional digits; round or re-express more precise inputs explicitly and record the assumption. Monetary amounts are rounded independently to two decimals using round-half-even. Displayed components may not add up to the displayed net. Net and scenario difference use unrounded amounts. RC2 replaces the pre-release JSON key `incremental_contribution` with `scenario_difference`. No currency-specific rounding rules are implemented.

## Worked example (fictional)

10,000 eligible customers, 50% active, spend S$100 per active customer, gross margin 30%. Baseline rewards cost 0; other costs S$2,000. Baseline contribution S$148,000.

Proposed active share 55%, same spend and margin, all sales eligible, face earn rate 5%, expected redemption 80%, cost per face unit 1, other costs S$5,000. Sales S$550,000; gross contribution S$165,000; rewards S$22,000; net S$138,000. Scenario difference −S$10,000. Break-even is 153,000 / 260,000 = 153/260, or approximately 58.85% active. This is about 8.85 percentage points above the 50% baseline. Increased engagement does not necessarily pay for rewards. The uplift is assumed, not observed.
