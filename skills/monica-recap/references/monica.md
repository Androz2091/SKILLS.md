# Monica v6 notes

Facts about Monica v6 (`v6.0.0-preview`, Laravel) that a recap needs. Check them against the running version: it is a preview and may change.

## Reaching it

On a self-hosted instance in Kubernetes, run PHP in the app container. The pod name changes on every rollout, so look it up first. Send the script on stdin so no file is left in the container:

```sh
kubectl -n <namespace> exec -i <monica pod> -c <app container> -- php artisan tinker < script.php
```

Wrap a change in `DB::beginTransaction()` and end with `DB::rollBack()` for the dry run. Run it again with `DB::commit()` once the output is right, and catch `Throwable` to roll back on any error.

## People

- Each vault has one contact with `is_me = true`: the user. Events are recorded on it.
- `App\Actions\CreateContact(user, vault, firstName, lastName, nickname, …)` creates a contact on the vault's default structure.
- Phone numbers live in a repeater. Find the field with key `phone` in the contact's structure version, and its parent field (the repeater). Then:
  1. `CreateFieldValueRow(user, valuable: contact, field: repeater)`;
  2. `SetFieldValue(user, valuable: contact, field: phoneField, row, value: '+1…')`.
- A new contact starts on the vault's **default template**. After an import, that default can still be a basic template (photo, birthday, phone, email, address, note) while the imported contacts use a richer one (social profiles, how we met, studies, interests, gift ideas). Check the default with `VaultDefaultTemplate`. If it's the basic one, make the rich one the default (`SetVaultDefaultTemplate(user, vault, structureVersion)`), and move the contacts still on the basic one with `MoveRecordToStructureVersion(user, record, structureVersion)`, which carries their values over. Compare each contact's count of values before and after the move.
- **How we met** lives in the rich template: `met_context`, `met_where`, `met_on` (a date; the year or month can be unknown) and `introduced_by` (a related contact). Fill only what the user said.
- Social profiles live in the `online_profiles` repeater: one row per profile, with `online_profile_label` ("Instagram", "LinkedIn") and `online_profile_link` (the URL). When the user gives a profile, add it there, and drop the matching "Add … on …" reminder if it hasn't fired yet.
- To find a field in a structure, use `Field::where('key', …)->whereHas('sectionVersion.structureVersions', fn ($q) => $q->where('structure_versions.id', $contact->structure_version_id))`.

## Relationships

- `CreateRelationship(user, vault, contact, relationshipType, otherContact?, firstName?, lastName?, createsRecord = false, swapped = false)`.
- For directed types, side A carries `role_a`. On `parent_child`, **A is the parent**. To make the other person the parent of `contact`, pass `swapped: true`.
- With no `otherContact` and a `firstName`, the other person is created as a **partial contact**: listed in the relationship, kept out of the main lists. That's the right shape for "X's mom" with no name of her own.
- Types are per account. Look them up by `key` (`parent_child`, `sibling`, `partner`, `friend`, …).

## Life events

- `CreateLifeEvent(user, vault, contact: me, lifeEventType, happenedOn: CarbonImmutable, title, narrative, location, participants: [contacts…])`.
- Types are per account. Look them up by `key`. The built-in `trip` type has no photo field (only mode, reference, ticket, note), so put photo links in the narrative.
- There is no end-date parameter: for a trip, set `ended_on` after creating (`forceFill(['ended_on' => …])->save()`).
- Participants are set at creation. To add people later, recreate the event (`DestroyLifeEvent` then `CreateLifeEvent` with the same title, narrative and location) inside one transaction, or let the user add them in the UI.

## Fixing a relationship's direction

To flip a parent link entered backwards, use `UpdateRelationship(user, vault, contact, relationship, relationshipType, status, startedOn, endedOn, contactHoldsRoleA)`. Pass the existing status and dates, and set `contactHoldsRoleA` to whether `contact` should be the parent. Check the family links after an import: a source app's "parent" can mean the opposite.

## Text is stored escaped

`v6.0.0-preview.1` stores `>`, `<` and `&` from `SetFieldValue` as `&gt;`, `&lt;` and `&amp;`, then escapes them again on the page, so a note shows `&gt;`. Builds of `main` from 2026-11-26 on ([#8051](https://github.com/monicahq/monica/pull/8051)) store text as typed. Either way, read a note back after writing it. Where the only difference is these entities, update that `field_values` row's text (`value_text` or `value_string`) to the raw characters, then check the page. Notes written before the fix keep their entities until you fix them.

## Changing an event's participants

`UpdateLifeEvent(user, vault, contact: me, lifeEvent, lifeEventType, happenedOn, userWasThere, title, narrative, location, durationInMinutes, participants: [...], values: null)`. Pass the event's current title, narrative, location and `user_was_there` unchanged: builds of `main` from 2026-11-29 on require `userWasThere`, which `v6.0.0-preview.1` doesn't have. `values: null` leaves every field value, photos included, as it is. Check afterwards that the narrative and the number of values are identical.

## Reminders

- `CreateManualReminder(user, record: contact, name, startsOn: 'YYYY-MM-DD', cadence: ReminderCadenceEnum::Once|Weekly|Monthly|Yearly, timeOfDay: 'HH:MM')`.
- `DestroyReminder(user, reminder)` also cancels its upcoming occurrences.
- Look for a reminder with the same name on the same contact before creating one.
