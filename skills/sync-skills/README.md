# Sync Skills

An agent skill that keeps your other skills the same on GitHub and on your claude.ai account. You edit in one place, the repository; claude.ai follows `main` by itself.

## Install and use

It comes with the `androz2091` plugin, see the [main README](../../README.md#using-a-skill). To use it for your own repository, copy this directory, and replace `Androz2091/SKILLS.md` and `androz2091` with your repository and plugin names. Your repository needs its own [`.claude-plugin/`](../../.claude-plugin) files.

Example requests:

- "Change my story-song skill so it suggests two songs."
- "Are my skills up to date on claude.ai?"
- "Add the skill I have in ~/.claude/skills to my repository."

It needs Claude Code, `git` and a signed-in `gh`.

## Contents

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Entry point: how changes travel, how to make one, and how to check both sides |
| [Agent metadata](agents/openai.yaml) | Codex discovery metadata |

## Contributing and license

Available under the [MIT License](LICENSE). The skill is independent of the products mentioned here, and their menus may change.
