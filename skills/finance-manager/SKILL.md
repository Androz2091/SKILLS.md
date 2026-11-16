---
name: finance-manager
description: Categorize and reconcile personal transactions in Lunch Money, handle shared expenses and reimbursements, investigate purchases and ride history, and build spending budgets from verified records.
---

# Finance manager

Maintain a budget that answers “What did I actually spend, what is still owed to me, and how much room is left this month?” Use Lunch Money as the working ledger when available. This skill covers bookkeeping and budgeting; it does not authorize moving money, trading, submitting expense claims, or contacting other people.

## Start from the current state

- Read the user's current request, confirmed decisions, and any explicitly supplied private handoff. Existing authorization persists: apply already confirmed changes when asked, without asking again for each row. A suggestions-only request remains read-only until the user authorizes application.
- Inspect the actual ledger, reporting currency, selected accounts, date range, category settings, and current transaction status. These instructions are a reusable method, not evidence that a particular transaction exists or has been changed.
- Start with the user's requested period, or recent posted transactions when the request is simply to resume categorization. Re-read already split transactions before editing to avoid duplicates.
- Prefer an available, authorized finance connector for structured operations; otherwise use the browser UI. Follow the actual tool documentation. Use source accounts and the phone only as needed to resolve the transactions in scope.
- Read [Accounting rules](references/accounting.md) before categorization, splitting, matching, or changing category behavior. Read [Evidence sources](references/evidence-sources.md) for Amazon, Central, banking, or Android investigations. Read [Budget review](references/budget-review.md) when analyzing spending or setting budgets.

## Working preferences

The defaults below are intentional budgeting choices, not tax-accounting rules. Honor the user's current overrides.

- Measure personal consumption without friend/company advances, their repayments, or internal transfers inflating spending and income.
- Keep real business operating expenses and business revenue visible in the overall view; distinguish them when explaining personal lifestyle costs.
- Show card-benefit credits as income while retaining the underlying gross expense.
- Keep cafes, restaurants, groceries, taxi rides, bike share, and public transit distinguishable.
- Ask concise questions when economic meaning is unknown. A merchant guess or an equal-looking amount is insufficient to finalize a split or repayment match.
- When the user treats someone and has chosen a gift policy, keep the user's own share in its expense category and give each treated person's share its own Gift split row. Without that policy, follow the default in [Accounting rules](references/accounting.md#forgiving-or-offsetting-a-share).
- When the user wants to know how much they spent on or advanced to each person, use one tag per person on per-person split rows (see [Per-person totals](references/accounting.md#per-person-totals-with-tags)).
- Preserve native currencies for reconciliation. Use the ledger's configured base currency for consolidated budgets; never silently change it.

## Review and apply

1. Inspect posted, unreviewed, or uncategorized transactions. Verify pending status from the transaction itself: a collapsed section or its position around a “hide pending” control can be misleading. Pending is different from unreviewed/uncleared.
2. Collect date, signed native amount, currency, account, full original descriptor, existing category, notes, and split status. Keep identifiers in the private working context only.
3. Apply existing confirmed rules only within their known scope. Distinguish rules for a particular purchase from rules that apply to every future payment. Investigate uncertain items through source records, then ask only for missing context.
4. Make proposed changes concrete: original amount, new categories and shares, repayment evidence, and unresolved balances. When the user authorizes confirmed items, apply those items without extending guesses to similar transactions.
5. Use native split functionality, retaining the imported transaction's provenance. Preserve date, currency, account, and total. Handle calculations in minor currency units or exact decimal arithmetic.
6. Add concise explanatory notes for debt offsets, forgiven shares, reimbursement matches, and unresolved advances. Do not mark an advance repaid until evidence supports settlement. “Reviewed” may mean the classification is complete while repayment is still outstanding; do not conflate those states.
7. Verify saved rows and the relevant report. An optimistic UI update alone is not enough: read again after completion, or reload if persistence is uncertain. If a save times out, inspect the current record before retrying.
8. Report completed changes, the effect on personal totals, and specific open questions. Keep counts of original records distinct from the number of resulting split rows.
9. Before closing the review, inspect payee rules the ledger created on its own during the session (some apps create one whenever a payee is categorized inline). Propose deleting or narrowing any rule that is too generic for its payee; delete only with the user's approval.

If an approved split cannot be applied yet (for example, the transaction is still pending), record the approved allocation in the private handoff and apply it once the transaction posts, without asking again.

Do not accept prompts to apply a change to all similar transactions or create a recurring rule unless that scope is authorized and supported. For authorized recurring rules, constrain the payee, account, direction, currency, and amount where needed, and preview matches before saving.

## Keep public instructions separate from live records

Read [Privacy and sharing](references/privacy-and-sharing.md) before adding examples, documenting a real session, exporting, or publishing. Durable anonymous rules belong in this skill. Real transactions, personal mappings, evidence, and outstanding balances belong in the user's private ledger or an explicitly designated private handoff outside this skill directory.

Never append a live session recap to this public skill. If no private handoff is supplied, recover identities from authorized source records or ask the user; anonymous rules cannot identify a particular friend or employer.
