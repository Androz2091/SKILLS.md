# Story Song

An agent skill that picks a song for an Instagram story. It first asks what the photo makes you feel, then looks through your [stats.fm](https://stats.fm) history, favours what you played recently or a lot, and recommends one song with its reasons.

## Install and use

Copy this directory into your agent's skill directory under the name `story-song`: `~/.claude/skills/story-song` for Claude Code, `~/.codex/skills/story-song` for Codex.

Example requests:

- "Use $story-song for this photo, my profile is stats.fm/USERNAME."
- "Another one."
- "Give me a top 5."

It needs an agent that can see images, Python 3, internet access, and a stats.fm profile whose top tracks are public. It needs no account or key.

## Contents

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Entry point: the opening question, workflow and answer format |
| [rank.py](scripts/rank.py) | Reads a public stats.fm profile and ranks its songs |
| [Agent metadata](agents/openai.yaml) | Codex discovery metadata |

## Contributing and license

Contributions should improve the method with generic examples. Include no photos, usernames or listening histories.

Available under the [MIT License](LICENSE). The skill is independent of the products mentioned here, and the stats.fm API it reads may change.
