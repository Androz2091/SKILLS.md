---
name: story-song
description: Choose a song for an Instagram story from a photo and the user's own stats.fm listening history. Ask first what the photo makes them feel, then rank what they played recently or a lot, and recommend one song. Use when the user shares a photo and asks for a song, a story soundtrack, or another suggestion.
---

# Story song

Find the song that fits both the photo and the person posting it: the feeling they see in it, and music they really listen to.

This skill only reads and recommends. It never posts a story, and never edits the photo.

## Ask about the feeling first

**Before fetching anything or naming a song, ask: "What does this photo make you feel?"** (in the user's language). Then stop and wait for the answer.

- Ask it as an open question. Don't suggest a mood: your reading of the photo would steer theirs.
- If the user already said what they feel, don't ask again: repeat it in one line and go on.
- If they don't know, offer two or three moods you see in the photo and let them pick.
- In the same message, ask for the photo or the stats.fm username only if it is missing.

Their answer outranks your own reading of the photo. Keep their words and use them to judge every candidate.

## Workflow

1. **Look at the photo** for what a song can echo: light, colours, season, place, pose, clothes, energy. Describe people by what is visible. Don't guess who they are, their origin, or their relationship to the user, and never pick a song or a language because of how someone looks.
2. **Rank the listening history** with the script (Python 3, no dependencies), from this skill's directory:

   ```bash
   python3 scripts/rank.py USERNAME --top 200
   ```

   USERNAME is the part after `stats.fm/` in the profile link. Each line shows the streams over 4 weeks / 6 months / lifetime. The score favours songs played recently or a lot: 40% for 4 weeks, 30% for 6 months, 30% for lifetime. Change it with `--weights` if the user asks for more recent or older songs.
3. **Shortlist by feeling, then by score.** Among the best-ranked songs, keep those whose sound and theme match the user's words. A high score never saves a song with the wrong mood. A song far down the list needs a clearly better fit.
4. **Check what the song says.** A cheerful tune can be about a breakup. Look up the theme of the lyrics when you are not sure of it; if you can't, say you haven't checked. Don't quote lyrics.
5. **Recommend one song.** Use the format below.

## Answer format

Write in the user's language, and keep it short:

- **Title, artist**, and how much they play it (real numbers from the script).
- Two or three reasons, each linking the user's feeling or a visible detail to the song.
- The part to use in the story: intro, verse or chorus. No timestamps unless you checked them.
- How it may be read, if that matters: a love song under a photo of someone can look like a declaration, a breakup song like a message.

"Another one" means one new song, never one already suggested. Give a list only when asked for one, and still name your pick.

## Be honest about the data

- Say which periods were read, and pass on any warning the script prints. The stats.fm API stops at 10,000 songs per period.
- If a profile or its top tracks are private, the script fails. Ask the user to make them visible in their stats.fm privacy settings, or to paste a list of songs. Don't invent a history.
- Counts are per track version, so a remaster or a live version is a separate line.

## Privacy

The photo and the listening history stay in the conversation. Don't upload the photo anywhere, don't put names or details from it in a search, and save neither in this directory.
