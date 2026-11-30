# Monica Recap

An agent skill that records the end of a day or a trip in a self-hosted [Monica](https://github.com/monicahq/monica) v6 personal CRM. It reads the conversation the user points to (WhatsApp desktop database), finds the photos (Immich), and writes one life event with its participants and best group photos. It also creates contacts for the new people, asks the user a few questions about them, and adds "add them on Instagram / LinkedIn" reminders.

The repository contains the method, not anyone's data. All examples are generic. Read the [privacy notes](references/sources.md#privacy) before keeping anything from a session.

## Install and use

Copy this directory into your agent's skill directory under the name `monica-recap`. For Codex, the usual destination is `~/.codex/skills/monica-recap`. Other agents can read [SKILL.md](SKILL.md) directly and follow its reference links.

Example requests:

- "Use $monica-recap for the trip from Thursday to Saturday; you can read the trip's WhatsApp group."
- "Use $monica-recap for the end of the day."
- "Recap today in Monica: dinner with the team."
- "Add the people from last weekend who aren't in Monica yet, and ask me about them."

The skill needs access you supply separately:
- shell access to the Monica container (or another way to run its actions);
- a read-only copy of the WhatsApp database that the user makes;
- read access to Immich's database and files.

It bundles no credentials or integrations.

## Contents

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Entry point, scope, workflow and safety rules |
| [Sources](references/sources.md) | WhatsApp database and Immich: where the facts are and how to read them; privacy |
| [Monica notes](references/monica.md) | Monica v6 actions for contacts, relationships, life events and reminders, with their pitfalls |
| [Questions](references/questions.md) | The end-of-day reflection, what to ask about an event and each new person, and the defaults applied without asking |
| [Agent metadata](agents/openai.yaml) | Codex discovery metadata |

## Contributing and license

Contributions should improve the method with generic examples. Include no chat exports, photos, names, numbers or instance URLs.

Available under the [MIT License](LICENSE). The skill is independent of the products mentioned here.
