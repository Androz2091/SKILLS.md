# Agent skills

Reusable agent skills for practical workflows.

| Skill | Purpose |
|---|---|
| [Finance Manager](skills/finance-manager/README.md) | Categorize Lunch Money transactions, reconcile shared expenses and reimbursements, verify source records, and manage spending budgets. |
| [Monica Recap](skills/monica-recap/README.md) | Record the end of a day or a trip in a self-hosted Monica: one life event with participants and photos from WhatsApp and Immich, new contacts, questions about them, and follow-up reminders. |
| [Story Song](skills/story-song/README.md) | Choose a song for an Instagram story from what the photo makes you feel and your stats.fm listening history. |

## Using a skill

Copy the desired directory from `skills/` into your agent's skill directory. For Codex, Finance Manager belongs at `~/.codex/skills/finance-manager`. Start a new session if discovery needs to refresh, then invoke `$finance-manager`.

Other agents can read the skill's `SKILL.md` entry point and its linked references. Skills provide instructions; account access and compatible tools must be supplied separately.

## Privacy

This repository contains reusable rules and symbolic examples. Do not contribute real financial records, identities, account details, credentials, screenshots, or private handoffs. See the [privacy and sharing guide](skills/finance-manager/references/privacy-and-sharing.md) for the release checklist.

## License

[MIT](LICENSE).
