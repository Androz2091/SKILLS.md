# Agent skills

Reusable agent skills for practical workflows.

| Skill | Purpose |
|---|---|
| [Finance Manager](skills/finance-manager/README.md) | Categorize Lunch Money transactions, reconcile shared expenses and reimbursements, verify source records, and manage spending budgets. |
| [Monica Recap](skills/monica-recap/README.md) | Record the end of a day or a trip in a self-hosted Monica: one life event with participants and photos from WhatsApp and Immich, new contacts, questions about them, and follow-up reminders. |
| [Story Song](skills/story-song/README.md) | Choose a song for an Instagram story from what the photo makes you feel and your stats.fm listening history. |
| [Bump K8s Image](skills/bump-k8s-image/README.md) | Open the pull request that deploys the latest successful Docker build of a repository to the Kubernetes cluster. |
| [Sync Skills](skills/sync-skills/README.md) | Keep these skills the same on GitHub and on a claude.ai account: edit here, check, merge, and compare both sides. |

## Using a skill

**All of them, on claude.ai and in the phone app:** on [claude.ai/customize/plugins](https://claude.ai/customize/plugins), choose **Add > Add marketplace**, enter `Androz2091/SKILLS.md`, then add the `androz2091` plugin. In **Add > Manage marketplaces**, open its **…** menu and turn on **Sync automatically**. Every merge on `main` then reaches the account by itself.

**All of them, in Claude Code only:** `/plugin install androz2091 --marketplace Androz2091/SKILLS.md`.

**One skill, in any agent:** copy the desired directory from `skills/` into your agent's skill directory. For Codex, Finance Manager belongs at `~/.codex/skills/finance-manager`. Start a new session if discovery needs to refresh, then invoke `$finance-manager`.

Other agents can read the skill's `SKILL.md` entry point and its linked references. Skills provide instructions; account access and compatible tools must be supplied separately.

## Privacy

This repository contains reusable rules and symbolic examples. Do not contribute real financial records, identities, account details, credentials, screenshots, or private handoffs. See the [privacy and sharing guide](skills/finance-manager/references/privacy-and-sharing.md) for the release checklist.

## License

[MIT](LICENSE).
