# Sources

Where the facts come from, and how to read them without changing anything.

## WhatsApp (macOS desktop app)

The app keeps its database in `~/Library/Group Containers/group.net.whatsapp.WhatsApp.shared/ChatStorage.sqlite`, with `-wal` and `-shm` files next to it.

- **Getting a copy.** macOS protects that folder: a shell or an agent gets "Operation not permitted", and a glob there finds nothing. Do not work around it. Ask the user to copy the three files with the Finder (Go → Go to Folder…, ⇧⌘G, then accept the "access data from other apps" prompt) to a folder you can read. Then move them to your private scratch directory. Open the copy read-only, for example `sqlite3 -readonly` or `file:…?mode=ro`.
- **Dates.** Core Data seconds since 2001-01-01: add `978307200` to get Unix time.
- **Tables you need:**
  - `ZWACHATSESSION`: one row per chat.
    - `ZSESSIONTYPE`: `0` 1:1, `1` group, `4` community parent.
    - `ZPARTNERNAME`: the name the user saved, or the number when the person is not in the address book.
    - `ZCONTACTJID`: a `…@lid` or a phone JID.
    - `ZCONTACTIDENTIFIER`: for a 1:1 chat, the phone JID (`<digits>@s.whatsapp.net`).
    - `ZLASTMESSAGEDATE`.
  - `ZWAGROUPMEMBER`: group members by `ZCHATSESSION`. `ZMEMBERJID` is almost always a `…@lid` with no number.
  - `ZWAPROFILEPUSHNAME`: `ZJID` → the name people chose for themselves.
  - `ZWAMESSAGE`: `ZCHATSESSION`, `ZMESSAGEDATE`, `ZISFROMME`, `ZTEXT`, `ZMESSAGETYPE` (`0` text, `1` image, `2` video), `ZGROUPMEMBER` (→ the sender in a group), `ZFROMJID`.
- **A member's phone number.** Join the member's LID to a 1:1 chat with the same `ZCONTACTJID`, and read that chat's `ZCONTACTIDENTIFIER`. A member you never chatted with alone has no number: match them by name, or ask.
- **Finding the conversation.** Count messages per chat within the period and list the busiest, by name only. Read the text of the conversation the user authorized, and nothing else.
- **Media.** The database holds no photos. They live under `Message/Media/` in the same protected folder; use the photo library instead unless the user copies them.
- **Shell pitfall.** In zsh, never call a loop variable `path`: it is tied to `PATH` and the next commands stop being found.

## Immich

Query Immich's Postgres directly, read-only, and read the files from the server container.

- `asset`: `id`, `"localDateTime"` (the local time the photo was taken), `type` (`IMAGE`, `VIDEO`), `"deletedAt"`, `"ownerId"`.
- `asset_exif`: `"assetId"`, `city`, `state`, `country`. These are good for the event's location and for filtering the period.
- `asset_face`: one row per detected face (`"assetId"`, `"deletedAt"`). Many faces in one photo means a group photo.
- `asset_file`: `"assetId"`, `type` (`thumbnail`, `preview`), `path` inside the server container.

To find group photos:

1. Count the faces per image in the period, keep the images with at least half the group's size, and cluster them by time (20 minutes) to see the distinct moments.
2. Copy the thumbnails of those images (`cat` the `path` out of the server container), convert them to JPEG (`sips` on macOS), and tile them into one numbered contact sheet (Pillow) to compare at once.
3. Fetch the `preview` files of three or four finalists to check faces and eyes.
4. Link a chosen photo as `https://<immich host>/photos/<asset id>`.

## Privacy

- Keep chat copies, extracted text, member lists, phone numbers and photo files in a private scratch directory, never in this repository or in a commit.
- Print counts and masked values (the last two digits of a number) in logs. Show real names only to the user.
- When the recap is done, offer to delete the chat database copy and the photo previews. The database contains every message the user ever exchanged.
