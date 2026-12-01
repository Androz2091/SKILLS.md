---
name: monica-recap
description: Record the end of a day or a trip in a self-hosted Monica v6 personal CRM. Gather what happened from an authorized chat (WhatsApp desktop database) and the photo library (Immich), write one life event with its participants and best photos, create contacts for new people, ask the user about them, and add follow-up reminders.
---

# Monica recap

Turn "today" or "that trip" into one well-formed memory in Monica: what happened, when, where, with whom, and the one or two photos worth keeping. Then make sure every person who was there exists in Monica and that the user is asked what is worth remembering about the new ones.

This skill writes to the user's own Monica. It does not message anyone, post anywhere, or change other services. Reading a chat's text needs the user's explicit permission for that conversation.

## Two modes

- **End of day:** ask the [end-of-day questions](references/questions.md#end-of-day) first, and write one journal entry for the day from the answers. Then look at the day's chats and photos only for what the answers mention (a dinner, a person), with the user's permission, and record any event, people facts and new contacts as below.
- **Trip or event:** run the workflow below, and ask the questions about the event and the new people at the end.

## Inputs to confirm first

- **The period**: one day, or a trip's first and last day. Ask if the user did not say.
- **The conversations you may read**: by default, none. The user names them ("the group for the trip", "my chat with X"), or allows you to look for the busiest chats in the period and read the one that matches.
- **Where Monica writes**: the vault (the user's main people vault), and the user's own "Me" contact in it.

## Workflow

1. **Collect the facts.** See [Sources](references/sources.md) for how to reach each one.
   - Chat: in the authorized conversation, the plan (dates, place, who comes, who drops out), the day-by-day messages, and the wrap-up messages (thanks, ratings, next plans). Note who organised what.
   - Photos: the photos taken in the period, with their place names and the number of faces in each.
   - Never copy into Monica door or lockbox codes, the address of anyone's home or office, booking references, payment details or amounts owed.
2. **Match the people.** For each participant, look for a Monica contact by phone number first (the chat app maps a member to a number only when you have a 1:1 chat with them), then by full name. List the matches, the people not in Monica, and anything uncertain. Never merge on a first name alone.
3. **Draft the life event** and show it to the user before writing if anything is uncertain:
   - **Type**: the built-in type that fits (`trip` for several days away, `meal`, `time_together`, `concert`, `hike`, …).
   - **Dates**: the start day, and the end day for a trip. The area or town as the location, never a street address.
   - **Title**: short, in the user's language ("Thanksgiving in …", "Dinner at …").
   - **Narrative**: in the user's language, first person, a few lines. Who organised, who was there, one line per day with the highlights, and the closing mood (a rating someone gave, the next plan).
   - **Participants**: Me, plus every matched contact.
4. **Pick the photos.** Choose one or two group photos where everyone is visible, eyes open, with the setting in view; prefer different moments. Show them to the user when you can. If the event type has no photo field, add the links to the photos in the narrative.
5. **Create the new people** as contacts with the name and the phone number you have, on the vault's rich template (see [Monica notes](references/monica.md#people): check the vault's default template before the first one). Add relationships the chat makes explicit, for example someone's mother as a parent. A person known only through someone else ("X's mom") with no name of their own becomes a partial contact via the relationship.
6. **Add reminders** for every new contact, one-time, the next morning at 09:00: "Add <first name> on Instagram" and "Add <first name> on LinkedIn", in the user's language. Skip one if the contact already has that profile.
7. **Ask the user** the questions in [Questions](references/questions.md): about the event first, then a few about each new person. **For every contact you create, always ask how the user met them and when**, even if the chat seems to answer it; "I don't know" is a fine answer, and then you leave the fields empty. Keep it to what matters and accept "I don't know". Write the answers into the contacts (names, how you met, notes, dates) in the user's exact words, and report what changed.
8. **Verify** by reading back the event (dates, participant count, narrative) and the new contacts. Report the event, the photos chosen, the contacts created, the reminders, and what is still unknown.

## The user's words are never changed

**Store everything the user writes exactly as written:** notes, journal text, answers, pasted texts. Don't fix spelling or grammar, don't rephrase, translate, summarise, reorder, add headings, or add facts and guesses of your own, not even an obvious correction.

- **A note about one person, cut from a longer text,** is an exact substring of it. Check that before writing.
- **Leave out only** lines that are clearly instructions to you, such as "add this to her contact".
- **After writing, read the value back** and compare it with the source, byte for byte. Fix anything the app altered; see [Monica notes](references/monica.md#text-is-stored-escaped).
- **Your own additions** (a date, a link, an inference) go nowhere unless the user asks, and then in a separate note. A title is the user's words, or ask for one.

## Rules for new contacts

- **Always ask how and when you met.** Every time you create a contact, ask the user how they met this person (where, through whom, in what context) and when (a date, a month, or an approximate period). Not knowing is fine: record what they know, leave the rest empty, and don't ask again.
- **Use the rich template.** A new contact starts on the vault's default template. Make sure that default is the vault's full template, with how-we-met, social profiles, studies and interests, before you create anyone. A contact created on a basic template has nowhere to store those answers.

## Writing to Monica safely

- Use Monica's own actions, not raw SQL, so counts, timelines and reminders stay consistent. See [Monica notes](references/monica.md).
- Run every multi-step change once inside a database transaction that rolls back (a dry run), read its output, then run it for real.
- Leave no files inside the Monica container: pipe scripts into `php artisan tinker` through stdin.
- Write the same person once. Check for an existing contact or reminder with the same name before creating one, so a rerun does not duplicate it.

## Privacy

This directory holds the method only. Chat copies, photo previews, names, numbers and drafts belong in a private scratch directory outside it, which you delete when the user agrees. Read [Sources](references/sources.md#privacy) before keeping anything.
