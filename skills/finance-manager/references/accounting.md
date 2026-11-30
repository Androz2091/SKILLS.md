# Accounting rules

## Categories and reporting behavior

Use existing equivalents where possible. Inspect settings rather than assuming a category's name makes it excluded. Creating or changing a category can affect transactions outside the current review.

| Category role | Budget | Income/expense totals | Intended use |
|---|---|---|---|
| Receivable – Friends | Excluded | Excluded | Advances for friends/family and their repayments |
| Receivable – Company | Excluded | Excluded | Personal outlays owed back by the company and corresponding repayments |
| Receivable – Merchant | Excluded | Excluded | Confirmed canceled/returned purchase portions and their refunds |
| Transfers | Excluded | Excluded | Own-account transfers and credit-card principal payments |
| Income – Salary | Income | Income | Actual net salary component of payroll deposits |
| Income – Business | Income | Income | Client payments and other business revenue |
| Income – Card Rewards | Income | Income | Card benefits, travel credits, and rewards |
| Economic expense categories | Included | Expense | Costs the user ultimately bears |

Suggested expense vocabulary: Rent; Restaurants; Cafés; Groceries; Home; Health; Personal Care; Electronics; Education; Entertainment & Activities; Sports & Fitness; Taxi / Ride-hailing; Bike share; Transport; Travel; Subscriptions; Software & Hosting; Bank & Card Fees; Business Payroll; Clothing; Gift.

Use a neutral business-payroll name in shared instructions. If a live ledger has a person-specific category, map it privately rather than renaming it without request.

An excluded cash flow still affects the actual bank balance. Excluding it from a budget is not deleting it, canceling a bank transaction, or hiding the liability from reconciliation.

## Classification by economic meaning

| Evidence or situation | Treatment |
|---|---|
| Pending authorization | Do not count it as a separate settled purchase. Once the user confirms its meaning, category and notes can usually be set on the pending row already; native splits may be unavailable until it posts. Re-check the posted row: some ledgers replace the pending record and drop the edits |
| Movement between accounts owned by the user | Transfers on both recorded sides; identify fees separately |
| Person acts as a currency-transfer intermediary | Transfers if ownership is confirmed; the person's name does not make it income or a friend advance |
| Recurring deposit to the user's own savings/investment account | Transfers when ownership is confirmed; verify whether the product includes a genuine insurance premium or fee |
| Credit-card payment | Transfers on checking debit and card credit; fees/interest remain expenses |
| User pays another person's share | Receivable – Friends for that share only |
| User reimburses someone for the user's own meal/activity | Restaurants/Entertainment/etc.; it is the user's consumption, not an excluded advance |
| A participant repays more than their share and the user sends the excess back | Receivable – Friends for both the repayment and the return; note which event they settle |
| One participant's repayment covers another participant's share | Receivable – Friends; note whose shares it covers so the other participant is not chased for it |
| A repayment memo names a different event than the nearest bill (for example, a delivery order rather than a restaurant dinner) | Match it to the event its memo describes; proximity in time is not evidence |
| Company owes the user an identified outlay | Receivable – Company; use the same category for repayment |
| Client revenue funds payroll or other business costs | Visible Income – Business and visible economic business expense |
| Personal purchase accidentally paid with a company card, then paid back by user | Personal economic expense on the repayment, unless the original purchase is already recorded as that expense; avoid counting both |
| Confirmed return/cancellation | Move the returned portion and matching refund to Receivable – Merchant; retain kept items as expenses |
| User merely plans to request a return | Keep the expense until the return is initiated/confirmed; note the intention privately |
| Card reward/benefit | Income – Card Rewards; preserve gross usage in the expense category |
| Merchant price adjustment or partial ride reversal | Reduce the original economic expense category, unless it belongs to a return already tracked in Receivable – Merchant |
| One-time application purchase | Software & Hosting under this category vocabulary |
| Recurring personal membership/media subscription | Subscriptions, or the established activity category if the user budgets it there |
| Newly identified or accidental subscription | Subscriptions. Report the billing cadence, the next renewal date, and the monthly-equivalent cost (a weekly plan costs about 4.3× its price per month). Cancelling or requesting a refund is the user's action; categorize a later refund in the same category to offset the charge |
| Insurance premium with no Insurance category | The category of what it insures (for example renter's insurance in Home) rather than creating a category unasked |
| Luggage storage and other personal trip costs | Travel; shared/company portions still follow receivable rules |

Do not categorize every visit to a cafe as a company expense just because a previous work meeting was reimbursable. The event's purpose determines treatment. The same applies to shared delivery accounts, online marketplaces, and payments bearing an employer's name.

## Shared purchase and repayment

Use symbolic amounts in this public guide; they are not transaction data.

Let a posted restaurant bill be `T`, the user's portion `U`, and the two other participants' portions `A` and `B`:

`T = U + A + B`

- `U` stays in Restaurants.
- `A + B` goes to Receivable – Friends, with private notes identifying who owes each share. Separate receivable split rows can help when tracking people independently.
- Actual later credits for `A` and `B` go to Receivable – Friends as well. Both sides are excluded, so only `U` counts toward personal spending even when repayments arrive next month.
- If only `A` has arrived, `B` remains outstanding. Zero net category balance across unrelated people is not proof that every advance is settled.

One repayment can cover several purchases; one purchase can have several repayments. Match counterparty, purpose/memo, amount, currency, and timing together. Equal amounts or same-day posting are candidate evidence, not proof. Preserve the unused portion of a combined repayment for further reconciliation.

At a merchant the user visits routinely, their usual spend is a useful baseline: a bill well above it on the day of a repayment is a strong candidate for the bill that included the other person's share, and the excess should roughly equal the repayment. Confirm with the user before splitting; the baseline narrows candidates, it does not prove the match.

Track each match only once. Derive outstanding amounts from linked evidence per event/person/currency. For cross-currency settlements, document the agreed conversion, fees, and any accepted difference rather than forcing equality with the app's reporting exchange rate.

## Forgiving or offsetting a share

If the user decides to absorb `B`, the final split becomes:

`Restaurants = U + B`; `Receivable – Friends = A`

Record that the share was forgiven/covered. Do not create a fictional repayment. If previously classified as a receivable, reclassify just that forgiven share. Use a gifts category only if that is the user's chosen policy; the default here keeps an absorbed restaurant share in Restaurants.

Under a gift policy, with `n` participants where the user paid for everyone:

`Restaurants = T / n` (the user's share); `Gift = T / n` for each treated participant, one split row each

Assign rounding remainders so the rows sum exactly to `T`. If one participant still repays part of their share, put the repaid part in Receivable – Friends (matched by their payment) and only the rest of that participant's share in Gift. Ask for the participant count and names when unknown; do not infer them from later payments.

If the user already owed a participant `D` for an entertainment activity and pays that participant's meal share instead, allocate `D` to Entertainment & Activities. The remaining meal shares follow their own treatment. Record the offset without inventing income. Check that the entertainment expense was not already recorded elsewhere.

For reciprocal household purchases of equivalent value, the accepted practical convention is to count the user's full recorded household payment in Home and note “settled in kind.” This keeps no receivable outstanding and invents no cash refund. It is an approximation for spending attribution across timing/categories, not an item-by-item account of each person's consumption. Revisit if amounts differ materially or exact attribution matters. Do not also import the other person's full purchase as the user's expense.

## Per-person totals with tags

Categories answer "what kind of spending"; tags can answer "for whom". When the user wants per-person totals:

- Create one tag per person, after the user approves the list of names. Some ledgers only let you pick existing tags in split and inline editors, so create the tags in the tag settings first.
- Tag only rows that belong to that person: their Gift share, their Receivable – Friends advance, and their repayments. Do not tag the user's own share.
- Never put several person tags on one row: each tag total would count the whole row. Split by person first, then tag each row.
- A person's tag total then nets gifts plus outstanding advances minus repayments. Report gifts and receivables separately when the user asks what they *gave* rather than what is still *owed*.
- Check paginated or lazily loaded transaction lists: rows outside the current page are not tagged by a page-level pass.

## Payroll deposits containing reimbursements

For a net deposit `P`, verify its paystub and identified reimbursement component `R`:

`P = net salary component + R + any other identified components`

Split the salary component to Income – Salary and `R` to Receivable – Company. Match `R` to the actual outlays. Never classify the whole deposit as salary merely because it came from a payroll provider. A reimbursement can be partial or span several pay periods; a missing item on one paystub does not prove it will never be repaid.

## Report checks and migration lessons

This workflow was developed around reporting problems encountered in a Wallet/BudgetBakers setup. They are verification lessons, not a claim about all current product versions:

- Investments is not a semantic substitute for reimbursable advances.
- Hiding a category from a picker does not necessarily exclude its transactions from statistics.
- Tags can overlap; a label pie is not automatically a disjoint partition of spending. A “refunded” tag does not establish settlement.
- Netting repayments against expenses in one category can leave gross expense and income charts misleading. The desired pass-through behavior requires both sides to be excluded.
- Web, Android, calendar, category pie, budgets, and balance views may apply different filters or offer different features. Verify the actual target view rather than asserting feature parity or platform exclusivity from memory.
- If balances differ, compare accounts, date range, currencies, pending status, exclusions, and sync timestamps before changing the ledger.

After an authorized split, confirm the children sum to the original native amount, the imported parent is not double-counted, the user's portion is included, and the pass-through portion is excluded from both budget and income/expense totals. Verify the actual calendar/report the user cares about when available. Treat bank balance reconciliation as a separate check.
