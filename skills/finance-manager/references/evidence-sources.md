# Evidence sources

## Lunch Money and bank records

Start with the posted transaction's full original descriptor and native currency. Simplified payees may lose the distinction between a ride, an aggregated bill, and a subscription. Inspect existing splits, tags, notes, and account provenance before changing anything.

Browser UI structure can change. Inspect current controls rather than reusing row positions, generated IDs, or a previously focused input. A date or amount cell may enter inline edit mode when clicked; use the actual detail control. Close untouched editors without typing. If editing, verify the exact row before saving.

Read pending status explicitly. A “hide pending” divider can follow the pending group rather than precede it. “Unreviewed” and “uncleared” do not necessarily mean pending.

Connected account sync may be incomplete. Distinguish absence of a repayment from proof it was never received. When new accounts are added, reconcile transfer pairs and potential duplicates before treating credits as new income. Do not delete suspected duplicates without comparing origin and identifiers.

For current product documentation or merchant identification, use official sources where possible. Search generic merchant names only; do not send bank memos, people, actual amounts, order identifiers, or screenshots to public search. A search result identifies a possible merchant, not the purpose of the user's payment.

## Amazon orders

Use the authorized signed-in account. Ask the user to complete login/MFA when needed; never request or store credentials.

Match a bank charge to order payment/transaction details rather than only the order headline total. Check split shipments, several charges per order, delayed posting, tax, discounts, protection plans, later adjustments, and refunds. Verify the payment instrument privately when several cards are used.

Classify by actual items. A marketplace purchase can contain Home, Groceries, Health, Electronics, Sports & Fitness, or other categories. Ask whether ambiguous items were personal, shared, company reimbursable, or returned. A receipt identifies what was purchased, not who ultimately pays.

Prefer invoice line totals including tax. When a charge combines categories and tax is not itemized, allocate tax/discounts proportionally to eligible items, round in native currency, and assign the remainder so the split exactly equals the bank charge. Record the estimation privately.

For partial returns, exclude only the returned portion and corresponding refund. A repeated small credit is not automatically a duplicate; compare source refund events and original payment adjustments. Do not submit a return or refund request as part of categorization unless explicitly authorized.

## Central or another payroll portal

Open the authorized payroll/paystubs view and inspect the relevant deposit's pay period, payment date, net pay, and reimbursement lines. Avoid unrelated employee, tax, or HR documents.

Reconcile the actual bank deposit to net pay plus reimbursement/other components. Inspect reimbursement detail or expense records where available. Match each reimbursed item to the outlay rather than assuming all business charges are covered by the nearest paycheck.

A reimbursement claim, an approved claim, a paystub entry, and a deposited repayment are distinct stages. Notes should state which evidence was observed. Categorization does not authorize submitting claims or changing payroll settings.

## Android via authorized UI access or ADB

A Pixel 9 Pro XL is a compatible example device for this workflow; the method is not specific to that model. Availability, authorization, lock state, and installed apps must be checked each session. Prefer a supported UI tool; use ADB when it is available and authorized.

For ADB, start with `adb devices -l`. If more than one device is connected, select the intended device explicitly. Keep serials and network endpoints in private runtime state. If the phone is unauthorized or locked, let the user unlock/authorize it. Do not change security settings, root the device, or pair with an arbitrary endpoint.

Discover or verify installed packages before opening them. Useful package names to verify are:

- Lyft: `me.lyft.android`
- Lyft/Bay Wheels bike app: `com.motivateco.gobike`

Inspect the foreground UI, use accessibility/UI hierarchy or a screenshot, and navigate to ride history and billing/subscription receipts. Reinspect after navigation; do not reuse blind screen coordinates across layouts. Avoid taps that book rides, rent a bike, subscribe, or change payment settings.

Screenshots and UI dumps can expose identities, balances, locations, and routes. If artifacts are needed, store them in a private temporary directory outside the skill/repository, minimize their scope, and remove only task-created temporary files after use. Do not include device dumps or real screenshots in issues or commits.

## Ride counting and charge reconciliation

Generic Lyft bank charges can represent car rides, bike rides, multiple rides billed together, a membership, reservation fees, or authorizations. Amount alone cannot reliably distinguish them.

- Use main Lyft ride history for car trips and the bike app for individual bike trips.
- Match receipts/charge groups to native card totals. Allow for tips, fees, refunds, and posting delays.
- Check membership/billing details for an apparent subscription; a missing ride match is not proof of membership.
- Count actual completed rides by service date. A bank debit is a billing event, not a ride.
- Separate paid e-bike rides, free/included classic-bike rides, cancellations, reservations, and membership fees. Do not silently discard free rides when describing total usage.
- Report bank spending by posting date separately from consumption by ride date, especially across month boundaries.

Useful metrics:

`paid e-bike average = ride-specific e-bike charges / completed paid e-bike rides`

`all-in bike cost per ride = (ride charges + allocated membership + relevant fees) / included completed bike rides`

State the denominator and treatment of membership/free rides. Keep taxi averages separate, and avoid declaring one mode cheaper for equivalent travel without comparable trip information. Incomplete ride history supports an estimate, not an exact count.

For a time-limited card benefit, verify remaining entitlement before assuming next month's transport will be subsidized. Benefits remain Income – Card Rewards under this workflow.
