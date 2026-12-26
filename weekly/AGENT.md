# This Week: how Claude makes Josh's weekly picks

Every Sunday night a Claude scheduled task follows these steps. GriffTunes (the jukebox and GriffTunes Car) reads the result
from `weekly/latest.json` on Monday morning, plays it in the **🆕 This Week** tab, and makes a private Spotify playlist of it.
This file is public, like the rest of the repo: it holds no secrets. The passphrase lives only in the task's own prompt.

## 1. What to read first

- `weekly/index.json` and every `weekly/20*.json`: the songs already picked. **Never pick a song twice.** An artist picked as
  "new" in the last 6 weeks is not new any more.
- `weekly/josh.enc` (if it exists): the jukebox's sealed file with Josh's ratings and a taste summary. Open it with
  `pip install --break-system-packages cryptography` then `WEEKLY_PASS='<passphrase>' python3 scripts/weekly_crypt.py open weekly/josh.enc`.
  It holds:
  - `wantedArtists`: artists he marked ⭐ "more from this artist". **They stay eligible no matter how many of their songs got 👎**;
    include 1–3 songs a week by them or their closest neighbors (lesser-known songs he likely hasn't heard; not songs he rated).
  - `ratings`: `{trackId: {r: 1 or -1, name, artist, week, at}}`. **-1 songs never come back.** Thumbs-down means that song
    only, not the artist (Josh's choice). Learn from both: 👍 artists and styles get more like them; several 👎 in one style
    means less of it.
  - `taste.topArtists` `[name, weight 0–1, genre]`, `taste.knownArtists` (every artist in his library: anyone on this list is
    **not** a new artist), `taste.decades` (song counts by decade and genre), `taste.hookedOn` (artists he's binging right now,
    `[name, plays this week, isNew]`), `taste.thisWeek` (what he played in the last 7 days anywhere: `songs` `[name, artist, plays]`,
  `artists` `[name, plays]`, `plays` total), `taste.mostPlayed` (all-time most played songs), `taste.djSkipped` (songs he skipped twice in the DJ).
- `weekly/history.enc`: his Spotify listening history (sealed with the same passphrase). Two helpers read it:
  - `WEEKLY_PASS='<passphrase>' python3 scripts/history_lookup.py summary`: all-time and last-12-months top artists,
    `fadedFavorites` (big artists he hasn't played in 3+ years), `skippedArtists` (artists he mostly skips: avoid them), and his
    top songs year by year. Use it to understand the eras of his life in music, not just this year.
  - `WEEKLY_PASS='<passphrase>' python3 scripts/history_lookup.py check "Title|Artist" "Title|Artist" …`: for each candidate,
    `playedSongBefore` and `artistLifetimePlays`. **Check every candidate before searching for it** (one call with all of them,
    plus spares). **Never pick a song with `playedSongBefore: true`.** An artist with **3 or more** lifetime plays is **not** a
    new artist (`newArtist: false`), even if `knownArtists` doesn't list them.
  - Good sources of picks: neighbors of his `fadedFavorites` and of his top songs from past years (the deep cuts and minor
    singles he never got to), as well as neighbors of what he plays now.
- If there's no `josh.enc` yet, use the Spotify connector: his own playlists (search "my playlists") show his favorite artists.

A short note on his taste is in the task's own prompt; the ratings outrank it once there are some.

## 2. What to pick: 25 songs

**Genre groups (since Dec 28).** Josh doesn't want the genres mixed (a hard rap song right after a 90s country one). Every pick
gets a `genre`, one of `country`, `rock`, `pop`, `hiphop`, and the week is balanced across all four: **6 or 7 each** (25 =
7+6+6+6; give the 7th to whichever group has the strongest picks). Put R&B in `hiphop`; 80s synth-pop, 2000s acoustic pop-rock
and piano pop in `pop`; grunge, alternative and guitar rock in `rock`. File a borderline song by how it sounds (Kenny
Chesney's beach songs are `country`, rap-rock is `rock`). If a group can't be filled with good picks, fill from the next group
over (country↔rock, rock↔pop, pop↔hiphop) rather than pick weak songs, and mention it in the note. **Write the songs in
block order: all `country`, then `rock`, then `pop`, then `hiphop`** (GriffTunes and the Spotify playlist play them in that
order). The 18 new / 7 known split applies to the week as a whole, not to each group.

- About **18 by artists new to him** (not in `knownArtists`, under 3 lifetime plays in `history.enc`, never picked before) and about **7 lesser-known songs by artists he
  already likes** (album tracks and minor singles, not the big hits he'd surely have).
- Within each genre group, match his taste (the eras and sounds he plays most), with a few stretches. The group sizes stay
  balanced (above) whatever he played this week.
- **Follow this week's listening:** about 6–8 of the 25 should be close neighbors of `taste.thisWeek.artists` (same scene, era,
  sound or collaborators), new artists first. If this week leans one way (all 90s country, say), lean the picks inside each group that way (90s-sounding rock and pop),
  but keep the four groups balanced.
  Never pick a song that's already in `taste.thisWeek.songs`.
- No Christmas songs. No live versions, remixes, karaoke, covers by tribute acts, orchestral or "re-recorded" versions. An artist's
  own new recording ("Phillip's Version") is OK only when the original can't be found; say so in the why.
- Order them so the styles alternate (country, hip hop, pop…), strongest first.

## 3. Finding each song (the Spotify connector only)

- Search `track <title> by <artist>` with limit 2–3. Take the result whose artist and title match, from the original album or a
  plain hits compilation. Copy the exact track id from its `spotify:track:…` uri; never guess an id.
- The connector hides some labels' songs (`ALL_CONTENT_LICENSOR_RESTRICTED`, or only live/remix versions come back). Then pick
  a different song or artist. Keep a few spares in mind.
- **At most 45 searches in total.** Stop searching at the first error that looks like rate limiting, and publish what you have
  if it's at least 15 songs.

## 4. Writing the week

Week = the Monday after the run (America/Denver), e.g. `2026-12-14`. **If `weekly/<that date>.json` already exists, stop:
the week is already made (say so in your reply) and change nothing.** Write `weekly/2026-12-14.json`, copy it to
`weekly/latest.json`, and add it to the top of `weekly/index.json`:

```json
{"week":"2026-12-14","title":"GriffTunes Weekly · Dec 14","made":"<ISO time>","by":"Claude",
 "note":"<one short line about this week's mix, about the music>",
 "songs":[{"id":"<22-char track id>","name":"…","artist":"…","album":"…","duration":224213,
           "img":"https://i.scdn.co/image/ab67616d0000b273…","newArtist":true,"genre":"country",
           "why":"<under 110 characters, about the music: era, sound, who it's like>"}]}
```

- **Every song needs a `genre`** (`country`, `rock`, `pop` or `hiphop`), and the songs go in that block order. Check with
  `python3 -c "import json;g=[s.get('genre') for s in json.load(open('weekly/latest.json'))['songs']];o=['country','rock','pop','hiphop'];print(all(x in o for x in g) and g==sorted(g,key=o.index),{x:g.count(x) for x in o})"`: it must print `True` and 6–7 per group.
- `img` is the LARGE cover url from the search result (`display.covers`). `duration` is `duration_ms`.
- **Every song needs an `img`.** If any are blank, fetch those tracks from the Spotify connector by uri (`get_entity`, up to 20 per call;
  these aren't searches) and copy the LARGE cover. Before committing, run
  `python3 -c "import json;print([s['name'] for s in json.load(open('weekly/latest.json'))['songs'] if not s.get('img')])"`: it must print `[]`.
  (The Dec 21 week went out with no covers at all.)
- **Never write anything about Josh himself** in this public repo: no play counts, no "you listened to X 40 times", no ratings,
  nothing from `history.enc`. The whys are about the music only. (The private email may give the reason in personal terms, e.g. "a
  deep cut from the album behind a song you played all the time in <year>".)
- Check the JSON with `python3 -c "import json;json.load(open('weekly/latest.json'))"`, then commit only the `weekly/` files
  to `main` ("This Week: Dec 14") and push. GitHub Pages publishes it within a minute.

## 5. Done

Reply with one short paragraph: the week, how many songs, how many new artists, and anything that went wrong.

- A week that was remade by hand carries `"redo": 2` (the jukebox builds a new Spotify playlist for it). Weekly runs never set it.
