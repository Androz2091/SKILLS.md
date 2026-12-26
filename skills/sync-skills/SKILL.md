---
name: sync-skills
description: Keep the user's own agent skills the same on GitHub and on their claude.ai account, with GitHub as the source. Use it whenever the user wants to create, edit, rename, remove, import, publish or sync one of their skills, asks whether GitHub and claude.ai are up to date, or says a skill is old or missing on the web or in the phone app. Use it too before editing a skill in ~/.claude/skills.
---

# Sync skills

There is one real copy of every skill: the `main` branch of the user's repository, `Androz2091/SKILLS.md` here. claude.ai follows that branch by itself, so a merge updates GitHub, the web and the phone app together. Nothing is uploaded by hand.

This works because the root of the repository is a plugin marketplace with a single plugin, `androz2091`, which holds every directory of `skills/`. A new skill needs no change in `.claude-plugin/`, and no extra click on claude.ai.

**Changes only travel from GitHub outwards.** An edit made on claude.ai or in `~/.claude` never comes back, and the next sync can overwrite it. So every change starts in the repository, even a one-line fix.

You need a shell with `git` and a signed-in `gh`. In a chat without them (claude.ai, the phone app), say so and write the change as text the user can give to a Claude Code session.

## Change a skill

1. **Start from a fresh clone** of the repository in a scratch directory, on a new branch.
2. **Edit `skills/<name>/`.** The directory and the `name` field are the same word. For a new skill, copy the layout of an existing one and add its row to the table in the main README. Renaming or removing a skill does the same on claude.ai, so tell the user.
3. **Read your whole diff.** The repository is public: no names, addresses, hostnames, account details or tokens. Private notes go in a file outside the skill, such as `~/.<skill-name>/local.md`, and the public `SKILL.md` says "if this file exists, read it first".
4. **Run `claude plugin validate .`** and fix every error. The `version` warning is expected: without a version every commit counts as a new one, so an update can't be missed.
5. **Open a pull request** and tell the user what changes in a few lines. They merge it, unless they told you to. claude.ai then picks it up.

To bring in a skill that exists only in `~/.claude/skills`, copy it into `skills/` with `cp -RL` and follow the same steps. It is often a link to another folder, and a link committed as is would be broken everywhere else.

## Check that both sides match

Claude Code downloads the account's plugins, so compare that copy with an up-to-date `main`:

```bash
claude plugin list --json          # find "androz2091@synced" and its installPath
diff -r skills INSTALL_PATH/skills
```

- **No difference:** GitHub and claude.ai match.
- **No `androz2091@synced`:** the plugin is not on the account yet, or Claude Code has not started in a terminal since it was added. Give the user the steps below.
- **A difference:** the download only happens when Claude Code starts in a terminal, so start it once (`claude -p ok` is enough) and compare again. If it is still there, claude.ai has not read the last merge: in **Add > Manage marketplaces**, the **…** menu of the marketplace has **Check for updates**, and **Sync automatically**, which is probably off.

Look at `~/.claude/skills` too. A skill of the repository that also sits there is a duplicate that goes stale. Show the user what differs, bring what is worth keeping into the repository, then offer to remove the copy. Never settle a difference by overwriting: it may be the only copy of an edit.

## Set up claude.ai, once

These steps change the user's account, so they do them:

1. Open [claude.ai/customize/plugins](https://claude.ai/customize/plugins), choose **Add**, then **Add marketplace**, and enter `Androz2091/SKILLS.md`.
2. Choose **Add**, then **Manage marketplaces**, open the **…** menu of the marketplace and turn on **Sync automatically**. It is off at first, and easy to miss. claude.ai may ask to connect their GitHub account.
3. Open the `androz2091` plugin and choose **Add**.
