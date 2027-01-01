# GriffTunes changelog

Newest first. Version numbers also show in GriffTunes under **Settings → About GriffTunes**.

## GriffTunes Car 1.87 — January 1, 2027

(The jukebox stays at 1.86.1.)

- **Shuffle my albums keeps going.** One tap now hands Spotify up to 200 songs (about 12 hours) instead of 25, one from every album before any album comes round again. It still plays with the phone locked.
- **No more looping:** GriffTunes Car turns Spotify's Repeat off before the music starts, then checks that it really went off and asks again if it didn't. Before, it asked once and never checked.
- **The same song on two albums** (the original and a greatest hits, say) counts as one song.
- **Only songs that played count as played.** Songs further down the list that you never got to can come up next time. With the phone locked this is worked out when the app is next opened. Starting Shuffle by way of "Open Spotify first" used to forget to note any songs at all; fixed.

## 1.86.1 — December 28, 2026

- **The music video now fills the album art and the record beside it,** edge to edge with the same rounded corners, instead of a smaller box hanging off to the side.
- **No black bars:** the video is scaled to fill its window, so a square-ish 80s video (like Scritti Politti's) no longer shows black strips down the sides. A little of the picture's edges is cut off instead.
- **Captions stay off** (no more "[Music]" over the video).

## 1.86 — December 28, 2026

- **Music videos only when you ask.** A **▶ Video** button now sits on the corner of the Now Playing album art. Tap it and the song's official music video plays (still without sound) over the art, and keeps going for the songs after it, also on the record wall screensaver. Tap **Video** again, or tap the video itself, to stop. It's off every time GriffTunes opens.
- If a song has no official video, a short note says so and the next song that has one shows it.
- Videos are only looked up while the button is on, so YouTube's daily allowance isn't used on songs nobody watches.
- **Settings → Screen → Video button** hides the button altogether.

## 1.85 — December 28, 2026

- **New: music videos.** While a song plays, its official music video plays **without sound** in a small window over the Now Playing art on the jukebox, and in the top right corner of the record wall screensaver. It stays close to the song: it pauses when the music pauses and jumps along when you skip ahead. Other screensavers, the full-screen turntable, the Couch Remote and GriffTunes Car never show it.
- **Only the real thing:** GriffTunes looks for the artist's own (or VEVO) channel, or a title that says "Official" and names the artist. It skips lyric videos, live versions, covers, audio-only uploads and videos much shorter or longer than the song. No official video, or one its owner won't let play outside YouTube: no window.
- **Tap the window to hide it** until the next song. Turn it off altogether in **Settings → Screen → Music videos**.
- **Setup, once:** a YouTube key in **Settings → Connections → YouTube** (Google Cloud → enable YouTube Data API v3 → create an API key; the ⓘ has the steps). Leave it empty to use DJ Griff's voice key, if YouTube Data API v3 is turned on for that key's project. The key stays on this jukebox, like the other keys.
- **Each song is looked up once** and remembered on the jukebox (a song with no video is checked again after 45 days). YouTube allows about 100 new songs a day; after that, new songs wait until midnight Pacific. YouTube may show an ad before some videos.

## 1.84 — December 26, 2026

- **This Week plays in genre runs.** Each weekly pick now has a genre (`country`, `rock`, `pop`, `hiphop`), and a week plays in that order: all the country, then rock, then pop, then hip hop, so a hard rap song never follows a 90s country one. The Spotify playlist uses the same order. Weeks made before Dec 28 have no genres and keep their old order.
- The This Week tab shows a heading per genre and buttons for **Play all, Country, Rock, Pop, Hip Hop** (each with its song count). On an earlier week the buttons add that genre to Up Next. A single-genre run hands off to Josh DJ when it ends, like the full week.
- Hey DJ: "play this week's country", "the weekly hip hop", "play this week's rap" and so on. The Couch Remote's genre buttons work too.
- GriffTunes Car 1.84: the This Week tile gets "This week by genre" buttons (All, Country, Rock, Pop, Hip Hop) on the big radio view.
- The weekly picks (`weekly/AGENT.md`): 6 or 7 songs per genre every week, written in block order, R&B with hip hop, 80s synth-pop and 2000s acoustic pop with pop, grunge and guitar rock with rock. A thin group borrows from the one next to it. The weekly email groups the songs by genre.

## 1.83.1 — December 26, 2026

- **Fixed: the speakers could stay on all night.** GriffTunes only turned them off if it remembered turning them on, and it forgot that after some reloads. It also tried just once, so one missed answer from the Hue Bridge left them on for good. Now it looks at the plugs themselves: if they're on and nothing has played for the quiet time (2 hours), it turns them off, checks that they went off, and tries again every 2 minutes if they didn't.
- **It won't cut off your phone:** if Spotify is playing on those speakers from somewhere else, the 2 hours start over.
- **See when they'll go off:** the Speakers row in the Lights window shows the time.

## 1.83 — December 25, 2026

- **Record wall: play a single song right away.** Each song in a pulled record's list now has a **▶** next to its **＋**. ▶ plays it now (3 credits, like Play now everywhere else) and ＋ still adds it to Up Next (1 credit). The record and its list stay out, so you can line up more, and the song that's playing shows a ♪.

## 1.82 — December 25, 2026

- **New on the record wall: a 1980s flip clock.** A walnut clock radio stands on the crates at the bottom right and shows the real time, 12-hour with AM/PM. The cards fall when the minute changes, and all of them go together on the hour.
- **Its own little lamp:** the case takes the album's colors like the rest of the shop, but the numbers and the radio dial stay warm and readable, even when the shop lights go down.
- **Lyrics on the record wall sit a little higher,** so a long line stays clear of the clock.

## 1.81.2 — December 25, 2026

- **The speakers stay on for 2 quiet hours** before GriffTunes turns them off (was 30 minutes). A jukebox still set to 30 moves to 120 by itself; any other number is kept. Change it in Settings, next to the speaker plugs: **Turn off after quiet**.
- **Fixed: a reload during a quiet stretch no longer leaves the speakers on.** When GriffTunes reloaded itself for an update or the weekly fresh start, it forgot it was counting down to speakers off. Now the countdown carries on.

## 1.81.1 — December 24, 2026

- **Couch Remote: This Week is readable on a phone.** Each song shows its full title, the artist and why Claude picked it, with the ⭐ 👍 👎 buttons on their own line below. Before, the buttons squeezed the title down to a few letters. The jukebox screen is unchanged.

## 1.81 — December 24, 2026

- **New: the WiiM helper, so you can stop trusting the WiiM every week.** The WiiM uses a homemade certificate, and Chrome forgets that you trusted it after about a week. A tiny program in the Chromebox's own Linux (`helper/`) now talks to the WiiM instead, so Chrome never sees the certificate. That should also keep the "Not secure" label away.
- **Setup, once:** turn on Linux on the Chromebox, run the setup command (Settings → About GriffTunes → Troubleshooting has it), then turn on **Use the helper on this Chromebox** in Settings → Connections. Off until you do.
- **After the Chromebox restarts,** tap **GriffTunes Helper** in the app launcher once. If it isn't running, GriffTunes says so on screen and tries the direct connection.
- **Locked down:** it only listens on the Chromebox itself, only answers GriffTunes, only contacts home network addresses, and only passes on play, stop, volume and status.
- **Check the connection** in Settings → Connections tests the helper too.

## Backup and chart job fixes — December 23, 2026 (no new version)

- **The dance and Christian chart jobs try again when Spotify has a hiccup:** up to three tries, a minute apart. Before, one timeout meant no update until the next day.
- **The Mac mini's backup no longer stops when macOS won't let it delete an old zip.** A second backup on the same day gets the time added to its name, and old zips that can't be removed stay until you delete them. Run the setup command in `RESTORE.md` once more on the Mac mini to get all of it.

## 1.80.3 — December 23, 2026

- **Couch Remote: rows of album covers slide with your finger again,** on the tabs, in search and on artist pages. An iPhone wouldn't scroll them, so GriffTunes now moves them itself, with a glide when you let go. Up-and-down scrolling and taps work as before.

## 1.80.2 — December 23, 2026

- **Couch Remote: the A–Z letters are all in view,** and so are the Artists and Christmas chips and the Countdown years. They had the same trouble sliding sideways on an iPhone.

## 1.80.1 — December 23, 2026

- **Couch Remote: every tab is in view.** The tab bar (My Albums, Countdown, Grad Year…) wouldn't slide sideways on an iPhone, so the last tabs couldn't be reached. On phones the tabs now sit on a few rows. The jukebox screen is unchanged.

## 1.80 and GriffTunes Car 1.68 — December 23, 2026

- **New: Christian Countdown**, next to Dance in the Countdown tab on the jukebox, the Couch Remote and Car: the top 25 of this week's Billboard Hot Christian Songs, #25 to #1. A daily GitHub job (`update-christian.yml`) keeps `christian-top25.json` current from a fan-made Spotify playlist that copies the chart. The jukebox makes no Spotify requests for it.
- **Mission Control has a Christian chart light**, with the same checks as the dance chart.
- **Fixed: the Dance Countdown's date was a week early.** Billboard publishes on Tuesdays and dates the chart for the coming Saturday; the job used the past Saturday. The songs were always right.

## 1.79 — December 22, 2026

- **Mission Control opens inside GriffTunes:** Settings → System → Open Mission Control on the jukebox, and a Mission Control button on the Couch Remote. Both say right there whether anything is broken.

## 1.78 — December 22, 2026

- **Mission Control watches DJ Griff:** his writing (Gemini), his voice (Google Text-to-Speech), and getting him onto the speakers (clip upload and the WiiM). The jukebox notes how each one went whenever he talks, and checks the two keys once a day with free look-ups, so a dead key or a retired Gemini model shows up before a party.
- **Three more lights:** the This Week Spotify playlist, sending your ratings to Claude, and the Josh DJ's daily profile refresh.

## 1.77 — December 22, 2026

- **Mission Control watches New Releases too:** whether Friday's list was built, how many albums it has, and whether it's only partly done.

## 1.76 — December 22, 2026

- **New: Mission Control** (`mission.html`), one page with a light for everything that runs by itself: the dance chart, Hot 100, This Week picks, the monthly backup, the overnight song finder, the jukebox, its Spotify sign-in and its version. Lights judge the result (is the chart fresh, are the covers there), not just whether a job ran. Anything yellow or red says what to do.
- **Emails** when a light turns red, and again when it's fixed (by way of GitHub).
- The jukebox reports in about once an hour, using the This Week GitHub key: version, Spotify sign-in and search state, and the song finder's last run. The page is public, so it never sends keys, addresses or what's playing.
- The Mac mini backup setup can now report each backup too. Run it again to turn that on.

## 1.75 — December 22, 2026

- **Yacht Mode: the fact ticker is no longer cut off by the rope.** The big album covers now give up a little height to make room for the teak frame, and the ticker keeps its normal large size (it used to shrink in Yacht Mode).

## 1.74 and GriffTunes Car 1.67 — December 22, 2026

The rest of the whole-app audit.

**Jukebox**

- **The screen comes up right away.** Tabs and Up Next no longer wait for Spotify's player. A song picked in those first seconds waits for the player; if a song from before a reload is still on, it lines up behind it.
- **Couch Remote:** Skip, Josh DJ and This Week no longer end in "The jukebox didn't answer" while DJ Griff is talking.
- **Tabs keep their last list** when Spotify doesn't answer, instead of showing an error.
- **Updates:** the Update button and automatic reload only appear for a real new version, not for chart or ratings updates. An update no longer ends a paused countdown. Phones download the page only when it has changed.
- **This Week:** the Spotify playlist is filled on the next try if adding the songs fails (it could stay empty). One rating Spotify turns down no longer holds up the others.
- **Skips** on the screensaver, the turntable and the memorial count for the Josh DJ, like the main Skip button.
- **Albums with more than 50 songs** show and queue all of them.
- **DJ Griff:** if the WiiM drops off just as he starts, the volume goes back to normal.
- **Lyrics:** a network problem no longer sticks as "No lyrics found"; it tries again after 30 seconds.
- **Backup:** Save backup also keeps your recent plays. RESTORE.md now covers the This Week passphrase and GitHub key, and the dance chart job.
- An error page from GitHub is never kept as the offline copy. Yacht Mode's sea rests while something covers it. Unused screenshots removed.

**GriffTunes Car 1.67**

- **👎 counts in the car too:** Shuffle, stations, the Josh DJ and This Week leave those songs out. Ratings and ⭐ from the jukebox arrive with Copy from the jukebox.
- Albums with more than 50 songs show and play all of them (Shuffle still picks from the first 50).
- Asks Spotify what's playing about half as often, less when paused, and gives up on requests that never answer (weak signal).
- Update checks use far less data.

## 1.73 — December 22, 2026

Seven fixes from the whole-app audit:

- **The first song of the night no longer wipes out the second.** While the lights and speakers wake up, + Queue lines up behind the song that's about to start. If something else does start meanwhile, the waiting song goes back to the front of Up Next. A second song also waits for the same speakers instead of starting on the jukebox itself.
- **👎 really keeps a song away.** No station, the Josh DJ, the house mix, shuffle, Christmas Mode or an album carrying on picks it again (other versions by the same artist count too). You can still pick it by hand, and countdowns still play it in its place. 👎 on a song already skipped twice no longer counts as a play.
- **House mix and My Library use your saved albums too,** not just Liked Songs, with no Spotify requests (from the Josh DJ's profile). My Library no longer stops once every Liked Song has played.
- **A Spotify hiccup no longer marks songs "not on Spotify" for 30 days.** Only a real answer counts. Songs marked missing by the older finder get one more look, at the usual gentle pace. The overnight finder stops for the night after five errors in a row.
- Fixed: the jukebox would have frozen at exactly 100 Liked Songs.
- Fixed: one failed Spotify request could silence the house mix for 30 minutes.
- Fixed: when Spotify turned down the sign-in early, the jukebox kept reusing it for up to an hour. It now gets a new one right away.

## 1.72.2 — December 21, 2026

- Fixed: on the "Pick a song!" screen the small Alpine screen sat in the left column only (half as wide as the card), so with 1.72.1 it came out small. It now spans the whole card, like the House Mix button.

## 1.72.1 — December 21, 2026

- Fixed: the small Alpine screen (1.71.1) came out nearly square, with tiny writing, where Now Playing is narrow ("Pick a song!" with nothing playing). Its height now follows its width, so it keeps the same shape at any size.

## GriffTunes Car 1.66 — December 21, 2026

- **Earlier weeks of This Week:** under the Josh DJ and This Week buttons on the Radio tab, **Earlier weeks: Dec 14 · Dec 7 …** plays that week's picks (👍 / 👎 / ⭐ work as usual). The This Week button says which week is on. A week opened once is kept on the phone for drives with no signal.

## 1.72 — December 21, 2026

- **This Week: earlier weeks.** Buttons at the top of the This Week tab (This week · Dec 14 · Dec 7 …) open any earlier week's picks, with the same 👍 / 👎 / ⭐. Tap a song from an earlier week to add it to Up Next, or **＋ Add all 25 to Up Next**. They're free, like the This Week station. The station (88.1) still plays the newest week.

## 1.71.1 — December 21, 2026

- **The jukebox's small Alpine screen shows the song.** It's a little taller, with the station on top and a full-width bottom line: the station's name for a few seconds, then the song and artist scroll across, like the full faceplate. This Week now shows its name (the line was blank before).

## 1.71 — December 21, 2026

- **Couch Remote: the Alpine radio.** The old tuning dial in Now Playing is replaced by the same upright Alpine as GriffTunes Car: the green display with the station and the song scrolling by, presets 1–6, SEEK < > (it rolls through the stations and starts the one you stop on after a moment), BAND for the next six, the knob for play/pause, and Josh DJ / This Week buttons. Every change plays on the jukebox.
- Fixed: since 1.70.2 the JOSH DJ button no longer lit up while the Josh DJ was on.

## 1.70.2 — December 21, 2026

- **The RADIO button lights for This Week (88.1) and Josh DJ (87.7) too,** so it always matches the radio display. Before, it stayed dark on those two stations while the dial showed them.

## 1.70.1 — December 21, 2026

- **Couch Remote: ⭐ 👍 👎 show that they worked.** The ratings reached the jukebox, but the phone never lit the buttons or said anything, so it looked like nothing happened. The buttons now light up right away with a short note, and they show the jukebox's ratings for the song that's playing (also ones made on the touchscreen or by voice).

## 1.70 — December 21, 2026

- **− and + volume buttons on every mini player:** the screensaver's mini player, the turntable's control bar and the Fitzgerald memorial's. Like the main player's: a tap moves the volume 2 points, holding keeps going.

## 1.69 — December 21, 2026

- **Record wall: pick songs from a record.** Tapping a record on the wall now shows its songs in a list beside it (the record moves left to make room). Tap a song to add just that one to Up Next (1 credit, like anywhere else; a ✓ marks songs already lined up), or use **＋ Add whole album** / **▶ Play album** as before.
- A tapped record stays out for 45 seconds, and longer while you scroll or tap the list. Tap the record again to put it back.

## 1.68.1 — December 21, 2026

- **The orb covers the album art completely.** While DJ Griff (or the sponsor ad) talks, the cover behind the orb is now a solid dark color instead of see-through, so nothing on the artwork shows around the orb.

## 1.68 — December 21, 2026

- **A word from our sponsor:** the Blackrocks Brewery radio ad plays between songs, about every 10 songs (Settings → DJ Griff → Sponsor ad).
  - **When:** it waits for a song to end on its own. Paid songs keep their place in line, Skip ends the ad, and DJ Griff stays quiet in that gap. It never plays by itself in Christmas Mode, Yacht Mode, All Too Well or the Fitzgerald memorial.
  - **On screen:** the glowing orb in orange and white, moving with the ad's voice, the words as they're said, and the Blackrocks logo beside it (under it on the screensaver).
  - **Lights:** the Hue lights trade orange and white, dim for "Open 'till empty," then go back to the music. Lights that are off stay off.
  - **Mirrorball:** on for the ad, then off. If it was already on, it stays on.
  - **Settings:** on/off, how often, and ▶ Play the ad now (it pauses the song and picks it back up).

## 1.67.2 — December 21, 2026

- **A proper NEW sticker on the This Week tab:** a red starburst with a white edge in place of the small blue emoji. It's bigger, reads on any album color and gives a little wiggle every few seconds.
- The selected tab's name has a soft dark shadow, so it stays readable on pale album colors.

## 1.67.1 — December 21, 2026

- **This Week: Skip goes to the next song.** The place in the list was only kept in memory, so after GriffTunes reloaded (as it does for every update) the song kept playing but the next one was #1 again. The place is now saved: a reload, a queued song or a trip to another station picks up where the list left off.
- **This Week: the box follows the song.** It only moved when the tab was redrawn; now it moves with every song change (on the couch remote too).
- **This Week: tapping a song always plays that song.** One played recently on the radio could be passed over for a later one.

## 1.67 — December 21, 2026

- **New screensaver: Record wall** (Settings → Screen → Screensaver). A realistic record store wall hung with Josh's saved albums, plus a few covers from what's coming up.
  - **The pull:** when a song starts, its sleeve lifts off the wall, the shop goes out of focus and the vinyl slides out and spins, with a label in the cover's colors. It goes back after 15 seconds and its spot stays lit. An album that isn't on the wall swaps in first.
  - **Tap a record** to pull it out, with Play album and Add to queue. Tapping anywhere else ends the screensaver as usual.
  - **Lights:** five spotlights flicker on at the start and take the current cover's colors, the same ones the Hue lights use (warm white for black-and-white covers).
  - **Mini player and lyrics** as on the other screensavers, plus a lyrics on/off button on the mini player (it's the same setting as "Show lyrics on the screensaver").
  - **Always moving:** a slow drift, a sleeve flipping to another album every 20–30 seconds, the lights down and up every 15 minutes, and the mini player shifting a few pixels.
  - Christmas, Yacht Mode and the 80s/90s videos still come first, and take over if they start while the wall is up. If the wall can't start, the fine art gallery shows.
  - If the Chromebox can't keep up while a record moves, the wall draws at a slightly lower resolution.
- Holding the logo for 3 seconds (back to normal) keeps the record wall if it's the chosen screensaver.
- Tested headless with a fake Spotify and stand-in covers. The frame rate on the Chromebox hasn't been measured.

## 1.66 — December 21, 2026

- **This Week has its album covers back.** The Dec 21 week was published without cover links, so every row showed a broken picture. All 25 covers are filled in, for the jukebox and GriffTunes Car.
- If a week ever arrives without covers again, the jukebox looks them up itself (Spotify's public embed info, no search), and shows a plain tile until then. The weekly job's instructions now include a check for missing covers.

## 1.65 — December 21, 2026 (GriffTunes Car; the jukebox stays on 1.62)

- **New GriffTunes Car icon:** a low sports car drawn in pink-to-cyan light on glossy black, under the striped GT. It replaces the kei truck. An iPhone keeps the icon it saved, so add GriffTunes Car to the Home Screen again to get it.

## 1.64 — December 21, 2026 (GriffTunes Car; the jukebox stays on 1.62)

- **"Open Spotify first" should come up less.** When Spotify's device list doesn't show this phone, GriffTunes Car now tries the phone it used last time and checks that the music really started before it asks. An iPhone doesn't let a web page start Spotify by itself, so the question still comes up when Spotify is fully closed.
- **No second "Open Spotify first" after opening Spotify.** Coming back, it keeps looking for the phone for about 6 seconds instead of asking again right away.
- Tested headless with a fake Spotify. Whether a sleeping Spotify answers has to be seen on the real phone.

## 1.63 — December 21, 2026 (GriffTunes Car; the jukebox stays on 1.62)

- **The Alpine is GriffTunes Car's radio.** The Radio tab's station tiles are replaced by the jukebox's Alpine 7280 faceplate, with all 18 stations on the same presets and bands (FM1–FM3).
- **Upright:** the logo, a wide green LCD, six big presets, SEEK down/up, BAND and the knob, stacked for a thumb. **Sideways** (rotation lock off), on the Radio tab only: the full faceplate over the whole screen.
- **The LCD** shows the band, frequency and station, then scrolls the song and artist. It goes dark ("PICK 1 TO 6") when the music isn't from the radio.
- **SEEK and DN/UP** only roll through the frequencies; the station you stop on starts after 1.5 seconds, so passing five stations doesn't send Spotify five lists. Leaving the tab or locking the phone first cancels it. Tapping a preset tunes right away, and a second tap while the first is still loading wins.
- **The knob** plays and pauses (an iPhone doesn't let GriffTunes set the volume). Sideways, ◀◀ / ▶▶ go back and skip, and ⏏ opens Now Playing.
- **Josh DJ and This Week** are two lit buttons below the faceplate and show on the LCD (87.7 and 88.1).
- Stations still hand Spotify 25 songs, so they keep playing with the phone locked. Guest phones and the couch remote keep the tuning dial.
- Tested headless at 390×844, 375×667, 844×390 and 667×375 with a fake Spotify. Not yet tried on a real iPhone.

## 1.62 — December 19, 2026

- **The Artists cover flow has every artist.** It used to show only the first 11 artists of the selected chip (so Pop 38 flipped through *NSYNC to Ed Sheeran and stopped). Now it holds all of them, in the same A–Z order as the grid below. Covers load only as they come within 7 of the center, so a long list (All) doesn't download every artist photo at once. Other tabs still show their first 11.
- Artist Shuffle now lands on the picked artist in place instead of swapping them into the 11 shown.

## 1.61.1 — December 18, 2026

- **New Releases no longer gets stuck on last week's list.** If Spotify said "slow down" (429) part-way through the Friday rebuild, the whole new list was thrown away and last week's stayed up; the jukebox then tried again every 15 minutes, spending the same searches each time. Now the new week's list is kept as long as the "everything new" part came back, marked partial, and topped up once more after 3 hours. While Spotify search is paused (search allowance used up), the Friday check waits without trying instead of retrying every 15 minutes.
- Opening New Releases while it's still showing last week's list now says why (search allowance used up / Spotify asked to slow down / still building), and the tab refreshes itself when a background rebuild finishes instead of waiting for you to reopen it.
- Tested headless with a fake Spotify: a 429 on the later pages keeps a partial list, a fully blocked build keeps last week's list and remembers why, a clean build saves a complete list. Not yet tried on the Chromebox.

## 1.61 — December 18, 2026

- **The couch remote updates itself.** A remote saved to a phone's Home Screen has no address bar, so there was no easy way to reload it after an update. Now the jukebox sends its version number along with everything else it tells the remote, and when the jukebox is newer, the remote shows "Updating the remote to 1.61…" and reloads (GriffTunes always loads the newest page from the network). It waits while the phone is locked or someone is typing in a box, and tries once per version per 30 minutes, so a slow GitHub Pages cache can't make it reload over and over. Phones still on 1.60.1 or older need one last manual refresh (close the app from the app switcher and reopen it) to pick this up.
- Tested: the version comparison (1.61 vs 1.60.1, 1.10 vs 1.9, same or older versions don't reload) and the once-per-version guard. Not yet tried on a real phone.

## 1.60.1 — December 18, 2026

- **Couch remote buttons, tidied.** With the new labels, seven buttons in a row wrapped awkwardly on a phone (Vinyl ended up alone on a second line). The owner's couch remote now has a big Play button on the left and the six labeled buttons in two rows of three beside it: Skip, Speaker, Radio on top; Josh DJ, Lyrics, Vinyl below. The new icons from 1.60 show there too. Tested headless at iPhone size; not yet tried on a real phone.

## 1.60 — December 18, 2026

- **Labels under the Now Playing buttons.** Skip, Speaker, Radio, Josh DJ, Lyrics and Vinyl now have small names under them, so nobody has to remember what each icon means. A label takes its button's color and brightens when the button is on (orange for Radio, blue for Josh DJ and so on). Also on the couch remote's owner controls.
- **Three clearer icons.** Josh DJ was a pair of headphones, which nobody in the basement wears; it's now a record with a fader. Lyrics is a speech bubble with lines of words instead of lines and a note. The turntable view (now labeled Vinyl) has a record with grooves and a tonearm on a pivot, so it no longer looks like a camera.
- Tested headless at 1920×1080 and 1440×820. Not yet tried on the Chromebox or the couch remote.

## 1.59 — December 17, 2026

- **Settings, reorganized.** The DJ Griff tab had grown to six features, so it's now three tabs: **DJ Griff** (on/off, Preview, personality, voice, the pause before he talks, how much louder he is, the glowing orb), **My Music** (Josh DJ and This Week) and **Hey DJ** (Ask DJ, spoken answers, the wake word and sensitivity). The full command list moved out of the tab into an **ⓘ Every command** pop-up.
- **New Connections tab.** Every key and sign-in in one place: Music source and Spotify Client ID / Connect, DJ Griff's voice and writing keys, the WiiM address, Firebase bucket and Trust/Check/Test buttons, and This Week's GitHub key and passphrase. Each shows ✓ or ⚠, and an orange dot on the tab means something isn't set up. Family members stay on Music.
- **Everything saves instantly.** The Save button and "Unsaved changes" are gone; a green ✓ Saved flashes by the title. Text and number boxes save when you leave them. Switching to Demo needs a second tap, since it reloads GriffTunes.
- **One-line help.** Every long note is now one short line, with the rest behind a tappable ⓘ.
- Removed the leftover Hi-fi meters switch (that look was dropped in 1.43.4) and the second About button on System. The side menu's buttons are a little shorter so ten tabs fit on the MacBook screen. Messages that pointed to old places (like "Settings → DJ Griff → Setup") now point to the new tabs, in the jukebox, GriffTunes Car and the About pages.
- No setting names changed, so backups, setup files and Car's Copy from the jukebox work as before. Tested headless at 1920×1080, 1440×820 and phone size: every tab, ⓘ, the command pop-up and instant saving. Not yet tried on the Chromebox.

## 1.58 — December 17, 2026

- **Artist shuffle on the jukebox.** The 🎲 Shuffle button on the Artists tab is now an on/off switch, like My Albums. While it's on, the cover flow spins to a random artist in whichever genre chip is selected (Most Played, Pop, Country, Hip Hop, Rock, Other or All), a "Now spinning" card flips through their top 10 hits and lands on one, and that plays. When Up Next runs dry it spins again, until Shuffle is tapped off. Picks are purely random (only the same artist or song twice in a row is avoided). Queued songs and countdowns still come first; the radio or Christmas Mode turns it off. It replaces the old one-artist spin (10 hits, then stop). The couch remote's Shuffle on Artists turns it on or off for the phone's genre chip. DJ Griff knows when a song came from artist shuffle.
- **Gentle on Spotify.** Each artist's top 10 costs one search (the artist page used 3) and is saved for 30 days (`art_hits`, up to 500 artists; an artist page opened in the last 30 days counts too). New lookups are spaced about a minute apart: between them it picks from artists already saved. If Spotify pushes back (429) it uses only saved artists for 30 minutes, then the artist's chart songs from the song library. Saved hits go to GriffTunes Car with the library sync.
- **GriffTunes Car: Shuffle on the Artists tab.** A 🎲 Shuffle button above the artists deals 25 songs up front, each a random pick from a different artist's top 10 in the selected genre (artists repeat only when the genre has fewer than 25), so it keeps playing with the phone locked. Hits come from what the jukebox has saved, then the phone's own saved lookups (30 days, `carHits`), then one quick search per missing artist (the first time only), then chart songs. If Spotify pushes back, the mix uses the artists it already knows.
- Tested headless with a fake Spotify: genre-only picks, 1 search per new artist then 0, throttle reuses saved artists, Car first shuffle 15 searches (5 already saved by the jukebox) and 0 the second time. Not yet tried on the Chromebox or a phone.

## 1.57.1 — December 17, 2026

- **New Releases dates fixed.** The "Out today / Out 3 days ago" label was written into each card when the list was built (Friday mornings) and then kept all week, so a Friday "Out today" still said that on Thursday. `nrFresh` now works the label out again from the release date each time the tab is shown. Albums Spotify dates only by year or month now say "Out 2025" / "Out Nov 2025" instead of a made-up day.

## 1.57 — December 16, 2026

- **DJ Griff's glowing orb.** Whenever DJ Griff talks (Josh DJ set intros, breaks between songs, Hey DJ / Ask DJ answers, roasts, Christmas, Fitz and Yacht Mode lines), a Spotify-DJ-style orb fades in over the Now Playing album art: three soft blobs in the cover's accent colors (red and green in Christmas Mode, sunset colors in Yacht Mode) that drift, stretch and brighten with his voice, with his words appearing under it as he says them. Over the screensaver, the Fitz screen or an open window it shows in the top-right corner instead.
- **It follows his real voice.** The WiiM plays the clip, so the browser can't listen to it. `djSpeech` now hands each clip to `vzKeep`, which decodes it silently (`OfflineAudioContext`, no sound from the Chromebox) and measures its loudness 50 times a second. `djPlayWiim` replays that curve from the moment the WiiM is told to play, shifted by **Settings → DJ Griff → Orb timing on the WiiM** (default 0.8 s); on this jukebox's own speaker (`djPlay`) it follows the audio's own clock. If a clip can't be measured, the orb moves in a talking rhythm for the clip's length instead.
- Settings → DJ Griff: **Show a glowing orb while DJ Griff talks** (on by default) and **Orb timing on the WiiM**. **▶ Preview DJ Griff** and the WiiM test show the orb in the top corner, so the timing can be tuned with Settings open.
- One canvas, drawn only while he talks (a few gradients and 3 paths per frame), at up to 1.5× pixel density to stay light on the Chromebox.

## 1.56.1 — December 15, 2026

- **This Week: a remade week gets a fresh Spotify playlist.** A week file with `"redo": 2` (or higher) is built again as its own playlist, so a week Claude picks again midweek shows up in Spotify too. Ratings already given stay, since they're kept per song.
- The week of Dec 14 was picked again with the lifetime-history checks (`weekly/2026-12-14.json`, "Take 2").

## 1.56 — December 15, 2026

- **Josh DJ knows your whole Spotify history.** Spotify's “extended streaming history” export is packed by `scripts/history_pack.py` into `weekly/history.enc`, gzipped and sealed with the This Week passphrase (AES-256-GCM, like `josh.enc`); only music is kept, with no IP addresses, countries or devices. The jukebox downloads it once a day if it changed, opens it with the passphrase and keeps it in IndexedDB. Josh DJ then:
  - scores every song by its lifetime plays and skips; songs that are nearly always skipped leave the DJ unless they're Liked
  - adds old favorites that aren't in the Spotify library (up to 2,500), with the song library's art and chart years where it has them
  - counts every artist played a lot over the years (recent years count more) for Spotlights and new-to-you picks
  - **Flashback: <year>** sets: what was played most in a past year. “Hey DJ, play my 2015” / “flashback to 2016” / “2014 throwback” steers the next two sets there
  - **Back in Rotation** includes lifetime favorites not played in four months
  - “New to you” songs are never ones already played through, and a “New Obsession” isn't new if the artist was played a lot in earlier years
  - Settings → Josh DJ says what span of history it knows (or why it can't open it)
- The weekly picks read it too (`scripts/history_lookup.py summary` and `check`): an artist with 3+ lifetime plays is never called new, and a song already played through is never picked. `weekly/AGENT.md` updated.
- GriffTunes Car 1.56: gets the history-sharpened DJ profile with **Copy from the jukebox** (the best 5,500 songs). Songs without cover art fetch it when they play.

## 1.55.1 — December 11, 2026

- **My Albums: *NSYNC files under N.** The A–Z sort and letter buttons now skip leading symbols in an artist's name (like the "*" in *NSYNC), on the jukebox and in GriffTunes Car. Names that are all symbols still go under #.
- GriffTunes Car 1.55.1.

## 1.55 — December 7, 2026

- **Christian Hits radio has songs everywhere now.** Its artists almost never made the Hot 100, so GriffTunes Car had nothing to play until the jukebox had tuned the station in and the phone had copied from it. New `christian-hits.json`: 88 songs by 26 of the station's artists (MercyMe, Lauren Daigle, Casting Crowns, Zach Williams, Phil Wickham, for KING & COUNTRY, Hillsong, Elevation, Bethel, Third Day, Big Daddy Weave, Brandon Lake, CAIN and more), with exact Spotify ids looked up by hand with Claude's Spotify connector (no GriffTunes Spotify search). The car plays from it straight away; the jukebox mixes up to 12 of them into each refill on top of its own lookups. Artists the connector can't see (TobyMac, Chris Tomlin, Crowder, Jeremy Camp, Kari Jobe and others) still come from the jukebox's lookups and Copy from the jukebox. Kept offline by `sw.js` like the other chart files.
- GriffTunes Car 1.55.

## 1.54 — December 7, 2026

- **⭐ More from this artist.** Next to 👍 / 👎 in the This Week tab, in Now Playing, and in GriffTunes Car's Now Playing (also "Hey DJ, more from this artist" / "I like this artist", and the couch remote). It marks the artist as wanted however their songs are rated: a 👎 on a song you don't like doesn't count against an artist you do. Tap again to undo. Kept in `wk_art` (Car: `car.wkArts`, handed over at Copy from the jukebox); sent to Claude in `weekly/josh.enc` as `wantedArtists`, and `weekly/AGENT.md` has the weekly task keep them eligible and include 1–3 songs a week by them or their closest neighbors. The Josh DJ treats them as favorites too (artist weight at least 0.8, so they get spotlights).

## 1.53.1 — December 6, 2026

- **This Week follows what you've been listening to.** The taste summary the jukebox sends Claude (`weekly/josh.enc`) now has a `thisWeek` section: the songs and artists played in the last 7 days anywhere (jukebox plays, plus the phone, car and Spotify app through the 2-hour recently-played checks), with play counts. `weekly/AGENT.md` tells the weekly task to make about 6–8 of the 25 picks close neighbors of this week's artists and to lean the week the same way. `mostPlayedOnJukebox` is renamed `mostPlayed` (it always counted plays from everywhere).

## 1.53 — December 6, 2026

- **🆕 This Week: Claude's weekly playlist of new-to-you songs, with 👍 / 👎.** Every Sunday night a Claude scheduled task (Anthropic's cloud, no Mac needed) picks 25 songs, about 18 by artists Josh has never played and 7 lesser-known songs by artists he likes, finds each with the Spotify connector (exact ids, no GriffTunes Spotify search), and commits them as `weekly/YYYY-MM-DD.json` + `weekly/latest.json` (see `weekly/AGENT.md`). The files hold songs and music-only "why" lines, nothing about Josh.
  - **Jukebox:** a **🆕 This Week** tab lists the songs (NEW ARTIST tags, the why, 👍 / 👎 on each row) with **▶ Play this week** (station `weekly`, free, in order; 👎 songs are skipped; when the list runs out the Josh DJ takes over). Each week also becomes a private Spotify playlist, "GriffTunes Weekly · Dec 7" (`POST /me/playlists` + `/playlists/{id}/items`, once per week).
  - **Ratings:** 👍 saves the song to Liked Songs (`PUT /me/library`); 👎 adds it to the private "GriffTunes Thumbs Down" playlist, drops it from what's coming up, skips it if it's playing, and retires it from the Josh DJ. Rate from the tab, from Now Playing (👍 / 👎 next to NOW PLAYING on This Week songs), by voice ("Hey DJ, thumbs up / thumbs down / I don't like this song", any song) or the couch remote. Needs one Spotify re-sign-in for the new permissions (`user-library-modify`, `playlist-modify-private`); until then ratings are kept and sent later.
  - **What Claude learns from:** its Spotify connector can't read playlists, so the jukebox sends it `weekly/josh.enc`: the ratings plus a taste summary (top artists, every artist you know, decades and genres, hooked-on artists, most played, DJ skips), **encrypted** with a passphrase (AES-256-GCM, PBKDF2 200k; `scripts/weekly_crypt.py` opens it). It's committed with a GitHub key that lives on the jukebox only, 10 minutes after the last rating (at most hourly) and every Sunday afternoon. Settings → DJ Griff → 🆕 This Week has the GitHub key, the passphrase (both kept out of backups), the status and **Send ratings to Claude now**.
  - **Hey DJ:** "play this week's playlist" / "play my weekly" (`wkplay`), "thumbs up" / "I like this song" (`wkup`), "thumbs down" / "I don't like this song" / "never play this again" (`wkdown`).
- **GriffTunes Car 1.53:** a **This Week** tile in the Radio tab plays the week (tags "This Week · new artist"), and Now Playing has big 👍 / 👎 buttons for any song, using the phone's own Spotify sign-in (sign in again once). Car ratings reach Claude through the jukebox at Copy from the jukebox.
- The first week (Dec 7) was picked by hand in the same way as a test run.

## 1.52.3 — December 6, 2026

- **Fixed: the overnight song finder hadn't been running.** With the WiiM picked as the speaker, GriffTunes checked it with Spotify every 30 seconds around the clock, even with nothing playing: about 120 Spotify requests an hour. The finder (gentle on purpose) won't start once there have been 60 Spotify requests in the past hour, so it never got a turn, and Country Gold's "left to find" stopped moving. Now the speaker check is every 5 minutes with nothing on and every 2 minutes while paused (still every 30 s mid-song, every 3 s near a song's end). Overnight that's ~12 requests an hour, leaving the finder room for its 150 songs a night. It's also gentler on Spotify all day.
- Settings → Song library now says why when a night went by with nothing looked up (music was playing, songs in Up Next, Spotify's search allowance used up, a slow-down, or the hour's request budget).

## 1.52.2 — December 6, 2026

- **Josh DJ: DJ Griff introduces a set even when you skip into it.** Like all of DJ Griff's talk, set intros only happened when the previous song ended on its own, so skipping through a set (easy to do while trying the DJ out) meant the next set started in silence. Now a set's first song always gets its intro, however it's reached. His every-few-songs talk outside the DJ still waits for a song to end on its own.

## 1.52.1 — December 6, 2026

- **Josh DJ: DJ Griff says why when he can't introduce a set.** Once per set, a note explains it: no voice key, the music is playing on a speaker he can't talk through (he talks only through the WiiM, or the Chromebox itself), or the error when getting his line ready failed. Before, a set started silently with no clue. His intro also gets 15 s to get ready instead of 12.

## 1.52 — December 5, 2026

- **Josh DJ picks up new listening habits.** Start listening to a new artist and the DJ notices within a couple of hours:
  - **Every song you play is kept whole** (IndexedDB `grifftunes-dj` → `seen`, the 1,500 most recent, with play times): songs played on the jukebox right away, and songs Spotify saw you play on your phone or in the car at each 2-hour check. Before, only Spotify's last 50 plays at the daily refresh made it in, so a song played in the morning could be gone by night. These join the DJ's songs immediately, between daily refreshes.
  - **Hooked on:** an artist with 3+ plays in the last 7 days. Their songs come back after 6 hours instead of the usual 2 days and score higher, so they show up in On Repeat, their spotlight and sets of their style.
  - **New Obsession: [artist]** — when a hooked-on artist is new to you (hardly in your profile, few plays before this week), the DJ gives them their own set, usually as the next set (65%) and then again after about 8 other sets while you're still hooked.
  - **Their newest two albums** (or singles) are fetched for a new obsession, so the set has songs you haven't played yet: about 4 requests per artist (artist's albums, then each album; never search), at most two artists per 30-minute check and once a week per artist (`hotx`).
  - Settings → DJ Griff → Josh DJ lists who you're hooked on lately ("(new)" for new obsessions). GriffTunes Car gets the same songs and hooked-on artists with Copy from the jukebox.

## 1.51.1 — December 5, 2026

- Fixed: 1.51 left the jukebox blank (no tabs or albums) when nothing was playing at startup. The new Now Playing badge for DJ sets read the current song before checking there was one, which stopped GriffTunes from finishing loading.

## 1.51 — December 5, 2026

- **🎧 Josh DJ: your own DJ, like the one in Spotify.** A new 🎧 button next to the radio button (also on the couch remote) plays your music in sets of about 7 songs on a theme: "90s Country", "On Repeat", "Spotlight: Snoop Dogg", "Back in Rotation", "Back to '94", "Deep Cuts". **DJ Griff introduces every set** and stays quiet in between (Settings → DJ Griff → Josh DJ → "DJ Griff introduces each Josh DJ set", on by default; it works whether or not his every-few-songs talk is on). 🎧 again starts a new set. The LCD, the Now Playing badge and the turntable show the set's name.
  - **The Josh profile** (`djxBuild`): Liked Songs (up to 3,000), saved albums with their songs, his own playlists (up to 40, 200 songs each, Christmas ones left out), top tracks and artists for all three time ranges, followed artists. Each song gets a score; years come from the chart data when the song is in the song library (exact, by Spotify id), else from the album unless it's a compilation or remaster. Genres are the Artists tab's. Kept in IndexedDB `grifftunes-dj`. **No Spotify search, ever.** The first time it takes a quick look (~11 requests, 0.3 s apart); then a full look once a day (`djxTick`, every 30 min checks), 2.5 s between requests. Settings shows what it knows and has **Refresh what the DJ knows**.
  - **History** (`dj_hist`, in the backup): every song the jukebox plays, and skips from the skip button, the couch remote and "Hey DJ, skip" when the song is less than half over (double during a DJ set). With the new `user-read-recently-played` permission (sign in to Spotify again once), what Spotify saw Josh play anywhere is added every 2 hours, without double-counting the jukebox's own plays.
  - **New music:** about 15% (Settings: 10–30%, carried from set to set): chart hits from the song library and the genre stations' songs by artists and styles he likes, not in his library. Placed mid-set; DJ Griff is told which ones are new.
  - **The planner** is `dj.js` (`GTDJ.prep` / `GTDJ.plan`), shared with GriffTunes Car: themes by decade + genre, year, artist spotlight, on repeat, back in rotation, deep cuts; a song played in the last 2 days waits; the last 300 planned songs aren't planned again; 2+ skips (and skipped at least half the times played) retire a song; the same kind of set rarely comes back to back; one artist never twice in a row.
  - The DJ is the radio station `dj` (`DJ_ST`, FM 87.7, not on the dial): queued songs still play first, and the next set is planned when two songs of the current one are left. 📻 while the DJ is on opens the Alpine radio to switch stations.
- **Hey DJ:** "play my DJ" / "DJ mode" / "be my DJ" (`djon`), "switch it up" / "next set" (`djnext`), "more country" / "more hip hop" / "something newer" / "older stuff" (`djmore`, steers the next 3 sets). Added to Settings → What "Hey DJ" knows.
- **GriffTunes Car 1.51: Josh DJ tile** at the top of the Radio tab. It plans 8 sets (~55 songs, ~3½ hours) from the profile the jukebox sends with Copy from the jukebox (`carSetup` now includes `dj`), and hands them to Spotify as one list, so it plays with the phone locked. Coming up shows "DJ · 90s Country", "· new to you". No DJ Griff voice in the car. `dj.js` is cached by the service worker for offline use. Now Playing also keeps a station song's tag when Spotify reports it back.
- Made-to-order stations stop asking for artists' top tracks once Spotify refuses (the endpoint was removed for new apps in February 2026); they use the song library alone for 30 days before trying again.
- The seven round buttons under Now Playing are a little smaller, so 🎧 fits on the same row.

## 1.50.1 — December 4, 2026

- **New Releases is in release-date order within each group.** "For you" picks still come first, then everything else, newest first in both. Before, "For you" albums carried over from earlier weekly builds were tacked onto the end of the "For you" group instead of sorted in. The list already saved on the jukebox is re-sorted when the tab opens, so there's no need to wait for Friday's rebuild.

## 1.50 — December 2, 2026

- **My Albums is sorted by artist, A–Z,** on the jukebox and in GriffTunes Car, instead of the order the albums were saved to Spotify. A leading "The" is ignored (The Highwaymen files under H), and an artist's newest album comes first. The jukebox's cover flow shows the first 11 alphabetically.
- **A–Z letter strip** on My Albums (when there are more than 20 albums): tap a letter to jump the shelf (jukebox) or the grid (car) to the first artist starting with it. Letters with no artists are dimmed.
- **Jukebox Shuffle mode now picks from every saved album.** Before, it only ever landed on the 11 albums in the cover flow (the 11 most recently saved). An album outside the cover flow is swapped into it for the spin.
- Album items now keep their release date (`date`). GriffTunes Car reloads its saved-album list once to pick it up.

## 1.49.2 — December 1, 2026

- The overnight song finder (and **Find songs now while idle**) no longer skips nights when Christmas Mode is on. It still waits until nothing is playing, nothing is in Up Next and no countdown is running.

## 1.49.1 — November 28, 2026

- GriffTunes Car's Artists tab uses the genre picks made on the jukebox (an artist page's genre menu, `art_grp`), which now come over with the library copy. Artists Josh moved out of Other on the jukebox land in the same chip in the car.

## 1.49 — November 28, 2026

- **GriffTunes Car: Artists tab**, like the jukebox's: your most played artists, then the ones you follow, under the chips Most played / Pop / Country / Hip Hop / Rock / Other (`artist-genres.json`). The list is cached a day; Settings → Reload refreshes it.
  - An artist's page has **▶ Play the hits** and **🎲 Shuffle the hits**, your saved albums by them, their albums (newest first, with Deluxe/Remaster copies folded together; tap one to open and play it) and the hits list (tap a song to play from there).
  - **No Spotify search for the hits:** first the Greatest Hits the jukebox has looked up for that artist (the jukebox now sends them in `carSetup` from its saved lists), then the artist's songs in the song library, biggest Hot 100 hits first. An artist with no saved hits on the jukebox and no chart songs shows just their albums, with a tip to open them on the jukebox once and copy again.
  - Uses the top/followed-artists permission from the 1.48.1 sign-in.

## 1.48.1 — November 28, 2026

- **GriffTunes Car has all 16 of the jukebox's radio stations** (same names and FM numbers), still with no Spotify search:
  - **My Library:** 25 random Liked Songs.
  - **My Artists:** songs by your Spotify top and followed artists, from your saved albums and the song library. It needs Spotify's top/followed-artists permission; the 1.48 sign-in prompt now asks for it too, so one new sign-in covers Playlists and My Artists.
  - **Decades:** 60s through Today, as before.
  - **Genre stations** (Country, Classic Rock, Yacht Rock, Rock, Pop, Hip-Hop, R&B, Alternative, Dance, Christian Hits): the songs the jukebox has found for each station's artists, plus library hits by those artists (Country also gets the Country Gold #1s). The jukebox now sends its per-artist station songs (`gt_radio_art`) with the song library in `carSetup`, so a station the jukebox has played has the same songs in the car. A station the jukebox has never played may be thin, or empty if its artists rarely made the Hot 100 (Christian Hits): play it on the jukebox, then **Settings → Copy from the jukebox now** on the phone at home.

## 1.48 — November 28, 2026

- **GriffTunes Car: Playlists tab** (next to My Albums), with **Liked Songs** first and then your own and shared playlists. Like the jukebox, it leaves out other people's playlists, because Spotify won't let personal apps open them.
  - A playlist's page lists its songs. **▶ Play in order** and tapping a song play the playlist itself in Spotify, from that song, at any length. **🎲 Shuffle** has GriffTunes deal up to 200 of its songs in a random order (so the coming-up list shows what's next).
  - Liked Songs plays as a list of up to 200 songs (up to 500 are loaded).
  - The playlist list is cached for a day; **Settings → Reload my albums and playlists** refreshes it.
  - Needs Spotify's playlist permission, which the first sign-in didn't ask for. The Playlists tab shows **Sign in to Spotify again** once; no QR code or re-adding.
- Lists other than playlists now hand Spotify up to 200 songs starting from the song you picked.

## 1.47.7 — November 28, 2026

- The GriffTunes Car icon no longer has the three yellow speed lines behind the truck.

## 1.47.6 — November 28, 2026

- The GriffTunes Car icon's kei truck was redrawn from Josh's photo of a 1990s kei truck. It now faces left with a blunt cab-over front, a raked windshield, a big door window, the tall rack post behind the cab, a long flat bed at door-handle height, a small front wheel under the door, and the rear wheel under the bed with some overhang.

## 1.47.5 — November 28, 2026

- The GriffTunes Car icon's car is now a neon kei truck: a boxy cab-over cab, a short flatbed with low rails and a headache rack, and small wheels.

## 1.47.4 — November 28, 2026

- GriffTunes Car has its own icon: the neon GT on the brick wall, with an amber neon car driving over a dashed pink road line (`car-touch-icon.png` 180 px, `car-icon-512.png`; the source is `scripts/car-icon.svg.html`). iPhone only picks up a new icon when the app is added to the Home Screen again.

## 1.47.3 — November 28, 2026

- The Couch Remote (and guests' phones) update themselves too. When the remote opens or comes back to the screen (at most every 5 minutes), it fetches the newest GriffTunes page, skipping the copy the phone saved. If the version changed, it shows "Updating the Couch Remote…" and reloads; the link to the jukebox reconnects by itself.

## 1.47.2 — November 28, 2026

- GriffTunes Car updates itself. A home-screen app has no reload button, and GitHub Pages lets the phone keep an old copy of the page for up to 10 minutes. Now, when GriffTunes Car opens or comes back to the screen (at most once a minute), it fetches the newest `car.html`, skipping the saved copy. If the version changed, it shows "Updating GriffTunes Car…" and reloads. Settings also has a **Check for updates** button.

## 1.47.1 — November 28, 2026

- GriffTunes Car: the My Albums grid fits the phone again. Long album names were stretching the three columns far wider than the screen, which pushed the cover flow and the grid off the edges.

## 1.47 — November 28, 2026

- **GriffTunes Car** (`car.html`): GriffTunes on Josh's iPhone in the car, with its own home-screen icon. GriffTunes picks the songs and the Spotify app on the phone plays them, so the sound goes to the car over Bluetooth like any Spotify music.
  - **Keeps playing when the phone is locked:** every pick hands Spotify a whole list at once (25 shuffled songs, a whole album, or a countdown in order), so the music keeps going with the screen off, in Maps, or with the steering-wheel buttons. Starting something new replaces the list. GriffTunes turns Spotify's own Shuffle and Repeat off when it starts a list.
  - **Tabs like the jukebox:**
    - **My Albums:** a cover flow, all albums in a grid, and an album page (play the album or start from any song). **🎲 Shuffle my albums** runs a quick (about 3 s) title-card pick, then plays 25 songs, each from a different album, with no repeats until most songs have played.
    - **Countdown:** Hot 100 (by year), Country, Dance, and Christmas (November to January 10), with covers and ▲▼/NEW badges. Count down from the bottom or from any song.
    - **Grad Year:** a class-year picker and the 40-song senior-year countdown.
    - **Radio:** the six decade stations, 25 songs per tap, skipping the last 300 that station played.
  - **Mini player and Now Playing:** play/pause, next and previous, plus the coming-up list from the list GriffTunes handed Spotify (read from Spotify every 5 s while the app is open).
  - **Setup:** the jukebox's couch-remote QR screen has a new **🚗 GriffTunes Car** button with its own code (`car.html?remote=…&owner=…`, the same private owner code). On first open at home, the phone asks the jukebox (new owner-only `carSetup` message) for the Spotify Client ID and the songs the jukebox has found that aren't in the public `song-library.json`. It keeps them in IndexedDB and refreshes them once a day when the jukebox can be reached. Then you sign in to Spotify on the phone (PKCE). The sign-in returns to the jukebox's own address, which Spotify already allows, with `state=car`, and index.html sends it straight on to car.html, so nothing changes in the Spotify developer dashboard.
  - **Spotify-friendly:** no Spotify search ever; chart songs the library hasn't found are skipped and shown dimmed. My Albums is one request per 50 albums (song lists come with them, cached a day). Covers for chart songs come from Spotify's public embed info, which isn't counted against the quota.
  - **One account, one place:** if Spotify is playing somewhere else (the basement), it asks before starting in the car. The jukebox already steps aside when its music moves to another device.
  - If the Spotify app isn't open, GriffTunes Car asks you to open it and starts the music when you come back.
- The service worker keeps car.html's offline copy separate from the jukebox page's.

## 1.46 — November 28, 2026

- **Shuffle mode on My Albums.** Shuffle on My Albums is now a switch (it glows and reads **Shuffle ON**). Each pick is a little show: the carousel spins and lands on a random album, the album's songs come up on a jukebox title card (red-and-cream title strips numbered A1, A2…, chasing marquee bulbs, a spinning record peeking out behind the cover), a lit cursor hops between the songs, slows down and clicks onto one, which gets a NOW PLAYING stamp and confetti, and it plays. When the song ends, it all runs again. About 7–8 seconds from spin to music (about 5 when you're on another tab, where only the title card shows).
  - Queued songs, paid picks and countdowns play first; shuffle picks again once Up Next is empty.
  - Skip runs a fresh shuffle; tapping the title card (or Skip during the show) jumps straight to the pick.
  - No song repeats until every album has had its turn (songs already played show greyed out with "✓ played"), and an album waits for 5 others before it can come back.
  - The screensaver closes for each pick, and comes back on its usual timer.
  - Tap Shuffle again to stop. Starting the radio or Christmas Mode ends shuffle mode; playing a song yourself during the show stops that show.
  - The Couch Remote's Shuffle button on My Albums turns shuffle mode on or off on the big screen.
  - Album song lists are saved on the jukebox (the saved-lists cap went from 60 to 140), so an album only asks Spotify once, and shuffle mode never uses Spotify search.
- The other tabs' Shuffle (My Playlists, Artists, Christmas) works as before.

## 1.45.3 — November 24, 2026

- **The Fitz bell and DJ Griff no longer go silent without saying why.** Both play through the WiiM over Wi-Fi, because the Chromebox has no speakers. When GriffTunes couldn't reach the WiiM, the bell quietly played on the Chromebox (so nobody heard it) and DJ Griff's spoken lines were dropped, with only a note in the developer console. The usual cause is Chrome forgetting the "Proceed" on the WiiM's certificate warning after about a week. Now:
  - A warning says what happened and how to fix it (Settings → DJ Griff → **Trust the WiiM** → Advanced → Proceed).
  - The jukebox checks the WiiM 25 seconds after it starts and every 20 minutes, and warns after two misses in a row, so a lost WiiM shows up before a party instead of during one.
  - Opening the Fitz memorial checks the WiiM right away, before anyone rings the bell.
  - When DJ Griff has something to say but the music is on a speaker that isn't the WiiM (a Google Home speaker group, a phone), a warning says he only talks when the music is on the WiiM (at most every 10 minutes).
  - Other voice problems (Text-to-Speech too slow or refusing the key) show a warning too.
- **The bell rings on the WiiM whenever one is set up**, even when the music is playing on a speaker group, instead of on the Chromebox.

## 1.45.2 — November 22, 2026

- More room between the Countdown tab's chart buttons (Hot 100, Country, Dance, Christmas), on the jukebox and the Couch Remote: each button is as wide as its name with space around it, and "Hot 100" no longer wraps onto two lines.

## 1.45.1 — November 22, 2026

- **The Dance Countdown loads again.** On the jukebox it said "Spotify blocks personal apps from opening this one": Spotify refuses to let developer apps like GriffTunes read playlists that belong to other people. Now a daily GitHub job (`.github/workflows/update-dance.yml`, `scripts/update_dance.py`) reads the playlist's public page (no sign-in, nothing tied to Josh's Spotify account) and saves `dance-top25.json` with the 25 songs and their covers. The jukebox and phones just load that file, so the Dance Countdown makes no Spotify requests at all.
- When the playlist's description has no date, the chart week is the Saturday on or before the day the list changed (Billboard's chart dates are Saturdays).

## 1.45 — November 22, 2026

- **Dance Countdown.** The Countdown tab has a new **Dance** button next to Hot 100 and Country: this week's Billboard Hot Dance/Electronic Songs Top 25, counted down from #25 to #1, with album covers, ▲▼/NEW badges against last week, a pop-up card per song ("Up 2 from #5") and DJ Griff introducing it as the dance countdown.
- Where it comes from: a fan-made Spotify playlist that copies the Billboard chart each week ("Billboard Hot Dance/Electronic/EDM Songs Top 25 Weekly", id `3X8oqr3qpVuTkreQwa0DAO`). The playlist's description carries the chart date. It's one playlist read with no searches, at most every 12 hours (and only if the playlist changed), so it doesn't touch the search quota. The last good copy is kept (`jbx.dance`, left out of backups) and used if Spotify can't be reached.
- If the playlist's owner stops updating it, the heading says "not updated lately" once the chart date is two weeks old.
- The Couch Remote gets the Dance list from the jukebox and can start it or jump to a song.
- Fixed: the Hot 100 button stayed lit while the Christmas chart was showing.

## 1.44.5 — November 21, 2026

- **The "phones connected" count no longer grows forever.** A phone that locks, reloads or leaves usually never tells the jukebox it's gone, so every reload of the Couch Remote was counted as one more phone (12 on Nov 21). Phones now send a heartbeat every 10 seconds while GriffTunes is open on them, and the jukebox drops a link that's been silent for 45 seconds. A phone that comes back reconnects by itself. (A phone still on an older GriffTunes page sends no heartbeat, so it gets 30 minutes instead; reloading it brings the new page.)

## 1.44.4 — November 21, 2026

- **Christmas lights change more through each song** (still red and green only, lights on Auto). Every 8–10 seconds one bulb slowly fades (10 s) to another Christmas color, instead of every 30 seconds. About once a minute every bulb swaps together, reds to green and greens to red. Every 4–7 seconds a bulb that isn't mid-fade gives a gentle twinkle (a quick dip to half brightness and back), and a bulb is never twinkled in the middle of a color fade.

## 1.44.3 — November 21, 2026

- **Couch Remote scrolling no longer gets stuck.** On phones the Countdown and Grad Year lists were their own little scrolling boxes inside the page, almost a full screen tall. iPhones lock a swipe onto whichever box it starts in, so once the list filled the screen you couldn't swipe back up to the controls. The lists are now part of the page, and the page is the only thing that scrolls (tapping the clock at the top of an iPhone also jumps back to the top now).

## 1.44.2 — November 21, 2026

- **Album covers on the Couch Remote's Countdown and Grad Year lists.** They only ever loaded on the jukebox itself. The remote now fills them in the same way: from the shared song library, and from Spotify's public embed info (no Spotify quota used) for the rows you scroll to, a few at a time. Covers are kept on the phone after the first look, so they show right away next time.

## 1.44.1 — November 21, 2026

- The Couch Remote's Modes button now says "Modes" (it was icon-only on phones, so with just Christmas available it looked like the old Christmas tree button).

## 1.44 — November 20, 2026

- **The Couch Remote has the full Modes list.** Its Modes button now drops down Christmas, Fitz, Yacht and ATW, just like the jukebox. Tapping one starts it on the jukebox; tapping Christmas, Fitz or Yacht again turns it off. ATW asks "Play?" first (tap again within 4 seconds), and is ended by skipping the song. The running mode lights up and its icon shows on the Modes button, and it follows the jukebox within a couple of seconds, however the mode was started.
- Owner-only: guests' phones still see only Christmas (unchanged). Modes turned off in the jukebox's Settings don't show on the remote.

## 1.43.4 — November 20, 2026

- **The full-screen turntable is back to the plain title and artist** (as before 1.42): no faceplate box and no VU meters or LED ladders. The hi-fi meters are now off by default, and this update turns them off on the jukebox once. They can still be turned back on in Settings → Screen → "Hi-fi meters on the full-screen turntable". Long titles still scroll (1.43.3).

## 1.43.3 — November 20, 2026

- **Long song titles scroll on the full-screen turntable.** When a title doesn't fit (in the hi-fi faceplate or the plain caption), it holds for a moment, then glides left like a marquee and loops seamlessly with a dot between repeats, with a soft fade at the right edge. Titles that fit stay still. No scrolling with reduced motion (it keeps the "…").

## 1.43.2 — November 20, 2026

- **Hey DJ no longer plays songs nobody asked for.** It had woken up twice on room noise with nobody talking, and Gemini then "heard" a request in the silence ("play the song about Barbie") and played Barbie Girl. Three fixes:
  - **Voice check:** after the wake word, the 5-second recording is checked for someone actually talking (loudness that rises well above the room's hum for at least a quarter second). If there's no voice, it isn't sent to Gemini at all; the DJ window just says no request was heard.
  - **Stricter wake-up:** the wake word now has to stay over the line for 3 frames in a row (about a quarter second) instead of 2.
  - **Stricter Gemini:** it's told to answer only when it clearly hears a person asking, and never to guess a song from silence or noise. A request with nothing in "heard" is treated as no request.
- Settings → Hey DJ's recent wake-ups list shows "no voice, skipped" for the ones the voice check stopped.

## 1.43.1 — November 18, 2026

- The Modes button just says "Modes" now; the Christmas countdown only shows inside the drop-down list.

## 1.43 — November 18, 2026

- **Roomier top bar.** The Christmas, Fitz, Yacht and ATW buttons now live behind one **Modes** button, so the search bar has room again (it had been squeezed down to just the magnifying glass on the 24" screen). Tap Modes to drop down the list; tapping a mode starts it and closes the list. The scarf still asks "Play?" first, and the list stays open for that second tap.
- The Modes button shows the running mode's icon and colors (red-green for Christmas, sunset for Yacht, red for All Too Well), and a small "37d" Christmas countdown when no mode is on. The list closes on a tap anywhere else, after 10 seconds idle, or with the hidden logo-hold reset.
- Search now keeps at least 220 px, whatever else is in the bar.
- The Settings toggles that hide a mode's button still work; Modes disappears if every mode button is hidden.

## 1.42 — November 18, 2026

- **Hi-fi meter bridge on the full-screen turntable.** The song title in the top-left corner now sits in a receiver-style faceplate (brushed-aluminum bezel, black glass) with two backlit analog VU meters (left and right) and two 20-segment LED level ladders with peak-hold dots. The needles swing with a little spring overshoot, and every 7–18 seconds a big moment slams them into the red, lights the PEAK lamps and throws a burst of sparks. When the music pauses or stops, the needles fall to rest and the backlights dim.
- Like the Now Playing bars, it's simulated (the music plays on the WiiM, so the page never hears it), with left and right a little out of step so it reads as stereo.
- **Follows the modes:** the meter faces and LEDs take the current accent colors; Yacht Mode gets a brass bezel and warm cream meter faces, placed inside the teak frame below the flags; Christmas Mode gets red-and-green faces and a red glow.
- Sized to stay clear of the album-art label on the record; the sing-along lyrics now start just below the faceplate.
- One small canvas (`#dkHifi`, `hifiFrame()`), drawn only while the turntable is open and the tab is visible. Turn it off in Settings → Screen → "Hi-fi meters on the full-screen turntable" (`S.dkHifi`, on by default). Sparks are skipped with reduced motion.

## 1.41.3 — November 18, 2026

- **The overnight song finder now re-checks the songs 1.41.1 and 1.41.2 flagged** (titles with parentheses that were saved as "not on Spotify", and the 67 cleared wrong matches), so they're fixed without waiting for a countdown to reach them. Same gentle pace as always: 1–6 AM while the jukebox is idle, one song a minute, at most 60 Spotify requests an hour, and it stops for the night at any slow-down. Each song gets one more look (`libRedo()`).

## 1.41.2 — November 18, 2026

- **The song finder no longer picks covers, karaoke or tribute versions**, and only settles for a live recording when no studio version turns up (unless the chart title itself says live, karaoke, etc.). It also matches chart titles ending in "Part 1" to Spotify's plain or "Pt. 1" names, so the S.O.S. Band's "Take Your Time (Do It Right) Part 1" finds the studio single instead of a live all-star album.
- **67 wrong songs cleared from the shared song library** (`song-library.json`, listed under `fixed` so they replace each jukebox's own copy): Taylor Swift's "I Can See You" (it was a piano cover), the S.O.S. Band one above, karaoke tracks credited to the original artist (Steve Miller Band, Ke$ha, The O'Jays, Vanilla Fudge and others), five Garth Brooks songs that were a tribute act, and live versions of studio hits (four Ariana Grande songs from a live album, Ray Charles, Springsteen, UB40 and others). Hits that really were live recordings or instrumentals stay as they are (Wings' "Maybe I'm Amazed", Johnny Rivers' "Memphis", "Fingertips", Elvis's "Steamroller Blues", Sarah McLachlan's "I Will Remember You", "Apache" and so on). Each cleared song is looked up again, once, the next time a countdown reaches it; the overnight finder doesn't sweep them up in bulk.

## 1.41.1 — November 18, 2026

- **Fix: songs whose titles start with a parenthesis showed "not on Spotify".** The song finder searched without the parenthetical ("I'm Outta Here!") and then insisted Spotify's name match that exactly, but Spotify keeps it ("(If You're Not In It For Love) I'm Outta Here!"), so the right track was found and thrown away. It now also compares names with the parentheses removed on both sides. Affected: Shania Twain's "(If You're Not in It for Love) I'm Outta Here!" (1996), Trace Adkins' "(This Ain't) No Thinkin' Thing", Ronnie Milsap's "(I'm a) Stand by My Woman Man" and Charley Pride's "(I'm So) Afraid of Losing You Again". Misses saved before this fix for titles with parentheses get one more lookup the next time they come up (one search each, no bulk lookups).

## 1.41 — November 18, 2026

- **Offsite backup.** Settings → System → Offsite backup → **Save backup** downloads one file (`grifftunes-backup-YYYY-MM-DD.json`) with the settings, genre picks, lists, Up Next, credits and every song the library has found on Spotify. It holds **no keys or sign-ins**: the Gemini keys, owner key, Spotify sign-ins, family members' sign-ins, Couch Remote link, Hue bridge username and Spotify Client ID are all left out, so it's safe to keep in Google Drive or on a USB stick. **Restore backup** (tap twice) puts it all back and keeps whatever keys the jukebox already has. On a brand-new jukebox, re-enter the keys and re-add family members afterwards (RESTORE.md in the backup package walks through it). The existing "Move to a new jukebox" setup file is unchanged and still carries the keys, for moving to a new jukebox only.
- **RESTORE.md** (how to rebuild GriffTunes from a backup: the repo, Pages, keys, network and devices) and **scripts/make_backup.sh** (builds the monthly offsite zip: full git history, plain code, CDN libraries and fonts, checksums).

## 1.40 — November 18, 2026

- **"Update · tap to reload" button.** When a new version is published, a glowing green button appears in the top bar next to the Spotify badge; tap it to reload right away (no more two-finger click → Chrome menu → Reload). The jukebox now checks for updates every 2 minutes instead of 10, and still reloads by itself if things go quiet. The Couch Remote's **Reload jukebox** button does the same thing from the couch.

## 1.39.2 — November 18, 2026

- **My Albums shows every saved album.** It used to load only the 50 most recently saved; it now follows Spotify's pages like My Playlists does (up to 1,000, one page at a time).
- **The Couch Remote reconnects instead of going stale.** Phones freeze the page when the screen locks or you switch apps, and the link often died without a "close", so the remote said Connected while every tap timed out. Now, when you come back to it, the remote pings the jukebox and reconnects within a couple of seconds if there's no answer; while it's open, 12 seconds without the jukebox's 4-second tick also triggers a reconnect, and a connection attempt that never opens starts over with a fresh link after 10 seconds. (`remoteCheck()`, `remoteKill()`, and a `ping` message on the jukebox.)

## 1.39.1 — November 18, 2026

- Yacht Mode also docks when GriffTunes reloads in the middle of a song that isn't Yacht Rock (the song picked back up from Spotify), not just when a new song starts.

## 1.39 — November 18, 2026

- **Yacht Mode docks itself for songs that aren't Yacht Rock.** When a song starts that isn't from the Yacht Rock station and isn't by one of the station's artists, Yacht Mode turns off along with the Yacht Rock station, and the frame, flags, sea, Hue colors and mirrorball go back to normal. A paid pick by a Yacht Rock artist keeps it on. (`ymDockFor()`, called from `startTrack`.)
- **Up Next stays usable when Now Playing gets tall.** If Up Next would show fewer than about three rows (Yacht Mode's frame and Smooth-o-Meter on a 1080p screen showed just one), Now Playing switches to its compact layout, with the art beside the title (`html.npTight`). If that still isn't enough, the visualizer is hidden too (`html.npTight2`). `npFit()` checks on resize and whenever the Now Playing card changes size. On the 24" screen in Yacht Mode, Up Next goes from 1 row to 4.

## 1.38.3 — November 18, 2026

- **Fix: no way out of the full-screen turntable in Yacht Mode.** The teak frame, brass corner plate and signal flags sit on top of the turntable and covered its close (X) button in the top-right corner. In Yacht Mode the X now sits just inside the frame, below the flag line.

## 1.38.2 — November 17, 2026

- **Fix: the screensaver showed in a regular Chrome window instead of full screen.** The screen-awake lock could quietly lapse (Chrome can drop it, and a request at load can fail), so ChromeOS dimmed and turned off the display under the screensaver, which takes Chrome out of full screen. The tap that wakes the display goes to ChromeOS, not GriffTunes, so the screensaver came back windowed. GriffTunes now checks the lock every 20 seconds and takes it back if it's gone.
- **Settings → Screen** now shows when GriffTunes last left full screen, whether the screensaver was up, and whether the screen-awake lock was on, to help track down any other cause.

## 1.38.1 — November 16, 2026

- **All Too Well slideshow: the fridge.** A new still (`atw/47.jpg`) of the couple dancing by the open, glowing refrigerator. It opens The Kitchen chapter and is always on screen for the refrigerator-light moment: it fades in 1.5 s early so it's fully up when the Hue lights flash cool white, stays about 10 s, and a soft cool-white glow pulses over the fridge side of the picture for those 8 seconds (even without Hue).

## 1.38 — November 16, 2026

- **All Too Well: short-film slideshow.** While the song plays, 46 stills from Taylor Swift's *All Too Well: The Short Film* cover the browse area (tabs, carousel and shelves) for all ten minutes; search, Up Next and phones still work. The stills follow the chapter cards: the scarf at the door (Autumn), the drive and the woods and the lake (Upstate), the dance by the fridge light, then the dinner and the fights (The Kitchen), the party and the 21st birthday (Twenty-One), the breaking point (The Bridge), the lonely nights and the typewriter (The Scarf), and the book reading and the man in the red scarf in the snow (First Snow). Each one gets 5–15 seconds with a slow Ken Burns drift and a crossfade, and a small chapter label sits in the corner. The bridge sing-along still takes over on top.
  - Files: `atw/01.jpg`–`atw/46.jpg` (932×700, the film's 4:3 frame, about 1.9 MB in all). The service worker keeps them cached after the first play. Which stills go with which chapter: `TW_SHOW` in index.html.
  - Setting: **Settings → Fun → Short-film slideshow** (on by default).

## 1.37.1 — November 16, 2026

- **Back to normal (hold the logo 3 s) now ends All Too Well mode.** The mode lasts as long as the song, so the reset skips to the next song (Up Next, the radio or the house mix): the scarf, leaves, lights and bridge takeover all go away, and no leftover scarf is put in the corner.

## 1.37 — November 16, 2026

- **All Too Well: the bridge sing-along.** For just the bridge, the whole screen (inside the scarf) turns into karaoke:
  - "THE BRIDGE · EVERYBODY SING", a big 3-2-1 count-in, and bouncing mics.
  - Each line huge, with a gold wipe that sweeps across in time with the singing, the line just sung above and the next one waiting below.
  - Cheers that change line by line, and "LOUDER! 📣" if the room goes quiet.
  - **Basement Volume** meter from the Chromebox's USB mic (only when the mic is already allowed for Hey DJ; it never asks). It learns how loud the music is during the count-in, so it measures the singing: Whisper → Shower singer → Karaoke night → Arena → Eras Tour 🏟️.
  - At the end: a rating and a burst of hearts, scarves and leaves, then back to the jukebox.
  - The lines come from the song's synced lyrics (lrclib, like the lyrics screen) as it plays; nothing is stored in GriffTunes. The bridge is found by its "casually cruel" line. No synced lyrics → just the SING IT flash, as before. The Bridge chapter card now shows before the takeover.
  - Setting: **Settings → Fun → Bridge sing-along** (on by default).

## 1.36.1 — November 16, 2026

- **All Too Well mode:** the scarf button now says **ATW**. No screensaver while the song plays (if the screensaver was already up, it closes; afterwards it waits its usual time). The scarf is rebuilt: chunkier V-stitch knit with a rolled inside edge, ribbed cuffs in all four corners covering the joins, a little fringe along the bottom corners, and no more fringe hanging over the top-bar buttons. The frame is thinner and takes less room.
- **Top bar:** the search box label now shortens with "…" instead of wrapping onto several lines when the bar is crowded.

## 1.36 — November 15, 2026

- **All Too Well (10 Minute Version) mode:** a new red scarf button (**10:13**, now **ATW**) in the top bar. Tap it twice, or say "Hey DJ, play the ten minute version", and Taylor Swift's "All Too Well (10 Minute Version)" starts right away. The look comes on whenever that song plays (however it was picked) and leaves when it ends:
  - **A red knit scarf** knits itself around the screen, with fringed ends hanging from the top corners.
  - **Falling maple leaves** pile up along the bottom. In the last chapter, they turn to snow.
  - **Chapter cards** in typewriter type mark the story (Autumn, Upstate, The Kitchen, Twenty-One, The Bridge, The Scarf, First Snow), timed from the song's synced lyrics, with estimates as a backup.
  - **The cover becomes a Polaroid** that slowly fades over the ten minutes.
  - **Heartbreak-o-Meter:** climbs from "Mild ache" to "Devastated", with a **SING IT** flash for the bridge.
  - **Lights:** burgundy and amber that slowly breathe, cool white "open fridge" light in the kitchen, full brightness for the bridge and pale winter blue at the end. The lights never turn off, and the mirrorball is left alone.
  - **Afterwards:** if the song plays to the end, a folded red scarf stays in the bottom-left corner for the rest of the night. Tap it. The logo-hold reset clears it.
  - Christmas Mode and the Fitzgerald memorial come first. Guests' phones can't start it. Turn the button off in **Settings → Fun**.

## 1.35.10 — November 15, 2026

- **The radio button turns the radio off:** on the jukebox and the Couch Remote, tapping the lit radio button now turns the radio off and takes it off the screen (a radio song that's playing finishes). When the radio is off, the button turns it back on: the jukebox opens the Alpine faceplate to pick a station, and phones show the dial. The faceplate also has a **Radio off** button next to Close (tapping the volume knob still works too).
- **Fix:** turning the radio off from a phone didn't work. The jukebox ignored the request because of a leftover check from the old tuning dial.

## 1.35.9 — November 15, 2026

- **Easier volume on the Couch Remote (phones):** the volume bar no longer jumps around under a fingertip. Touching the bar never changes the volume; sliding moves it from where it already is, at about half the old speed (a full swipe across the bar is ~50 points), with a light buzz every 5 points on Android. Vertical swipes on the bar still scroll the page. The − / + buttons now show on phones too (2 points per tap, hold to keep going), and the number pops up over the knob while you change it. A bigger knob, and the jukebox's reply no longer snaps the knob back right after you let go.

## 1.35.8 — November 15, 2026

- **The turntable always shows the real album art:** in every mode (Christmas, Yacht, radio, countdowns, playlists), the record on the full-screen turntable shows the song's own cover. If a song started without a cover, the turntable now fetches it as soon as the turntable is open (Spotify's public embed info, no quota), and Now Playing updates too. The plain GriffTunes label only appears if Spotify has no cover at all.

## 1.35.7 — November 15, 2026

- **Album art on the turntable during Christmas:** while the Christmas look was on (Christmas Mode, or the Christmas tab open), the full-screen turntable always showed the plain red-and-green GriffTunes label instead of the song's cover, even when Now Playing had the cover. Now the record shows the album art, with the Christmas colors around it. The Christmas label is only used for songs without a cover.

## 1.35.6 — November 15, 2026

- **Warnings stay up long enough to read:** orange warning messages now stay on screen 6 to 15 seconds depending on how long they are (they used to vanish after 3½).
- **Family playlist problems are easy to see:** each person under **Settings → Spotify → Family members' playlists** now shows how their playlists last loaded ("✓ 14 playlists loaded 2 min ago", or ⚠ and the exact error). When a roast can't use someone's playlists, the reason also stays in the Ask DJ window.

## 1.35.5 — November 15, 2026

- **Roasting family members works more reliably:**
  - "Roast Liz's music", "roast my wife" and names the voice hears a letter off (Karson, Carsen) now find the right person in the Family tab. DJ Griff's voice helper is also told the family's names, so it spells them the way the Family tab does.
  - **Settings → Spotify → Family members' playlists** now has a **Called** box for each person: the names DJ Griff should know them by, separated by commas (for example "Liz, Mom" or "Carson, buddy"). It's needed when a Spotify account's name isn't the person's real name.
  - If Spotify is slow or blocking for a moment, the roast uses the playlists the Family tab already loaded instead of coming up empty.
  - When a roast can't use someone's playlists, the warning now says why: who the Family tab has, or what went wrong loading their playlists (for example an expired sign-in).

## 1.35.4 — November 15, 2026

- **The radio ends Yacht Mode too:** starting any station other than Yacht Rock turns Yacht Mode off: the sea, flags, string lights, gulls, porthole, marina screensaver and sunset lights go away, and the Hue lights go back to album colors. Tuning to the Yacht Rock station keeps Yacht Mode on.

## 1.35.3 — November 15, 2026

- **The radio ends Christmas Mode:** starting any radio station (the dial, the radio button, the Alpine presets, a phone or "Hey DJ, play the 90s station") now turns Christmas Mode off: the snow, string lights, sleigh, fireplace screensaver and Christmas Hue colors go away, and the lights go back to album colors. If the Christmas tab was open, the jukebox goes to the first tab. Before, Christmas songs took back over after the first radio song.

## 1.35.2 — November 15, 2026

- **DJ Griff knows the date:** he was only told the day of the week, so he guessed the month (and called mid-November both October and December). Every DJ Griff line now gets today's full date and the month, plus how many days until Christmas from late October on, so Christmas Mode doesn't make him think it's already December.

## 1.35.1 — November 15, 2026

- **Stays full screen:** if the jukebox drops out of full screen (the Chromebox slept or locked, or someone pressed Esc), the next tap puts it right back, including the tap that ends the screensaver. Before, it only went full screen on the very first tap after loading. The setting is now **Settings → Screen → Stay full screen**.

## 1.35 — November 15, 2026

- **Yacht Mode extras:**
  - **String lights** hang between the signal flags: warm white and amber bulbs that twinkle slowly and switch on just after the flags unfurl.
  - **Wind gusts:** every 30 to 70 seconds, a gust ripples down the flag line from left to right, with streaks of wind blowing across the screen.
  - **The flags follow the Smooth-o-Meter:** a Certified Yacht song gets a fresh breeze (the flags snap, the lights twinkle faster, and a gust comes through as the song starts). Yacht-adjacent songs fly normally. A Dinghy leaves the flags hanging limp with the lights dimmed.
  - **Water shimmer:** little star-shaped glints wink on and off across the water, most of them in the sun's path.
  - **Gentle roll:** the sea behind the jukebox slowly rocks, as if you're on a boat. The buttons and text stay still. Turn it off in **Settings → Fun → Gentle roll**.
  - **Seagulls:** every minute or two, one to three gulls fly across the sky. Sometimes one glides in, lands on the bottom rope, looks around, hops a couple of times and flies off (never while the sailboat is going by).
  - **Brass porthole:** the Now Playing cover turns round and sits behind a brass porthole with eight bolts and a glass reflection.
- Gusts and gulls pause while the screensaver is up or the tab is hidden. Everything moves with transforms and opacity, to keep it light on the Chromebox.

## 1.34 — November 15, 2026

- **Songs by their lyrics, with a Google search:** "Hey DJ, play the song that goes 'water so clear you can see to the bottom'". When a request quotes lyrics instead of a title, Gemini runs a Google search for those words before the song is looked up (a line from the middle of a verse was hit-or-miss from memory alone). It takes a second or two longer, only for lyric requests. If it's not sure, the other likely songs show up to tap.
- **The Ask DJ window says what it's doing:** under the spinner, step by step: "Listening to what you said…", "Working out what you asked for…", "Searching Google for 'water so clear…'…", "Sounds like 'Miami' by Will Smith. Finding it…". Phones show their own running messages while the jukebox works ("Searching Google for those lyrics…", "Still looking…").

## 1.33 — November 15, 2026

- **Yacht Mode's rope looks like real boat rope:** twice as thick (22 px) and drawn as cream three-strand laid rope. Each strand is a rounded, twisted bundle with its own highlight, fine fibers and dark grooves between strands, instead of flat diagonal stripes. It stands out against the teak, casts a deeper shadow, and still creeps slowly clockwise. The app sits a little further in, and the flag line hangs from the middle of the rope.

## 1.32 — November 15, 2026

- **Yacht Mode teak frame:** the thin rope is replaced by a wide, varnished teak frame around the whole screen: two planks per side, with wood grain, dark caulked seams, butt joints and a glossy finish, brass corner plates with screws, and a rope rail running along the inside edge. The app moves inward so nothing hides under the frame.
- **The signal flags have their own band:** they hang from the rope rail, below the frame and above the header, about 1.5× bigger than before, with brass eyes where the line is tied off. They still spell GRIFFTUNES · YACHT ROCK. The entrance still draws the frame around the screen, then the flags unfurl.
- **Hidden "back to normal":** hold the GriffTunes logo for 3 seconds (it brightens as you hold). It ends Yacht Mode, Christmas Mode and the Fitzgerald memorial; closes the screensaver and any open window, the turntable, lyrics and the car radio; sets the screensaver back to the fine art gallery and the lights back to Album colors (turning them on); and goes to the first tab. The music keeps playing, except that ending Yacht Mode turns the Yacht station off as usual. A quick tap on the logo does nothing.

## 1.31 — November 15, 2026

- **Yacht Mode's rope border is a real rope now:** a thicker twisted rope with shaded strands that drift slowly clockwise around the screen, as if it's being pulled through, with brass grommets at the four corners.
- **The signal flags hang on a dressing line:** the line sags in swags between anchor points, the flags are bigger, sway in a breeze that ripples down the line and have cloth shading. They're real International Code of Signals flags spelling **GRIFFTUNES · YACHT ROCK**, over and over.
- **Entrance:** when Yacht Mode starts, the rope draws itself around the screen, the corner grommets pop on, and the flags unfurl from left to right (about 2.5 seconds).
- The flags rebuild to fit when the screen size changes. Everything moves with transforms only, to keep it light on the Chromebox.

## 1.30 — November 15, 2026

- **90s screensaver:** while the radio is on the 90s station, the screensaver plays a retro weather-channel screen (nineties-loop.mp4, Josh's clip) on a loop with no sound, with the mini player, working the same way as the 80s one. The clip is 4:3 and is mostly text (logo and clock at the top, a ticker at the bottom), so it isn't cropped: its edge colors are stretched out to fill the sides of the screen. Its last 2 seconds fade into its first: 3 min 58 s, 720p, 17 MB. Changing between the 80s and 90s stations while the screensaver is up fades one video into the other.
- The Settings switch is now **Settings → Screen → Decade video screensavers (80s and 90s stations)**; it turns both off.

## 1.29 — November 15, 2026

- **80s screensaver:** while the radio is on the 80s station, the screensaver plays an 80s concert video (eighties-loop.mp4, Josh's clip) on a loop with no sound, with the usual mini player (cover, song, play/pause, skip, volume) along the bottom. It stays on during paid songs as long as the 80s station is still picked, and it replaces whichever screensaver is chosen (fine art, now playing or turntable). Christmas, the Fitzgerald memorial and Yacht Mode still come first. Changing stations, turning the radio off or Yacht Mode starting switches screensavers within 3 seconds without touching the lights. The clip was cropped to fill the screen (zoomed a little high to keep heads in frame), its black start and end trimmed, and its last 2 seconds fade into its first so the loop has no seam: 4 min 3 s, 720p, 39 MB. Turn it off with **Settings → Screen → 80s video screensaver**.

## 1.28.4 — November 15, 2026

- **A song Spotify won't start no longer gets stuck on screen:** before, it stayed as Now Playing with nothing playing until someone tapped Skip. Now a paid song goes back to the front of Up Next and the jukebox tries again; a radio, house mix or countdown song is passed over for the next one. After three failures in a row it stops and says so (Up Next is saved; tap Play to try again).
- **Hey DJ answers sooner:** the answer shows on screen as soon as the song is found, and DJ Griff's line joins it (and he says it) a moment later. Before, the screen waited up to 5 more seconds for his line. His line is also written while the song covers load, not after. Gemini now gets 10 seconds to understand a "Hey DJ" recording and 7 for typed or Ask DJ words (it was 15 and 9), before the backup model is tried.
- **Gemini's backup model works:** when gemini-2.5-flash fails, the newest Flash model takes over. It thinks before it answers, and with the old word limit it usually ran out before writing anything, so the backup almost never helped. It now has room to answer, for Hey DJ requests and DJ Griff's breaks.
- **Hey DJ works without internet:** the jukebox keeps its own copy of the wake word models and wake.js, so after a reload with the Wi-Fi down it still listens for "Hey DJ" (the request itself still needs the internet). A retrained "Hey DJ" model is picked up on the next load.
- **Lighter page:** the About pages moved to their own file (about.html), loaded the first time About is opened, so the jukebox reads 57 KB less at every start. The long description of what Hey DJ understands is written once and shared by typed and spoken requests (it was in the code twice).

## 1.28.3 — November 15, 2026

A check-up of the whole jukebox, with these fixes:

- **"Listen for Hey DJ" and "Keep the screen awake" are separate again:** both switches were saving to the same setting, so turning Hey DJ off also let the screen go to sleep, and the screen switch in Settings → System didn't do anything. Hey DJ stays the way it is now; the screen stays awake.
- **Skip never gets stuck:** if finding the next song hangs (a slow answer from Spotify, the WiiM or the internet), tapping Skip again after 25 seconds moves on anyway. Spotify requests now give up after 20 seconds, WiiM commands after 8 and DJ Griff's clip upload after 20. A paid song caught in a stuck skip goes back to the front of Up Next, and a speaker retry for an old song can no longer take the speaker back from the new one.
- **No more falling back to demo mode after a reload without internet:** GriffTunes stays on Spotify, shows "Offline · retrying" and connects as soon as the internet is back (or tries again every 30 seconds to 2 minutes). Up Next is kept.
- **Lighter on the Chromebox:** the saved song lists (albums and artist hits) and the radio's remembered artist songs are kept in memory instead of being read from storage and decoded on every look-up, and several list changes in a row are saved once.
- **Gentler on Spotify:**
  - "Roast Liz" reads the first page of each playlist and of Liked Songs (up to 9 requests, none if the Family tab already has them). Before, it could ask for every page of 8 playlists.
  - Albums and artist pages opened on phones come from the jukebox's saved copy, like on the touchscreen. An artist page used to cost 3 Spotify searches every time.
  - A family member whose Spotify sign-in stops working is asked about once, not over and over.
- **Mirrorball:** a reload while the Yacht Rock station was playing switched the mirrorball on when the song was picked back up. It's left alone now, as with the other modes.
- **Changing the wake word model** (Hey DJ / Hey Jarvis): a timing gap meant the old listener, shutting down, could clear the new one's microphone connection. That can't happen now.
- "Hey DJ" with something it can't do yet now says "Try a song, like Purple Rain by Prince, or skip", not "I can only find songs".

## 1.28.2 — November 15, 2026

- **"Roast Liz" / "roast Carson" use their Family tab music:** the roast now finds the family member even when their Spotify name isn't spelled the way it's said (a nickname like Liz finds an Elizabeth; a username like lizgriffin works too). It reads their Liked Songs and up to 8 of their playlists (it used to look at only 2) for their most frequent artists and some actual songs, and roasts only that. The on-screen line says what it used ("from Liz's 6 playlists and Liked Songs in the Family tab"); someone who isn't in the Family tab gets a note that the room's music was used instead. What it reads is remembered for a day.

## 1.28.1 — November 15, 2026

- **Mirrorball follows every party mode:** 1.28 only noticed when the *first* party mode came on. A mode still on from before a reload (Yacht Mode and Christmas Mode are remembered), or a second mode starting while another was on, didn't switch it. Now each mode is watched on its own: Christmas Mode, the Fitzgerald memorial and Yacht Mode each turn the mirrorball on when they start, even if you'd switched it off by hand in the meantime. It still goes off when the last one ends, and a reload never switches it.
- **"Hey DJ, turn the mirrorball on / off":** also "turn on the mirror ball", "mirrorball off" and "disco ball on/off". Works at the jukebox and from the couch remote (guests' phones get "Only the couch remote can do that"). Listed in Settings → DJ Griff → What "Hey DJ" knows.

## 1.28 — November 15, 2026

- **🪩 Mirrorball:** a new mirrorball button in the top bar, next to the lights, switches the Hue smart plug named **Mirrorball** on and off. It glows and spins while the mirrorball is on, and it's on the Couch Remote too. GriffTunes finds the plug by name; a different plug can be picked in Settings → Lights, and the mirrorball plug is left out of the speaker plug list.
- **Party modes turn it on:** turning on Christmas Mode, the Edmund Fitzgerald memorial or Yacht Mode (the sailboat button or the Yacht Rock station) turns the mirrorball on. Going straight from one mode to another keeps it on. When the last mode ends, it turns off, even if it was switched on by hand first. Nothing else turns it off (not the screensaver, idle or the overnight hours).
- Light effects (album colors, Party, flashes, Christmas and Yacht colors) never switch the mirrorball plug.

## 1.27.3 — November 14, 2026

- **Yacht Mode screensaver is now Josh's sunset video:** waves rolling up a beach under a blazing sunset, in place of the drawn marina. Saved without sound (the jukebox's music plays over it) and smaller (14 MB), with its last 2 seconds cross-faded into its first, so the loop has no jump. It plays on a loop like the Christmas fireplace, with the mini player and the yacht ticker on top, and pauses while the screen is hidden. The cartoon sailboat doesn't cross the real beach.

## 1.27.2 — November 14, 2026

- **Yacht Mode ticker shows its facts:** the ticker only read facts for songs carrying chart information (countdowns), so in Yacht Mode the bar opened empty. Now it fills with the artist and year facts under the ⚓ YACHT badge.
- **The sailboat stays in the water on the marina screensaver:** it sailed along the bottom of the screen, right over the dock. During the screensaver it now crosses the open water, a little smaller, among the moored boats.

## 1.27.1 — November 14, 2026

- **Settings → DJ Griff → What "Hey DJ" knows:** a fold-out list of every Hey DJ command and what it does (songs and albums, stations, controls, questions and roasts, and the Christmas, Fitzgerald and Yacht modes).

## 1.27 — November 14, 2026

**⛵ Yacht Mode**

- **When:** on by itself while the Yacht Rock station plays (paid picks in between keep it on). The new **sailboat button** in the top bar (next to the tree and the bell), or "Hey DJ, set sail" / "let's get smooth", turns it on and starts the Yacht Rock station (a paid song that's cut off goes back to the front of Up Next), with a ship's horn. Tap it again, or "Hey DJ, dock the boat", to turn both off. Picking another station ends it. Christmas Mode and the Fitzgerald memorial win over it. The button can be hidden in Settings → Fun.
- **Screen:** a golden-hour sea replaces the color blobs (sun setting on the horizon, its path shimmering on the water, rolling swells); a sailboat glides along the bottom once per song; international signal flags strung across the top; a rope border; a captain's hat on the GT coin; inserted coins become sand dollars.
- **Smooth-o-Meter** in Now Playing: Certified Yacht (a Yacht Rock station artist), Yacht-adjacent (a hit from 1976–1984) or Dinghy, with a score.
- **Hue sunset:** orange, coral, gold, teal and sea blue at about 70% brightness; one bulb drifts to a new color every 30 seconds.
- **Marina screensaver:** boats bobbing at their moorings at sunset, gulls overhead, the dock in front, with the usual mini player.
- **Ticker:** the usual artist and year facts (when the song's year is known) under a blue-and-white ⚓ YACHT badge.
- **DJ Griff → Captain Griff:** a smooth, late-night yacht rock host, at your personality level, for his breaks and answers.
- **Phones:** the sunset colors and the Smooth-o-Meter.

## 1.26 — November 14, 2026

**Made-to-order stations: "Hey DJ, play some 90s country"** (or "80s pop", "90s rap", "current hits", "70s disco", "yacht rock", "90s grunge"…)

- Gemini turns the words into a station name, a year range and 25–40 artists who had hits in that style then. The station plays library hits (Hot 100 top 20 and Country Gold #1s) by those artists from those years, plus each artist's Spotify top songs released in those years.
- **No Spotify searches:** an artist is found from one of their songs in the library (one track lookup), then their top songs (one more request); at most 3 new artists per refill, remembered for 3 days, and it stops at any sign of Spotify slowing down.
- Starts right away and free, like picking a radio station (a paid song that's cut off goes back to the front of Up Next). It shows on the Alpine radio as the station name and plays with the usual radio variety (up to 3 songs per artist per refill, no artist twice within 4 songs) until you pick another station or say "radio off". The next "play some …" replaces it.
- **Few matches:** under 15 library songs, the years widen by 5 each way; under 5, it suggests the closest built-in station instead.
- Without Gemini, "play some 90s country / 80s pop / 90s rap / current hits" still works from the library's genre groups.

## 1.25 — November 14, 2026

**Hey DJ controls**

- **Skip:** "next track", "skip this song" (same as the Skip button: Up Next, then whatever is carrying on, then radio or house mix; no refund).
- **Pause / resume:** "pause", "unpause", "resume", "keep playing".
- **Volume:** "turn it up" / "turn it down" (5; "a lot" or "way" is 15), "volume to 40", "mute" (back to the previous volume with "unmute").
- **Clear the queue:** empties Up Next right away (no confirmation, no undo).
- **Radio:** "play the 80s station" (any station, also "the eighties station", "classic rock station") starts it now; a paid song that's cut off goes back to the front of Up Next. "Radio off".
- **Lights and speakers:** "lights on" / "lights off", "speakers on" / "speakers off", same as the Lights window.
- **"What's playing?"** / "who sings this?": DJ Griff answers out loud (song, artist, album, sometimes one fact).
- **Who:** anyone at the jukebox (Hey DJ or the touchscreen's Ask DJ) and the couch remote. Guests' phones get "Only the couch remote can do that", like the buttons, except "what's playing".
- **Quiet:** controls just do it, with a short note that closes after 2.5 seconds; no DJ Griff voice, so the WiiM never pauses just to say "skipping".

## 1.24.1 — November 14, 2026

- **"Hey DJ, the gales of November came early" now always opens the memorial.** It's a line from the song itself, so Gemini sometimes took it as a request to play "The Wreck of the Edmund Fitzgerald" and just queued the song. Now the phrase is recognized from the words heard, before Gemini's reading, and does exactly what the Fitz button does: the full-screen story and voyage, with the song starting right away. "It's beginning to look a lot like Christmas" gets the same treatment. Both still count as song requests when they start with "play".

## 1.24 — November 14, 2026

- **"Hey DJ, the gales of November came early"** opens the Edmund Fitzgerald memorial and starts "The Wreck of the Edmund Fitzgerald" right away, the same as tapping the ship's bell: whatever was playing stops (a paid song goes back to the front of Up Next), the lights go stormy blue and the voyage begins. DJ Griff stays quiet, no jokes. If the ship's bell button was turned off in Settings, it's turned back on. "Start the Fitz memorial" works too; "play The Wreck of the Edmund Fitzgerald" still just plays the song.

## 1.23 — November 14, 2026

**"Hey DJ, it's beginning to look a lot like Christmas"**

- Stops whatever is playing, turns on Christmas Mode (snow, lights, sleigh, red and green Hue) and starts a Christmas song right away, with DJ Griff kicking off the season out loud. If the Christmas tree setting was off, it's turned on. A countdown in progress stops.
- A paid song that gets cut off goes back to the front of Up Next (paid picks still play before the Christmas music, as in Christmas Mode). House mix and radio songs are just replaced.
- Also: "turn on Christmas mode", "let's get festive", "it's Christmas time". **"Christmas is over"** or "turn off Christmas mode" turns it off.
- "Play It's Beginning to Look a Lot Like Christmas" is still a song request: it plays that song.

## 1.22 — November 14, 2026

**"Hey DJ, roast me"**

- About 30 seconds of DJ Griff making fun of someone's music taste (3 or 4 jokes and a closer), out loud and on screen, in his personality setting (Friendly to Explicit, same hard limits). Free.
- **Who:** "roast me" from the jukebox mic or the couch remote roasts the Spotify account owner (top and followed artists, songs played a lot lately, saved albums, playlist names) plus what the jukebox played in the last few hours. "Roast Liz" / "roast Carson" uses that family member's linked playlists (names and their most frequent artists). "Roast the room" / "roast us", or "roast me" from a guest's phone, uses only recent plays. Someone it doesn't know gets blamed for the room's taste.
- Facts (artists, songs, albums, playlist names, counts) come only from that data; the jokes are made up. The Spotify reading is cached for a day and uses no searches.
- **Play history:** the jukebox now remembers its last 100 plays and how each got there (picked by someone, radio, house mix, countdown, album carrying on).
- On the WiiM the song pauses during the roast and picks up where it was; on this jukebox's own speaker the music dips. Clips on this jukebox can now run up to 80 seconds (was 30).

## 1.21 — November 14, 2026

**Voice requests: queue, next or now** (like the + Queue / Play next / Play now buttons, picked by what you say)

- **"Hey DJ, play X"** adds it to the end of Up Next (1 credit). **"…play X next"** (or "after this one") puts it at the front (2 credits). **"…play X now"** (or "right now", "immediately", "stop this and play X") stops the current song and plays it (3 credits). Gemini tells these apart from titles like "Now That We Found Love" or "Next to Me".
- **Paused or stopped:** a request starts right away for 1 credit instead of waiting behind the paused song. The same goes for radio, house mix or a countdown, as before. Asking for the paused song itself just un-pauses it.
- **Nothing paid gets lost:** a song someone picked that's cut off by "now" (or was paused) goes back to the front of Up Next and plays again right after.
- **Albums** follow the same words ("play the X album now" starts it, "…next" puts it at the front) and stay 5 credits.
- "Next" or "now" for a song that's already in Up Next moves it up. On the WiiM, DJ Griff answers first, then the song starts. Same rules for the Ask DJ button and phones; free on the couch remote and with Free play.

## 1.20.4 — November 14, 2026

- **Describe a song instead of naming it:** "Hey DJ, play the Mase song from the Rugrats soundtrack" ("Take Me There"), "the song from Top Gun with the volleyball scene", "the one that goes 'is this the real life'". Gemini works out the exact song from its music knowledge; when several fit, the others show as choices.
- **Songs with several artists match any of them:** "Take Me There" is credited to BLACKstreet & Mýa featuring Mase & Blinky Blink, and asking for it by Blackstreet, by Mýa or by Mase all find it. "Play some Mase" also lists songs he's featured on.

## 1.20.3 — November 14, 2026

**Fewer false "Hey DJ" wake-ups from the music** (it woke up during a Mase song with nobody talking to it)

- **Steadier signal needed:** the wake word now has to stay over the sensitivity line for 2 frames in a row (160 ms), not just 1. A real "Hey DJ" stayed over it for 3 to 6 frames in every test clip, while music tends to spike for a single frame.
- **When it wakes up on the music anyway:** if Gemini hears no request in the clip, the window says "No request heard. Back to the music" and closes after 2.5 seconds (instead of 15), and the music comes back up.
- **Recent wake-ups in Settings → DJ Griff:** the last few times it woke up, with the score and what it heard (or "no request heard"), to help pick the right sensitivity.

## 1.20.2 — November 14, 2026

- **Album art on the full-screen turntable for voice requests:** any song that starts without a saved cover now gets one as it starts (Spotify's public embed info, no quota), whether it's the song just asked for, one that comes up later in Up Next, or the rest of an album carrying on. Now Playing, the turntable's record label and the room colors update the moment it arrives.
- Covers from Spotify's embed info are now saved at 640 px instead of 300 px, so they're sharp on the turntable.

## 1.20.1 — November 14, 2026

- **The real "Hey DJ" model is here** (`wake/hey_dj.onnx`, trained in Colab with openWakeWord from synthetic voices). With the wake word set to Hey DJ (the default), the jukebox now listens for "Hey DJ" instead of the "Hey Jarvis" stand-in; reload GriffTunes to switch. In testing on new clips, it heard "hey DJ" 16 of 16 times (15 of 16 with noise added) and never woke for "hey jay", "hey day", "the DJ is great", "hey jarvis", "okay" or "play some music". It's most reliable with a short pause after "Hey DJ"; said all in one breath ("Hey DJ play Purple Rain…") it caught 3 of 8 at Medium and more at High.

## 1.20 — November 14, 2026

**Whole albums by voice:** "Hey DJ, play the Alanis Morissette Jagged Little Pill album" (or "play the album Jagged Little Pill by Alanis Morissette", or on Ask DJ).

- **Same rules as Queue the whole album:** 5 credits (free on the couch remote and with Free play), all its songs to the end of Up Next, or starting right away when only the radio or house mix is playing. On the WiiM, DJ Griff announces it first, then track one starts.
- **Found without searching Spotify when possible:** My Albums, the Christmas albums, a song from that album already in the song library (one track lookup), or the artist's album list (the artist comes from a library song or the Artists tab). Only then one Spotify album search, never while search is blocked and within the same 12-an-hour limit as song requests.
- **Not found:** it says so and shows some of that artist's songs to tap instead. Out of credits: it says an album takes 5.

## 1.19.3 — November 14, 2026

**A voice request swapped the song that was playing** ("Physical" by Olivia Newton-John turned into Dua Lipa's "Physical" a minute in)

- **The song's own lyrics aren't a request:** Gemini is now told what's playing and that its lyrics aren't a request. A clip that only catches the background song counts as "didn't catch that". A request for the title that's already playing, without naming another artist, is treated as "that's playing now" instead of a different artist's song with the same name.
- **The right song comes back after DJ Griff talks on the WiiM:** the song is restarted by name at the spot where it paused, instead of a bare "resume" that Spotify could turn into something else. GriffTunes also waits for Spotify to report that song again before reading the speaker's state.
- **No false wake-ups from DJ Griff:** the wake word is ignored while he's talking and for 3 seconds after.

## 1.19.2 — November 14, 2026

- **DJ Griff is easier to hear on the WiiM:** while he talks (between songs and when he answers a voice request), the WiiM's volume goes up 10 points, then back to where it was before the music starts again. Settings → DJ Griff → **Louder than the music** sets how much (same volume, +5, +10, +15 or +20).

## 1.19.1 — November 14, 2026

- **Album art for voice requests:** songs found in the song library that had no cover saved yet now get one before they're queued (from Spotify's public embed info: no quota, no search), so Now Playing, Up Next and the Ask DJ window show it. The close-match suggestions get covers the same way. Each cover is kept with the library, so it's fetched once.

## 1.19 — November 14, 2026

**"Hey DJ" wake word** (step 2 of the GriffTunes Assistant)

- **Settings → DJ Griff → Listen for "Hey DJ"** (off until you turn it on): the jukebox listens on its own microphone for the wake word. Detection runs on the Chromebox itself (openWakeWord's models in Chrome via onnxruntime-web, stored with the app); no sound leaves the basement until it hears "Hey DJ".
- **When it hears it:** the Ask DJ window opens, the music dips to a fifth of its volume (on the WiiM, the WiiM's own volume), and about 5 seconds are recorded, including a moment before, so "Hey DJ, play Purple Rain" can be said in one breath. Gemini listens to that clip and works out the song; then it's the same as Ask DJ: library first, normal credits, DJ Griff answers. Tap the mic to stop early. Without a Writing key, the browser's speech recognition takes over instead.
- **Sensitivity** (High to Low) and a **live meter** while Settings is open: say the wake word and watch the bar jump past the gold line. In Settings it's only a test, so nothing opens. The meter also shows how hard the computer is working (about 5 ms per 80 ms of sound in testing).
- **The Hey DJ model** is trained separately (`wake/train_hey_dj.ipynb`, run in Google Colab, about an hour). Until `wake/hey_dj.onnx` is in place, it listens for **"Hey Jarvis"** instead, so the setup can be tested on the Chromebox now.
- **The Ask DJ button** on the touchscreen now also dips the music while it listens, and shows a green dot while the jukebox is listening for "Hey DJ".

## 1.18 — November 14, 2026

**Ask DJ Griff: song requests by voice** (step 1 of the GriffTunes Assistant)

- **Ask DJ** button in the top bar of the touchscreen (shown when a microphone is connected) and on guests' phones and the couch remote. Tap it, say a song ("Purple Rain by Prince"), and it's found and queued. Phones can also type the request.
- **Understanding:** the browser's speech recognition hears the words (live on screen); Gemini, using DJ Griff's Writing key, turns them into the official title and artist and fixes mishearings ("prints" → Prince). Without the key, plain "song by artist" still works.
- **Library first:** the song library (and the radio stations' remembered songs) is searched with no Spotify calls. Only if it isn't there does GriffTunes make one or two Spotify searches, never while search is blocked or slowed down and at most 12 an hour; a song found that way is added to the library.
- **Same rules as + Queue:** 1 credit (free on the couch remote and with Free play), end of Up Next, or right away when only the radio or house mix is playing. A song already playing or in line isn't added again. Out of credits: it says so and shows the song with its + Queue button.
- **DJ Griff answers** on screen and out loud, in his voice and personality. On this jukebox's own speaker the music dips while he talks; on the WiiM the song pauses for a few seconds, then picks up where it was (when the song would start right away, he talks first and then it starts). Settings → DJ Griff → Song requests by voice turns the button or his voice off.
- **Not found:** it says so and offers close matches to tap: the same title by other artists and other songs by that artist from the library. Asking for just an artist ("play some Prince") shows a few of their songs to pick from.
- Song library fix: Prince's "I Hate U" was matched to the wrong song; it will be looked up again.
- Song requests only for now; skip, volume, radio and lights come later. Next: the "Hey DJ" wake word.

## 1.17.10 — November 14, 2026

- **Covers for decade radio:** songs from the song library that had no cover saved now get one from Spotify's public embed info (no quota, no search), fetched two at a time in the background when a station refills, and briefly waited for right before a song starts. Covers are kept with the library, so each is fetched once.

## 1.17.9 — November 14, 2026

- **Decade radio from the song library:** 60s, 70s, 80s, 90s, 2000s and Today draw from every Hot 100 top-20 song that charted in those years and is already matched in the song library. No Spotify searches (falls back to the old search only if fewer than 12 songs are available).
- **Never the same order:** each refill is a fresh random 40, dealt out one artist at a time as before. Each decade remembers its last 300 played songs across reloads and skips them; when a decade runs low on unplayed songs, its memory resets.

## 1.17.8 — November 14, 2026

- **Couch Remote: Spotify search status.** A new row under Speakers and Lights shows whether Spotify is still blocking searches: red **BLOCKED** (since when, and when it was last checked), green **WORKING**, or orange **BUSY** with a countdown during a general slow-down. Tap it to check right now: one search, at most once every 10 minutes. While blocked, the jukebox also checks by itself once every 2 hours. Every real search the jukebox makes updates it too.

## 1.17.7 — November 14, 2026

- **Gentler overnight song finding** (Spotify's search blocks apply to the whole account, not just GriffTunes): one song per minute (was one per 20 seconds), at most 60 Spotify requests of any kind in the past hour (was 200), at most 3 in 30 seconds (was 4), and at most 150 songs per night (no cap before). Any slow-down from Spotify still ends the night. Settings' "about N nights" estimate uses 150 a night.

## 1.17.6 — November 14, 2026

- Disconnecting Spotify or changing the Client ID also clears the saved **search pause** (Spotify's search quota, which GriffTunes otherwise waits out for 2 hours before trying again). Spotify's block since Nov 13 turned out to be search-only (`QUOTA_EXCEEDED`); playback, albums, playlists and devices kept working.

## 1.17.5 — November 14, 2026

- **Changing the Spotify Client ID** (Settings → Music), or tapping Disconnect, now drops the old app's sign-in and its stored slow-down timer, and asks you to connect again. Before, the jukebox kept using the old app's sign-in and kept counting down the old app's block, so a new app looked blocked too.

## 1.17.4 — November 13, 2026

- **Lights & speakers button:** when Hue speaker plugs are set up, the top-bar lights button shows a bulb plus a speaker. The bulb side glows gold while GriffTunes runs the lights (as before); sound waves appear on the speaker side, in cyan, while the speakers have power. Same tap, same window. Without speaker plugs it stays a plain bulb.

## 1.17.3 — November 13, 2026

- **Countdown lists show all 20 songs** without scrolling: rows size themselves so 10 fit in each column (slimmer padding, 44 px covers). Longer lists, like the Christmas Countdown's 25, still scroll.

## 1.17.2 — November 13, 2026

**Country Gold song lookups**

- **Why overnight finding stalled:** any Spotify slow-down earlier in the day left a "strike" that only clears after a successful Spotify call. Overnight, with nothing playing, the finder was the only thing that would make that call, and it refused to start while the strike was there, so it sat idle all night. Now only a slow-down in the last hour stops the night's work.
- **Settings → Music → Song library** shows what the last run did ("Last run: 412 looked up", plus why it stopped, if it did).
- **649 Country Gold songs added to the shared song-library.json** (2026 back to the mid-1990s), looked up from the Mac mini (same matching rules as the jukebox). The run stopped when Spotify started refusing requests; the remaining ~380 older songs are left for overnight finding.

## 1.17.1 — November 12, 2026

**Settings reorganized** (Extras was a catch-all)

- **Music:** music source, Spotify setup, family members' playlists, song library.
- **Jukebox:** jukebox name, rules, credits per coin, Right now, guests' phones and the couch remote (Phones tab merged in).
- **DJ Griff:** its own tab. On/off, personality, voice, pause and Preview up front; the keys, WiiM address, Firebase bucket and Trust/Check/Test buttons sit in a folded **Setup** section that opens by itself when a key is missing, a break has failed, or a preview hits a problem.
- **Lights:** unchanged.
- **Screen:** screensaver, full screen and app install.
- **Fun:** Christmas Mode and frost; the Edmund Fitzgerald memorial switch now has its own section instead of hiding under Christmas Mode.
- **System:** keep the screen awake, weekly fresh start, move to a new jukebox, version and About.
- A remembered old tab (Spotify, Phones, Extras) opens its new home.

## 1.17 — November 12, 2026

**DJ Griff personality**

- **Personality setting** (Settings → DJ Griff): Friendly (the old upbeat FM host), **Witty** (new default: dry humor, family-safe), Full sarcasm (roasts, clean) and Explicit (swearing and crude adult humor). Every level keeps hard limits: no slurs, no jokes about race, religion, sexuality, gender, disability or bodies, nothing sexual about real people.
- **Targets:** the song and artist, whoever picked it, himself (a DJ living in a Chromebox) and the room's listening habits.
- **More context per break:** day and time, holidays (New Year's, Valentine's, St. Patrick's, July 4, Halloween, Thanksgiving, Christmas Eve/Day, New Year's Eve), Christmas Mode, the last five songs played in the past three hours, and the family member's name when a song plays from their playlist. Touchscreen requests stay anonymous ("whoever picked this"). Grad Year breaks celebrate the class first.
- **Length:** up to 45 words (was 35), with the title and artist near the end. Half of the breaks are told to keep the joke short so it doesn't get old.
- **Explicit:** Gemini's harassment, sexual and dangerous-content filters are relaxed to block only high-severity; hate-speech filtering stays strict. A line Google still refuses is rewritten at Full sarcasm for that break.
- Facts (chart positions, dates, awards) still come only from GriffTunes' own facts at every level.

## 1.16.11 — November 12, 2026

- **Dixie Chicks → The Chicks, Lady Antebellum → Lady A:** `song-library.json` now has Spotify matches (original album versions, with covers) for the 6 Dixie Chicks and 6 Lady Antebellum Country Gold #1s that weren't in the library ("Wide Open Spaces", "There's Your Trouble", "You Were Mine", "Cowboy Take Me Away", "Without You", "Travelin' Soldier"; "I Run to You", "American Honey", "Our Kind of Love", "We Owned the Night", "Downtown", "What If I Never Get Over You"). Their Hot 100 songs were already matched.
- Song lookups also treat Dixie Chicks = The Chicks, Lady Antebellum = Lady A and Snoop Doggy Dogg = Snoop Dogg.

## 1.16.10 — November 12, 2026

- **Puff Daddy → Diddy:** Billboard credits him as Puff Daddy / P. Diddy; Spotify lists the same recordings under Diddy, so the artist check rejected them. `song-library.json` now has Spotify matches for "Can't Nobody Hold Me Down", "Been Around the World", "Victory" and "Satisfy You" (all *No Way Out* / *Forever* originals), and "I Need a Girl (Part Two)" now points to Part Two instead of Part One. "Come With Me" (with Jimmy Page) isn't on Spotify. 13 other Puff Daddy / P. Diddy songs were already matched.
- Song lookups treat Puff Daddy, P. Diddy, Puffy and Sean Combs as Diddy.
- The library file can now correct a jukebox's own saved "not on Spotify" (and songs listed under `fixed` replace a saved match), so these show up without clearing anything.

## 1.16.9 — November 12, 2026

- **Country Gold in the overnight song finder:** the library's list of songs to find now includes every Country Gold #1 (newest years first), after the Hot 100 songs. About 1,100 of them were never on the Hot 100, so they had no Spotify match or cover until a countdown played them. Same pace as before: 1–6 AM, only when nothing is playing, one lookup every 20 seconds, stops for the night after any Spotify slow-down. Found songs come with their album cover.
- **Settings → Song library** has a second line for Country Gold: songs found out of the total, not on Spotify, left to find (with a rough number of nights), and how many have covers.

## 1.16.8 — November 12, 2026

- **Country Gold, every year:** `country-top20.json` now covers 1958–2026 (69 years; it had 1986, 1991 … 2021 only). Built the same way from Wikipedia's yearly lists of Billboard country #1s (Hot C&W Sides / Hot Country Singles / Hot Country Singles & Tracks / Hot Country Songs, topped up with Country Airplay #1s from late 2012 on). Double A-sides keep the A-side title. The eight existing years are unchanged. Years before 1967 had fewer than 20 different #1s, so they count down from fewer. 2026 runs through the Nov 14 chart; it is not refreshed automatically.

## 1.16.7 — November 12, 2026

- **Countdown opens on last week's chart** instead of 20 years ago (jukebox and phones). Country, which may have no chart for the current year, falls back to the newest year that has one.

## 1.16.6 — November 11, 2026

- **Album covers in Countdown and Grad Year:** each row shows the song's cover next to its number. Covers come from the song library; the ~6,500 library songs without one get it from Spotify's public embed info (oEmbed, no sign-in, not counted against the Spotify request budget) when the row scrolls near the screen, three at a time, and the cover is then kept in the library on the jukebox. Songs not on Spotify show an empty tile.

## 1.16.5 — November 11, 2026

- **Unplayable songs dimmed:** album, playlist and Liked Songs lists now ask Spotify for playability (`market=from_token`). Songs Spotify marks `is_playable:false`, and songs Spotify refused when the jukebox tried to start them (remembered on the jukebox, last 500), show dimmed with "Not available on Spotify" and no Queue / Play next / Play now buttons.
- Those songs are left out of "Queue the whole album/playlist" (the button's count is playable songs only), the house mix, and keep-going playback through an album or playlist. Tapping one from anywhere else gets "Spotify can't play …" instead of a charge.
- A refused song that later plays fine is taken off the list. Cached lists repaint when a song's playability changes.

## 1.16.4 — November 10, 2026

Fix: music jumping from the WiiM to the (silent) jukebox when a song was picked.

- When Spotify refused a song with "Restriction violated" (a track it can't play: pulled from the catalog or not licensed here), GriffTunes treated every failed start as "the speaker has gone missing": it retried, gave up on the WiiM, switched to the jukebox's own player, failed there too ("Playback error: Player command failed: Restriction violated"), and then stayed on the jukebox for every song after that.
- Now, if the speaker is still listed by Spotify and the refusal is a restriction, GriffTunes tries once more, then treats it as an unplayable song: it stays on the speaker, shows "Spotify can't play … right now. Skipping it", clears Now Playing and moves on to the next song. After three refusals in a row it stops instead of skipping forever.
- Credits spent on a refused song are not refunded yet.

## 1.16.3 — November 10, 2026

- Settings → Extras → DJ Griff has a **Check the connection** button: it tries the WiiM over plain http and https (and two alternate ports) and shows which answer, how fast, and the Chrome version and window mode. For tracking down the "Not secure" label on the new Chromebox.

## 1.16.2 — November 10, 2026

- **Full screen in the installed app:** "Go full screen on first tap" was skipped whenever GriffTunes ran as an installed app, on the assumption that the app window was already full screen. ChromeOS can open the app as an ordinary window with a title bar, so the check now looks at whether the display is actually full screen.

## 1.16.1 — November 10, 2026

- **Queue the whole album everywhere on the jukebox:** the button now shows on every album opened on the touchscreen (search results, artist pages, tabs), at the usual album price. Before, it only showed on Greatest Albums, Christmas albums, playlists and the couch remote. Guests' phones are unchanged.

## 1.16 — November 10, 2026

- **Finer volume on the jukebox:** − and + buttons at the ends of the Now Playing volume slider. A tap moves the volume 2 points; holding steps repeatedly. The slider still drags for big moves.
- **Volume number:** the current volume (0–100) shows over the knob while it is being changed on the touchscreen, then fades.
- Phones and the couch remote are unchanged.

## 1.15.7 — November 9, 2026

Fix: the memorial's lights (reported: no storm blue, no flashes with the bell).

- **Lights off when the memorial opens:** the blue was only ever sent to lights that were already on, so with the room dark nothing happened, and the bell flashes had nothing to flash. The memorial now switches the room on in storm blue, and switches it back off when it closes (unless the music turned the lights on in the meantime).
- **Blue sent too early:** when the song start turned the lights on ("first song after a quiet stretch"), that happened after the blue command, so the lights came up in their old colors. The blue is sent again once the song is going.
- **Blue could be replaced:** anything that re-applied the normal light mode while the memorial was open (leaving the screensaver, a coin flash, the Lights window) put album colors back. `hueApply()` now keeps the blue while the memorial is open.
- **Hue requests time out after 8 seconds** (they could wait forever, blocking every command queued behind them), and a room-wide command that the bridge rejects because GriffTunes' light group is gone re-creates the group and resends once.

## 1.15.6 — November 9, 2026

More from the code review (items 4, 6 and 9).

- **Facts ticker:** the countdown ticker no longer measures the page on every frame. Widths are read about once a second and when a fact joins or leaves; the screensaver and turntable copies are rebuilt only when the facts change. Also fixes a small hop on the big-screen ticker each time a fact scrolled off (the gap between facts was assumed to be 36 px; it is now measured).
- **Charts and song library kept on the jukebox:** the service worker saves `hot100-top20.json`, `country-top20.json`, `grad-facts.json` and `song-library.json`. A copy under 6 hours old is used straight away; older than that, the network is asked first and the saved copy is the fallback, so a new weekly chart still shows up the same day. The chart archive and song library also load on their own 45 seconds after start-up, so the first tap on Countdown or Grad Year doesn't wait.
- **DJ Griff clean-up:** 20 seconds after the WiiM finishes a clip, GriffTunes deletes it from the Firebase bucket (this needs the bucket's rules to allow deletes; if they don't, nothing changes). Clips made ahead of time but never used are released from memory.

## 1.15.5 — November 9, 2026

Tune-up from a full code review (items 3, 5, 7 and 8 of the review list).

- **Less drawing behind things:** the Now Playing visualizer stops redrawing, and the background animation pauses, while an album/search/settings window, the Alpine faceplate or the Edmund Fitzgerald memorial covers them (before, the bars kept animating under the windows' blur).
- **Redraw only on change:** the progress bar and times are written only when their text or width changes (was 5 writes a second, even paused); the Alpine LCD segments are rebuilt only when their characters change, and the mini LCD rests while covered; the cover flow no longer auto-advances while it's hidden (Countdown and Grad Year tabs, windows, full-screen views).
- **Lighter update check:** every 10 minutes GriffTunes now asks GitHub Pages only for the page's ETag (a HEAD request) instead of downloading and hashing all ~600 KB; it falls back to the old way if no ETag or Last-Modified comes back.
- **Reloads wait:** auto-update and the weekly fresh start no longer reload while the memorial (including the bell), the lyrics screen or the Alpine faceplate is open.

## 1.15.4 — November 8, 2026

- The Fitz (Edmund Fitzgerald) button's label now uses the top bar's Bungee lettering, like the Christmas countdown next to it, instead of the memorial's old-style serif.

## 1.15.3 — November 8, 2026

- **DJ Griff voices:** the Voice menu now lists all 30 Google Chirp 3 HD voices (16 male, 14 female) in American, British and Australian English (90 choices), grouped, with the five original picks under Favorites. The voice's locale is sent as the request's languageCode; Neural2-J stays the fallback.
- **Pause before he talks:** each clip now starts with real silence (Settings → Extras → DJ Griff → "Pause before he talks": none to 3 s, default 1.5 s) so the WiiM/Evolves don't swallow his first word. The silence is added directly to the MP3 (silent Layer III frames copied from the clip's own frame header, any Xing/Info header frame dropped), and the clip's length is counted from its frames, so the WiiM wait and the next song's start stay exact. Checked with 24 kHz and 44.1 kHz test files: 1.54–1.58 s of silence decoded, durations correct in Chrome.

## 1.15.2 — November 8, 2026

- **Lights switch instead of automatic lights-off.** Removed 1.15.1's automatic lights-off and its settings. The Lights window (the jukebox's lights button) now has a **Lights** row above **Speakers**, in the same style: it shows whether the room's lights are on and a **Turn off / Turn on** button. Off fades the room group off; on turns it on and reapplies the current light mode. The light mode itself isn't changed, so "lights on with the music" still works after a quiet stretch.

## 1.15.1 — November 8, 2026

- **Lights off when it's quiet.** New Settings → Philips Hue switch "Turn the lights off after the music has been quiet a while" (on by default) with its own minutes (default 30, 5–600). Once nothing has played for that long, GriffTunes checks the bridge and, if any of the room's lights are on, fades the room group off over 5 s (the speaker plugs are separate) and shows a toast. It happens once per quiet stretch, never before the first song since startup, not while the lights are on Hands off or while the Edmund Fitzgerald memorial is open. The next song's existing "lights on with the music" turns them back on.

## 1.15 — November 8, 2026

- **The Alpine car radio is the jukebox's radio.** Removed the Settings → Extras → Radio style choice; on the jukebox the 📻 button always opens the Alpine faceplate and Now Playing always shows the small green LCD instead of the tuning dial. The old `S.radioUi` setting is ignored. Phones (guest and couch remote) keep the tuning dial, since the faceplate doesn't fit a phone screen.

## 1.14.6 — November 8, 2026

- **Memorial: a truer Fitzgerald.** The side-view ship is redrawn in feet from her 1971 and Corps of Engineers photos: red hull with a raised stern and raised forecastle and a raked bow; the white forecastle band with portholes and "EDMUND FITZGERALD" in black; a low, rounded forward house under the pilothouse with its wide window band, roof overhang and radar mast; 21 hatch coamings; a low two-level white after house with portholes; the black-yellow-black Columbia stack and after mast. Less vertical exaggeration (ship now 86% of the strip's width, 150 px tall strip) so the superstructures read as low blocks instead of towers. Drawn at the screen's pixel density so it stays sharp.

## 1.14.5 — November 8, 2026

- **Memorial: the wreck itself.** The "Found" card now shows an underwater video still of "EDMUND FITZGERALD" on the pilothouse (supplied by Josh; photographer unknown, so credited that way), stored in the repo at `photos/efz-wreck-name.jpg` (1280 px) and kept on the jukebox by the service worker (`/photos/` added to its keep list). It replaces the CURV III photo. Photo credits now name where each photo comes from (Wikimedia Commons or stored with GriffTunes).

## 1.14.4 — November 8, 2026

- **Memorial: the seas beside the ship.** The wind/wave boxes and looping wave became one strip: a header with wind (and a compass arrow showing which way it blows, NE then NW) and waves, over a canvas side view of the Fitzgerald (red hull, white sheer stripe, 21 hatch coamings, after cabins and stack, forward house and pilothouse) in a moving sea.
  - Heights to scale with each other (about 2.75 px per foot): her loaded freeboard of 11 ft 6 in (NTSB report, winter load line from 1973) is marked with a dashed line on a 0/10/20/30 ft scale; length is squeezed to fit. Storm waves are drawn steep, with crests standing higher above the calm line than troughs fall below it, so 18–25 ft seas roll over her deck.
  - Wave height and wind ease from card to card using the record's numbers (2 → 10 ft by 1 AM, 14 ft at 2:45 PM, 18–25 ft by 5:20 PM, 25+ at 7 PM) with eased values in between; wind streaks blow against her early (NE) and from behind later (NW). At 7 PM every seventh crest comes in 45% bigger for the "two giant waves". She pitches and heaves a little, rides up to 3 ft lower after the 3:30 PM damage report (illustrative), and at 7:15 slides under and fades out. A note under the strip changes with the story ("Her deck: 11½ ft…", "Waves now taller than her deck", "Listing and riding lower · both pumps running", "Gone. No distress call was ever sent.").
  - ~30 fps, only while the story is on screen (stops while exploring or while the bell rings).

## 1.14.3 — November 8, 2026

- **Memorial photos, all from the wreck itself.** Replaced the two modern storm scenes (Two Harbors 2017, Pictured Rocks 2017): "Gale warnings" now shows NOAA's surface weather map of November 10, 1975, and "Two giant waves" shows the NTSB chart of both ships' probable tracks. "Found" now shows CURV III, the Navy robot that found and photographed the wreck in May 1976 (no free-licensed underwater photos of the wreck exist; the 1976 and later footage is copyrighted). "Twenty-nine times" shows the Fitzgerald's own bell (Duchene9, CC BY-SA 3.0), which also sits dimly behind the swinging bell while it rings. Explore tabs: the ship tab shows taconite from the wreck, the storm tab the 1975 weather map, "Why did she sink?" the NTSB wreck sketch, and the bell tab adds Mariners' Church.
- **Ships follow the course.** The ship icons were redrawn with a pointed bow, pilothouse forward and stack aft, and each one turns (smoothly) so her bow points along her track as the course bends south past Caribou Island.

## 1.14.2 — November 8, 2026

- **Memorial photos.** Each of the 16 story cards now has a photo filling the space under the wind/wave panel (slow zoom, caption, photographer and license), and the explore tabs have one at the top. 20 images from Wikimedia Commons, all public domain, CC0 or CC BY / BY-SA: the Fitzgerald in 1971 (Greenmars), under way and from above the bow (USACE, U.S. Coast Guard), in the MacArthur Lock (USACE); the Arthur M. Anderson arriving in Duluth in November 1975 (Gary Todd collection); NWS Marquette's modeled winds and waves at 7 PM Nov 10; Whitefish Point Light (USCG); a recovered lifeboat (1977); the NTSB wreck sketch; the wreck-site map; Mariners' Church; the bell at the Shipwreck Museum; the Whitefish Point memorial; taconite from the wreck; Gordon Lightfoot (1974 Reprise ad); and present-day storm scenes from Two Harbors and Pictured Rocks (captioned with their years). Credits are also listed on the Sources tab.
- Photos load from Wikimedia's servers, are preloaded with the rest of the memorial, and the service worker keeps copies on the jukebox. A photo that can't load just hides.

## 1.14.1 — November 8, 2026

- **Couch remote: Reload jukebox.** A full-width button under Speakers and Lights on the couch remote (owner link only). First tap arms it ("TAP AGAIN", amber); a second tap within 4 seconds sends `reload` (an owner-only command) and the jukebox shows a toast and reloads 1.5 s later. Music on a Spotify Connect speaker keeps playing and is picked back up after the reload; Up Next is saved; the remote's normal retry reconnects it.

## 1.14 — November 8, 2026

- **📻 Alpine car radio (test radio style):** Settings → Extras → **Radio style** → "Alpine car radio (test)". The tuning dial stays the default; phones keep the dial either way.
  - The radio button opens a full-width faceplate modeled on Josh's 1990s Alpine 7280 (traced Alpine wordmark, SCC HEAD cassette door, treble/bass sliders, green-backlit buttons) instead of turning the radio on and off. The Now Playing card shows a small green LCD in place of the dial; tapping it opens the faceplate.
  - **Presets 1–6** tune directly (turning the radio on if needed); **BAND** cycles FM1/FM2/FM3 so all 18 stations have a button; **DN/UP** and **SEEK/TUNE** step through the stations by frequency with a seek animation on the LCD; **▶▶** skips; **⏏**, Close or tapping outside closes it; it auto-closes after 30 s without a touch.
  - **Knob:** drag (around or up/down) for volume, with the green ring showing the level and VOL on the LCD; a tap turns the radio off.
  - **LCD:** DSEG7 Classic (frequency) and DSEG14 Classic (band and 12-character name line) with unlit "ghost" segments; RDS-style scrolling of the song and artist every few seconds; SEEK/ST/DX/MONO/LOUD indicators. Fonts bundled in `vendor/dseg/` (SIL OFL) and kept on the jukebox by the service worker.

## 1.13.1 — November 8, 2026

- **Memorial: saved on the jukebox.** Leaflet 1.9.4 now ships with GriffTunes (`vendor/leaflet/`, BSD-2 license included) instead of loading from cdnjs. The service worker keeps `vendor/*` and `efz-bell.mp3` in a cache-first asset cache, and serves Google Fonts and the song's cover from the jukebox while refreshing them in the background. A minute after startup GriffTunes preloads the map code, the bell (held in memory, so the bell starts instantly when it plays on the jukebox) and the cover. Map tiles still come from Esri over the internet (not pre-downloaded, to stay within Esri's terms).
- **Memorial: lighter on the Chromebox.** The map is dimmed with a tinted layer instead of a CSS filter on the tiles; Leaflet's zoom, fade and marker animations are off and the map slides to each part of the lake in 1.6 s instead of a 3.2 s fly. Sleet is drawn at half resolution and about 30 fps, and stops completely when there's no storm or the bell is ringing. The play button only redraws when it changes.

## 1.13 — November 8, 2026

- **🔔 Edmund Fitzgerald memorial** (jukebox only): a ship's-bell button ("Fitz") next to the Christmas tree. Tapping it plays Gordon Lightfoot's "The Wreck of the Edmund Fitzgerald" right away (a paid song that was playing goes back to the front of Up Next) and opens a full-screen memorial with just a mini player for controls.
  - **Voyage:** a Leaflet map (Esri Ocean Basemap with lake-depth shading, dimmed for the dark screen; half-degree grid, compass rose) where the Fitzgerald and the Arthur M. Anderson sail an approximate course from Superior to the wreck site, synced to the song's position. 16 story cards from departure (Nov 9, 2:30 PM) through the sinking (about 7:15 PM Nov 10), the search, the discovery and the Mariners' Church bell; a running 1975 clock; wind and wave panels from the record; sleet and lightning on screen as the storm builds; the map flies to each part of the lake. Places include Superior, Two Harbors, Isle Royale, Marquette (storm center about 7 AM), Michipicoten and Caribou islands, Six Fathom Shoal, Whitefish Point and the wreck. Without internet the map falls back to a simple chart.
  - **Explore:** tapping the story or the map pauses the story; tabs for the ship, all 29 crew, the storm, the theories (hatch covers, shoaling, rogue waves, structural failure), the bell, the song and sources. "Resume voyage" goes back.
  - **Bell:** `efz-bell.mp3` (synthesized bronze bell, 29 tolls 6 s apart and a 30th for all Great Lakes mariners). Each toll shows a crew member and lights a candle, and flashes the Hue lights white before they settle back to storm blue (warm glow after the 30th). Plays on the WiiM (pausing Spotify, then handing the WiiM back to Spotify) when the music is on the WiiM and a WiiM address is set, otherwise in the browser.
  - When the song ends the queue waits and the memorial offers the bell; Close resumes Up Next. Auto-closes 3 minutes after the song or bell finishes. Lights go dim storm blue while open; album-color changes, Christmas light drift, frost and the screensaver pause.
  - Settings → Extras switch "Show the ship's bell button", on by default.

## 1.12.1 — November 8, 2026

- **Volume sliders are knob-only:** on the touchscreen volume slider, the turntable's sliders, the screensaver mini player and the phone's slider, a touch has to start on (or right next to) the knob to change the volume. A tap or a swipe that starts elsewhere on the bar, like wiping frost off the screen, is ignored instead of jumping the volume. Swipes that start off the slider never affected it.

## 1.12 — November 8, 2026

- **❄ Frosty screen** (Christmas Mode or the 🎄 Christmas tab, jukebox only): after a minute without touches, frost creeps in from the edges (procedural ice texture with feathery crystals, ragged front), reaching full frost after about 8 minutes: heavy at the edges, a see-through haze in the middle. Any touch pauses the growth.
  - **Finger wipes:** dragging clears a streak (radius about 7% of the screen height) that frosts back over in about a minute. Taps and swipes still work normally underneath.
  - **🔥 Heater:** a glowing button in the bottom-right corner once frost builds up. Tapping it sends an orange glow up from the bottom that melts the ice in about 8 seconds, with drips running down the screen. It also comes on automatically 2 minutes after the screen is fully frosted.
  - Frosts over the screensaver too (the fireplace looks like it's behind a frosty window). Fades away when the Christmas look ends.
  - Drawn into a 480×270 canvas scaled to full screen, redrawn only while it changes. Settings → Extras → **Frosty screen** switch, on by default.

## 1.11.1 — November 8, 2026

- **Lights on with the music:** when the first song starts after the jukebox loads or after 10+ quiet minutes, and every Hue light in the room is off, GriffTunes turns the room's lights on (the speaker plugs aren't touched by this; they have their own setting). If any light is on, nothing changes. Skipped in Hands off. New switch in Settings → Philips Hue: "Turn the lights on when music starts (if they're all off)", on by default.

## 1.11 — November 7, 2026

- **Bigger fun-fact ticker:** on the jukebox, the ticker moves out of Now Playing to a bar along the bottom of the main screen, under the album row (and under the countdown list), running from the left edge to the Up Next panel. It's 64 px tall with 28 px text (was 42 px / 16 px), bigger labels and badge, and scrolls at 74 px/s (was 62), slower relative to the larger text.
- The turntable and screensaver mini player tickers are about 1.5× bigger.
- Phones and the Couch Remote keep the ticker in Now Playing, unchanged.

## 1.10.1 — November 7, 2026

- **About brought up to date:** DJ Griff (how he sounds on the WiiM vs. this jukebox, setup, voices, failures, troubleshooting, data sources, developer notes), whole-playlist queuing for 5 credits, tab names (My Albums / My Playlists; Featured is demo-only), Shuffle handing off to the radio or house mix, the FROM · tag, "Speaker" for the unnamed WiiM, Couch Remote's Clear and Shuffle, Settings → Extras, the setup file carrying DJ Griff's keys, cache ages, file size, the full list of phone messages, and the missing 1.9.x entries in the version history.
- **Fix:** the Christmas tab's countdown card said "Christmas Top 40", but it starts the 25-song Christmas Countdown. It now says Christmas Countdown, and its art shows 25.

## 1.10 — November 7, 2026

- **DJ Griff follows the music.** No more "plays through" setting; at each break GriffTunes checks where Spotify is playing:
  - **The WiiM** (the speaker used in the WiiM test, any speaker named WiiM or reported with a code instead of a name, or the speaker set for the smart plugs): the WiiM plays the clip over Wi-Fi in a short pause, as before.
  - **This jukebox** (the Chromebox itself, for example with a Bluetooth speaker connected): the next song starts at about a fifth of the volume, DJ Griff talks over its intro from the Chromebox, then the volume glides back up over about 1.3 seconds.
  - **Any other Spotify speaker:** no break.
- The Bluetooth-to-the-WiiM mode is gone, so the jukebox's own coin and button sounds are never muted for DJ Griff anymore.

## 1.9.7 — November 7, 2026

- DJ Griff on the WiiM: the next song waited only 1.6 seconds past the clip's length, but the WiiM takes a moment to fetch the clip before it starts, so the last words got cut off. The wait is now the clip's length plus 3.5 seconds.

## 1.9.6 — November 7, 2026

- DJ Griff talks to the WiiM over plain http when the WiiM allows it, and only uses https (with its self-signed certificate) as a fallback. Loading anything with a certificate error makes Chrome label the whole page "Not secure".

## 1.9.5 — November 7, 2026

- Fix: after a DJ Griff break on the WiiM, the next song could land on the jukebox itself ("GriffTunes") instead of the WiiM. Playing a clip by link takes the WiiM off Spotify for a few seconds, and GriffTunes gave up after one retry. Now, after each clip, GriffTunes waits up to 15 seconds for Spotify to list the WiiM again and wakes it before starting the next song, and for a minute after a clip it retries the WiiM for up to ~15 seconds before ever falling back to the jukebox.

## 1.9.4 — November 7, 2026

- DJ Griff over Wi-Fi confirmed working on the real WiiM (Firebase bucket `grifftunes-dj.firebasestorage.app`, clips deleted after 1 day by a lifecycle rule). About updated: Wi-Fi is the recommended setup; Bluetooth stays as an option.

## 1.9.3 — November 7, 2026

- **DJ Griff over Wi-Fi (test):** a new "DJ Griff plays through" choice. "The WiiM over Wi-Fi" uploads each clip to a Firebase Storage bucket (as `dj-….mp3`, so the link needs no escaping) and tells the WiiM to play that link through its local HTTP API (`setPlayerCmd:play:<url>`), then GriffTunes restarts Spotify on the WiiM. No Bluetooth, so nothing drops out. Settings → Extras → DJ Griff has the WiiM address, the bucket, a **Trust the WiiM** button (Chrome has to accept the WiiM's self-signed certificate once) and a **Test on the WiiM** button that runs the whole path and times it. In Wi-Fi mode the jukebox's own sounds stay on.

## 1.9.2 — November 7, 2026

- DJ Griff takes two keys: a Google Cloud key for Text-to-Speech (the voice) and a Google AI Studio key for Gemini (the writing). Google Cloud keys now need a service account to use Gemini, while AI Studio keys work directly. If the writing key is empty, the voice key is used for both.

## 1.9.1 — November 7, 2026

- DJ Griff Preview: when the Google key's API restrictions block Gemini or Text-to-Speech, the message now says which service to tick on the key instead of "Gemini gave no line".

## 1.9 — November 7, 2026

- **🎙 DJ Griff:** a radio-style host. Every 3–5 songs, when a song ends on its own, the music stays paused while DJ Griff introduces the next song (title, artist, why it's playing: requested, radio station, countdown position, Christmas Mode, continuing an album) and sometimes one fun fact, then the next song starts.
  - Lines are written by Gemini (`gemini-2.5-flash`, falling back to `gemini-flash-latest`) from facts GriffTunes already has: a Wikipedia line about the artist and the song's Hot 100 Top 20 run. The prompt forbids inventing facts.
  - Spoken by Google Cloud Text-to-Speech (Chirp 3 HD voices, five to choose from; falls back to Neural2).
  - The audio plays from the Chromebox, which reaches the WiiM over Bluetooth. The WiiM switches to Bluetooth for the clip and back to Spotify when the next song starts (about 2 seconds in testing). It can't talk over music.
  - The next intro is prepared about 8 seconds into the song before it (for paid picks, continuing albums/playlists and radio); countdowns, Christmas Mode and the house mix make theirs at the break.
  - Settings → Extras → DJ Griff: on/off, Google Cloud API key (kept only on the jukebox and in the setup file), voice, and a Preview button.
  - While DJ Griff is on, all of GriffTunes' own sounds (coins, ticks, scratches, radio static, bells) are silent, since any Chromebox sound would pull the WiiM onto Bluetooth.
  - Any failure skips the break; after two failures in a row a warning toast says why. Skip during a break ends it; a song started by someone during a break wins.
- Removed the DJ voice test from 1.8.1.

## 1.8.1 — November 7, 2026

- **DJ voice test** (Settings → Extras): checks whether a virtual DJ could speak through the WiiM over Bluetooth from the Chromebox. Part 1 speaks over the music without pausing; Part 2 pauses Spotify, speaks, then starts Spotify on the WiiM again and times how long it takes. Uses the built-in ChromeOS voice; this only tests the audio path. If it doesn't work cleanly, the DJ idea is dropped.

## 1.8 — November 6, 2026

- **Keep going from the album or playlist:** when a picked song ends and Up Next is empty, GriffTunes plays the next song from where that song was picked, in order, instead of the house mix.
  - Works for albums, playlists (including Liked Songs and family playlists), Greatest Albums, the Christmas tab and an artist's Greatest Hits list. A song picked from search continues with the rest of its album.
  - It follows the most recently picked song, including picks from phones and the Couch Remote.
  - Order when Up Next empties: a running countdown, Christmas Mode, then the album or playlist, then the radio, then the house mix. When the album or playlist runs out, the radio or house mix takes over.
  - These songs are free and show a **FROM · album name** tag in Now Playing.
  - Whole albums or playlists queued with the "Queue the whole…" button, and Shuffle picks, don't continue past what was queued.
  - Starting the house mix, a radio song or a countdown ends it.

## 1.7.1 — November 6, 2026

- **Christmas lights without white:** during Christmas Mode and on the 🎄 Christmas tab, color bulbs use only red and green (bright red, deep red, green, pine green), split about evenly, at 70% of the normal brightness setting. White-only and dimmable bulbs go to a very warm candle glow at 20%. The old palette mixed in warm white, pure white and gold.
- **Slow drift:** every 30 seconds one color bulb fades over 10 seconds to another red or green (keeping reds and greens balanced). A new song or opening the tab fades the whole room to a new arrangement over 5 seconds. The drift stops when the Christmas look ends or the lights mode isn't Album colors.

## 1.7 — November 6, 2026

- **223 Christmas albums** on the 🎄 Christmas tab, up from 50 (`christmas-albums.json` v2), all matched to Spotify ahead of time: Classics 32, Pop 51, Country 42, R&B & Soul 21, Christian 33, Instrumental 24, Kids & Movies 20.
  - Includes Vince Gill (3), Neil Diamond (3), Josh Groban (Noël Deluxe, his only Christmas album on Spotify), Mannheim Steamroller (3) and Trans-Siberian Orchestra (3).
  - Up to 3 albums per artist; when Spotify has a Deluxe or Expanded edition, that one is used.
  - Not on Spotify, so left out: Garth Brooks's Christmas albums, Tim McGraw & Faith Hill's *Christmas Together*, Carpenters' *An Old-Fashioned Christmas*, Clint Black, and a few others.
- **New chips:** **R&B & Soul** (Motown, Temptations, Stevie Wonder, Boyz II Men, Luther, Whitney…) and **Instrumental** (Mannheim, TSO, Charlie Brown, Kenny G, George Winston, Piano Guys…). Mannheim, TSO, Charlie Brown and the Jackson 5 moved into them.
- **Shuffled each visit:** the albums come up in a new random order every time the tab opens; the Christmas Top 40 card and your own Christmas playlists stay first.

## 1.6.3 — November 6, 2026

- **Christmas look on the Christmas tab:** opening the 🎄 Christmas tab turns on everything Christmas Mode shows, without changing the music: falling snow, the string lights around the border, Santa's sleigh flying across (first pass about 6 seconds in when a song is playing, then once per song), Christmas red, green and gold on the Hue lights (even with nothing playing), sleigh-bell coins and the fireplace screensaver. Leaving the tab puts the regular look and album colors back, unless Christmas Mode itself is on. Phones show the snow and lights while the jukebox is on the tab.

## 1.6.2 — November 6, 2026

- **Radio dial hides during picks:** switching from the radio to an album left the FM dial and ON AIR sign showing over the album song. The dial now shows only while a radio song is playing (or nothing is). During a picked song the radio button stays lit, which means the station comes back once the picks are done. Tapping the radio button then brings the dial back so you can switch stations right away; a second tap turns the radio off.
- **Speaker chip:** a speaker Spotify reports with a code instead of a name (the WiiM did this) now shows as "Speaker" instead of the 32-character code.

## 1.6.1 — November 6, 2026

- **Radio variety:** the Alternative station played Coldplay 5 songs out of 6. Artist stations (Alternative, Rock, Country and the other hand-picked ones) took every remembered song from up to 5 artists, and right after a fresh start only 1 or 2 artists might be remembered, so one artist with 10 songs could fill the line. Now:
  - Each refill takes at most 3 random songs per artist, from up to 14 artists.
  - While fewer than 5 artists are remembered for a station, a refill looks up 4 new artists instead of 2.
  - The line is dealt out artist by artist, and the next song skips any artist from the last 4 radio songs when another choice is waiting.

## 1.6 — November 6, 2026

- **🎄 Christmas tab:** shown to the right of Grad Year while **Show the Christmas tree button** is on (Settings → Extras); it appears and disappears on the touchscreen and phones as soon as the switch changes.
  - 50 Christmas albums in `christmas-albums.json`, matched to Spotify ahead of time (ID, title, artist, year, cover) so the tab costs no searches: 14 Classics, 14 Pop, 9 Country, 7 Christian, 6 Kids & Movies.
  - Genre chips: All, Classics, Pop, Country, Christian, Kids & Movies, and **Your Christmas** (your playlists and family playlists whose names include Christmas, Xmas, holiday, Noel or Navidad).
  - The first card, **Christmas Top 40**, opens the Christmas countdown.
  - Albums open like Greatest Albums: songs one at a time or **Queue the whole album**.
  - **Snowy Shuffle:** the Shuffle button on this tab ticks with sleigh bells, chases red and green on the Hue lights and lands with bells and snowflakes. It stays inside the chip you're on, and works from the Couch Remote.

## 1.5.4 — November 6, 2026

- **Clear Up Next:** a **Clear** button next to the Up Next count (shown when 2 or more songs are waiting). First tap turns it red and asks "Clear all N?"; a second tap within 4 seconds empties the line. On the touchscreen and the Couch Remote (new `qclear` command), not guests' phones. Settings → Jukebox → Clear queue still works too.

## 1.5.3 — November 6, 2026

- **iPhone carousel covers:** some covers in the phone's cover flow drew only a strip at the top and stayed black (seen in New Releases). iPhone Safari paints 3D-turned images as GPU tiles and runs short of graphics memory with 640px art. On iPhone/iPad the carousel now loads Spotify's 300px version of each cover (album and artist art) and the center cover's large glow shadow is replaced with a smaller one. The touchscreen is unchanged.

## 1.5.2 — November 6, 2026

- **New Releases is weekly:** Spotify releases new music on Fridays, so the saved list now lasts until the next Friday 5 AM (local time) instead of 12 hours. The jukebox checks every 15 minutes; once the week turns over it rebuilds the list the first time nothing is playing (or by noon either way). The old list keeps showing instantly until the new one is ready.

## 1.5.1 — November 6, 2026

- **New Releases on phones:** building the tab took about 25 Spotify searches, more than the 20-per-30-seconds budget, so the first load could take over 30 seconds and phones gave up after 20 ("Couldn't load this section"). Now:
  - Each build checks 8 of your top artists (a different 8 each day) instead of 20, about 13 searches in all; earlier "For you" finds that are still new are kept.
  - The result is saved on the jukebox for 12 hours and survives reloads; after that the saved copy shows instantly while a fresh one builds in the background.
  - Phone browse requests go through the jukebox's tab cache, and phones wait up to 60 seconds for a section instead of 20.

## 1.5 — November 6, 2026

- **🎲 Shuffle** button next to the section title on Featured, Albums, Playlists and Artists. The cover flow spins for about 4 seconds (ping-ponging through short lists), ticking and slowing like a prize wheel while the Hue lights chase colors; the winner flips forward with confetti and a fanfare.
- **What plays:** an artist's Greatest Hits (top 10), an album in order, or 10 shuffled songs from a playlist. The first song plays now; the rest go after any songs already in Up Next. On Artists it picks within the selected genre chip. It avoids recent picks.
- If Spotify search is paused, an artist spin falls back to that artist's songs in the chart-song library.
- Tap the covers mid-spin to skip to the result. Free; touchscreen and Couch Remote only (the remote's button spins the big screen on the tab and chip the phone is showing).

## 1.4 — November 6, 2026

- **Move to a new jukebox** (Settings → Extras): **Save setup file** downloads `grifftunes-setup-DATE.json` with the Spotify Client ID, Hue pairing and speaker plugs, family members, genre picks, credits, Up Next, the room and the Couch Remote code. **Load setup file** (tap twice to confirm) on the new computer restores them and reloads. No camera needed. Your own Spotify sign-in is left out on purpose; sign in once on the new box.
- About GriffTunes has a "Moving to a new jukebox" section.

## 1.3.1 — November 6, 2026

- **Song library settings trimmed:** just the count and the overnight switch (now "Find new chart songs overnight"). "Find songs now," "Download library file" and the explanation fold under **More**.

## Song library update — November 6, 2026

- `song-library.json` now has every Hot 100 Top 20 and country chart song: 8,590 entries, 8,427 matched to Spotify (165 aren't on Spotify). This is the complete library from the jukebox's overnight builder, merged with the earlier dataset file, so new jukeboxes start with nothing left to look up.

## 1.3 — November 5, 2026

- **Settings in tabs:** Spotify, Jukebox, Phones, Lights, Screen and Extras down the left side (across the top on narrow screens), so nothing needs a long scroll on the touchscreen. Related settings sit side by side in two columns, and the Spotify setup and family how-to notes fold away.
- **Save is always visible** in a bar at the bottom and saves every tab at once; "Unsaved changes" shows when something's been changed. Settings reopens on the tab you used last.
- The Lights panel's settings link now opens the Lights tab.

## 1.2.2 — November 4, 2026

- **↻ Sync** chip at the end of the Artists tab's chips (on the jukebox) re-reads your Spotify follow list right away instead of waiting for the daily check, then shows how many new artists it found.

## 1.2.1 — November 4, 2026

- **Rock** genre chip on the Artists tab (between Hip Hop and Other), and Rock in each artist's Genre picker. About 1,400 rock artists from the genre file (Guns N' Roses, Creed, Mötley Crüe, Kid Rock, O.A.R. and so on) move out of Other automatically.

## 1.2 — November 4, 2026

- **Artists tab shows the artists you follow:** your 30 most-played artists, plus every artist you follow on Spotify. Chips across the top switch between Most Played, Pop, Country, Hip Hop, Other and All. Followed artists are A to Z within each genre, and an artist in Most Played isn't repeated below. The tab is now called "Artists".
- **New follows show up on their own:** the follow list is checked when GriffTunes starts and about once a day after that (one Spotify request per 50 artists).
- **Genres:** Spotify no longer sends genres to personal apps, so `artist-genres.json` maps artists to the chips (Spotify genre tags from the TidyTuesday Billboard dataset, plus hand-picked artist IDs). Anything unknown goes under Other; open the artist and change **Genre** at the top of their page to move them. Your choices are remembered.
- **One-time sign-in:** reading follows needs a new Spotify permission. Until you sign in again, the Artists tab shows a "+ Add the artists you follow" chip that starts the sign-in.
- **Phones** get the same chips. The **My Artists** radio station now plays from followed artists too.

## 1.1 — November 1, 2026

- **Couch remote:** Settings → *Couch remote for your phone* shows a private QR code. The phone that scans it (and saves it to the home screen as "Couch Remote") gets owner controls: free songs, play/pause, skip, volume (even when guest volume is off), the speaker picker and removing songs from Up Next. *New code* revokes it. Ordinary guest phones are unchanged.
- **Couch remote screen switches:** turn the full-screen turntable on/off on the touchscreen, and turn lyrics on/off for the turntable and screensaver. The buttons light up to match what the touchscreen is showing.
- **Couch remote power switches:** Speakers (the Hue smart plugs) and Lights (the Hue lights; the speaker plugs are never touched) on/off, showing their current state.
- **Couch remote: queue a whole album** from any album (not just Greatest Albums), free.
- **Sharing the Spotify account:** if someone starts Spotify somewhere else (a phone, the car) or picks a different song in the Spotify app, GriffTunes now steps aside (clears Now Playing, keeps Up Next) instead of treating it as "song over" and playing its next song on the basement speakers.
- **iPhone fix:** album covers in the cover carousel no longer show up black or missing in Safari (the covers skip the mirror reflection and dimming filter there, and far-off covers are left out).
- Phone links saved to the home screen now reopen the phone remote instead of the jukebox screen. Remote pages no longer offer the jukebox's app manifest (iPhone used its start page for the icon), and an iPhone icon that still opens the plain jukebox page is sent back to the remote link it was saved from.

## 1.0.1 — November 1, 2026

- **Reload while a song plays on the speaker:** GriffTunes now picks the song back up (Now Playing, time, lights, volume) and carries on to the next song, instead of showing an empty Now Playing. Up Next was already kept.
- **Volume sliders** in the screensaver mini player and on the full-screen turntable's control bar (they stay in sync with the main volume, the WiiM and phones).
- **Speaker picker during a Spotify wait:** tapping the speaker button now asks Spotify directly instead of showing "slow down". If Spotify answers, the wait clears right away and the badge shows "Spotify is back".
- Spotify back-off resets after 6 quiet hours, so yesterday's slow-downs don't make today's waits longer.
- **Spotify's search quota** (new from Spotify in July 2026, shared by every app on the developer account): when Spotify says `QUOTA_EXCEEDED`, GriffTunes now pauses only searches (badge: "Spotify · search paused", re-checks every 2 hours). Playback, the speaker picker and songs already in the library keep working.
- **Song library file:** `song-library.json` now ships with 7,149 of the 8,590 Top 20 chart songs, matched from a public Billboard Hot 100 dataset with Spotify track IDs (TidyTuesday, Sept 2021) — no Spotify searches used. Album art fills in from Spotify's public embed info the first time a song is used.
- Overnight song-library builder is much gentler (one lookup every 20 seconds, stays far under the request budget) and stops for the night after any slow-down.

## 1.0 — October 31, 2026

First official release. Highlights:

- **Jukebox:** credits and coins (1 / 2 / 3 credits to queue, play next or play now; 5 for a whole Greatest Albums album), free play, house mix, search with on-screen keyboard and voice, Up Next queue.
- **Browse:** Featured, Albums, Playlists, Family (family members' own Spotify playlists), Artists (albums row + Greatest Hits), New Releases, Greatest Albums (Rolling Stone top 50). Tap the Now Playing album art to open its album.
- **Spotify:** Premium playback in the browser or on any Spotify Connect speaker (WiiM Pro), speaker picker, volume sync.
- **Radio:** 18 stations on an FM dial (My Library, My Artists, decades, Today, and hand-picked artist lists for Country, Classic Rock, Yacht Rock, Rock, Pop, Hip-Hop, R&B, Alternative, Dance and Christian Hits).
- **Countdowns:** Hot 100 Rewind (last week, 1–40 years ago), Country Gold, Christmas Countdown; Grad Year (top 40 songs of any senior year since 1959).
- **Fun-fact ticker** with artist facts and year facts, flashback cards every fourth song.
- **Lyrics** (time-synced), full-screen **turntable**, **screensavers** (fine art, now playing, turntable) with mini-player controls.
- **Christmas Mode:** Christmas music, Hue Christmas colors, snow, string lights, Santa's sleigh, Christmas trivia, gift-box coins, fireplace screensaver.
- **Phones:** QR code link for searching, queueing, coins, volume, countdowns, Grad Year, radio and Christmas Mode.
- **Philips Hue:** album-color lighting, party / chill / hands-off modes, coin flash, screensaver dimming, automatic speaker power through Hue smart plugs.
- **Reliability:** Spotify request budget and status badge, persistent song library, browse caching, weekly fresh start, automatic updates, weekly Hot 100 chart update via GitHub Actions.
