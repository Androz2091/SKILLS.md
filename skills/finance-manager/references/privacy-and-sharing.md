# Privacy and sharing

The budgeting rules may be public. The real-life data used to develop or apply them must not be published. The permission to share a device model does not extend to its serial, network address, contents, or usage history.

## Public content

- Anonymous accounting choices, decision trees, reconciliation procedures, and product workflow lessons.
- Generic tool/product names needed for the method, such as Lunch Money, Amazon, Central, Lyft, and Android.
- Pixel 9 Pro XL as an explicitly permitted example device model.
- Symbolic examples using variables for all money values and role descriptions for all people.

## Keep out of the repository and public output

- Real names, handles, email addresses, employer/client identities, and person-specific category names.
- Actual charges, salaries, balances, budgets, exchange rates tied to events, refund amounts, and real transaction dates.
- Account/card/IBAN details, account suffixes, organization slugs, transaction IDs, order IDs, device identifiers, private URLs, and local paths containing usernames.
- Bank exports, invoices, order histories, payroll documents, Android dumps, screenshots, browser storage, cookies, tokens, and API credentials.
- Merchant itineraries, routes, home/work locations, school applications, distinctive purchase combinations, or historical totals that can identify someone indirectly.
- Private handoffs, transcripts, copied tool logs, and validation output containing user-specific patterns.

Product names used as generic evidence sources do not establish that every user has accounts with those services. Avoid publishing a distinctive list of someone's banks or local merchants even if each business name is public.

## Preparing a release

Write public instructions from the abstract rules. Do not copy a private runbook into the repository and redact it afterward: old commits, backups, or editor files can preserve the original.

Before publishing, inspect the exact file list and contents, including hidden files, symlinks, generated metadata, archives, filenames, and any existing Git history. Check for personal names and variants, real money/date patterns, email/credential patterns, identifying paths, and private account/order URLs. A clean text scan is useful evidence, not a guarantee; also read examples for indirect identification.

Prefer a fresh, minimal public directory and an explicit allowlist of release files. Keep source ledgers and private handoffs outside that directory. `.gitignore` is a backstop and does not protect data already tracked or committed. Do not publish symlink targets implicitly.

Use neutral project attribution in the license if publishing a personal name is not desired. Check author/committer metadata before creating a public commit; use an approved public identity or a provider's privacy-preserving identity. Never change global Git identity just to package this skill. Publishing under an account can itself link the project to that account, even if the files are anonymous.

Publish only the approved public package to the intended destination when publication is authorized. Do not upload private sources for a third party to “anonymize.” If sensitive data was previously committed, stop publication and remove it from the release history, not only the latest file; rotate exposed credentials where applicable.

For future improvements, submit synthetic or symbolic reproductions. A real session's factual details belong only in the user's private environment.
