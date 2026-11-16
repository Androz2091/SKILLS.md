# Finance Manager

An agent skill for personal bookkeeping in Lunch Money: shared expenses, repayments, merchant returns, payroll reimbursements, card rewards, transfers, and practical spending budgets.

The method keeps the user's share of a purchase in its expense category and tracks the rest in excluded receivable categories. It also distinguishes bike rides from bank billing events and checks source records when a payee name is not enough.

The repository contains reusable rules, not a personal financial dataset. All money examples are symbolic; there are no real transaction histories or person-to-account mappings. Read the [privacy guide](references/privacy-and-sharing.md) before contributing examples or publishing a fork.

## Install and use

Copy this directory into your agent's skill directory under the name `finance-manager`. For Codex, the usual destination is `~/.codex/skills/finance-manager`. Start a new session if needed for discovery. Other agents can read [SKILL.md](SKILL.md) directly and follow its reference links.

Example requests:

- “Use $finance-manager to suggest categories for recent posted transactions.”
- “Apply the categories and restaurant split we confirmed.”
- “Check Amazon orders to identify these purchases.”
- “Reconcile payroll reimbursements against company advances.”
- “Check Lyft and bike history on my Android phone before calculating cost per ride.”
- “Show how much remains in my food budget this month.”
- “How much did I spend on each friend this month?”

Provide access through an authorized connector, browser, or phone session. The skill does not bundle integrations, credentials, or network services. Android/ADB access is optional; unavailable source evidence should be reported rather than invented. The Pixel 9 Pro XL is one supported workflow example, not a hardware requirement.

A new agent can learn the accounting method from these files. It still needs the live ledger or a privately supplied handoff to identify particular people, match real repayments, and know which work is already complete. Keep such a handoff outside this directory.

## Contents

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Entry point, scope, authorization, and review workflow |
| [Accounting rules](references/accounting.md) | Category behavior, splits, reimbursements, gift policy, per-person tags, and settlement edge cases |
| [Evidence sources](references/evidence-sources.md) | Amazon, Central, banking, payment memos, Lyft, tickets, and Android investigations |
| [Budget review](references/budget-review.md) | Meaningful limits, spending analysis, and recurring review |
| [Privacy and sharing](references/privacy-and-sharing.md) | Public/private boundary and release review |
| [Agent metadata](agents/openai.yaml) | Codex discovery metadata |

The instructions describe a personal-budgeting convention, not tax reporting. Inspect current product behavior before relying on reports or platform-specific features. Ordinary categorization does not authorize payments, trades, claims, or messages to third parties.

## Contributing and license

Contributions should improve the method using anonymous roles and symbolic amounts. Include no real financial exports, screenshots, credentials, names, or transaction identifiers. Confirm that a new rule preserves existing user intent and that shared examples contain no private history.

Available under the [MIT License](LICENSE). The skill is independent of the products mentioned here.
