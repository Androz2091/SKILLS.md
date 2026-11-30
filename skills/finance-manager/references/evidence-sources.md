# Evidence sources

## Lunch Money and bank records

Start with the posted transaction's full original descriptor and native currency. Simplified payees may lose the distinction between a ride, an aggregated bill, and a subscription. Inspect existing splits, tags, notes, and account provenance before changing anything.

Browser UI structure can change. Inspect current controls rather than reusing row positions, generated IDs, or a previously focused input. A date or amount cell may enter inline edit mode when clicked; use the actual detail control. Close untouched editors without typing. If editing, verify the exact row before saving.

Saves in a detail panel can take a moment. Wait for the save to finish, and confirm the list shows the new value, before opening another row: a panel opened too early can carry the previous row's unsaved edits (payee, notes) into the new one. If the panel shows another row's values, cancel rather than save. When several fields (category, notes, tags) are set in one save, check each one afterwards; a tag in particular can be dropped silently, so re-open the row and add it alone. Avoid hard page reloads: they can end the session, and only the user may sign in again.

For many rows that share a category, the ledger's native bulk edit is faster and less error-prone than row-by-row edits. Pending rows may not be selectable in bulk, and selecting a single row may open the detail panel instead.

Re-locate a row immediately before every inline edit and confirm that the focused editor belongs to the expected row (date and amount) before typing. Layouts shift after saves, sorting, and pagination, so coordinates from a previous step can land on a neighbouring transaction. If a wrong row was edited, revert it first and check whether the mistake created a payee rule.

Read pending status explicitly. A “hide pending” divider can follow the pending group rather than precede it. “Unreviewed” and “uncleared” do not necessarily mean pending.

When recent purchases are missing, compare the account's last-sync time with the institution's own last-update time. A manual refresh cannot retrieve data the institution has not published yet; report the delay and resume later instead of refreshing repeatedly.

Connected account sync may be incomplete. Distinguish absence of a repayment from proof it was never received. When new accounts are added, reconcile transfer pairs and potential duplicates before treating credits as new income. Do not delete suspected duplicates without comparing origin and identifiers.

For current product documentation or merchant identification, use official sources where possible. Search generic merchant names only; do not send bank memos, people, actual amounts, order identifiers, or screenshots to public search. A search result identifies a possible merchant, not the purpose of the user's payment.

## Peer-to-peer payment memos

Peer-to-peer transfers (for example Zelle or Venmo) often appear in the ledger with only a name and a reference number. Their memos explain the purpose:

- Incoming payments: payment-received notification emails usually include the amount, date, and memo.
- Outgoing payments: the sender's "sent" history in the banking app shows the memo; ask the user for a screenshot when it is not otherwise available.

Check the direction (sent or received) before explaining a transfer. Use the memo to match the payment to an event, and quote it in the transaction note. Order-confirmation emails from delivery apps identify the restaurant behind a delivery charge.

## Amazon orders

Use the authorized signed-in account. Ask the user to complete login/MFA when needed; never request or store credentials.

Read the charge's original descriptor before searching orders: memberships (for example a Prime fee) and some other account charges appear neither in order history nor in digital orders.

Match a bank charge to order payment/transaction details rather than only the order headline total. Check split shipments, several charges per order, delayed posting, tax, discounts, protection plans, later adjustments, and refunds. Verify the payment instrument privately when several cards are used.

Classify by actual items. A marketplace purchase can contain Home, Groceries, Health, Electronics, Sports & Fitness, or other categories. Ask whether ambiguous items were personal, shared, company reimbursable, or returned. A receipt identifies what was purchased, not who ultimately pays.

Prefer invoice line totals including tax. When a charge combines categories and tax is not itemized, allocate tax/discounts proportionally to eligible items, round in native currency, and assign the remainder so the split exactly equals the bank charge. Record the estimation privately.

For partial returns, exclude only the returned portion and corresponding refund. A repeated small credit is not automatically a duplicate; compare source refund events and original payment adjustments. Do not submit a return or refund request as part of categorization unless explicitly authorized.

A refund can be issued to the account's gift-card balance instead of the card. The bank then never shows a credit; the balance pays part of a later order, whose bank charge is lower than its order total. Follow the order's payment breakdown (gift card versus card), classify the original charge by its item as if kept, and classify only the card-paid part of the later order. Note the link on both rows.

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

## Ticket purchases and the calendar

When the user asks for it, cross-check identified ticket purchases with their calendar: one event per show, with the number of seats bought and the order reference in the description. Calendar entries generated automatically from emails may be read-only; add a note to them instead of creating duplicates. Flag schedule conflicts rather than resolving them.

## Ride counting and charge reconciliation

Generic Lyft bank charges can represent car rides, bike rides, multiple rides billed together, a membership, reservation fees, or authorizations. Amount alone cannot reliably distinguish them.

- Use main Lyft ride history for car trips and the bike app for individual bike trips. Receipt emails are a lighter alternative: subject lines usually distinguish single bike-ride receipts, aggregated weekly bike bills, cancelled-reservation fees, and car-ride receipts.
- The billing pattern can change (for example, from a weekly aggregated bill to per-ride charges). Re-check receipts instead of assuming the previous cadence.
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
