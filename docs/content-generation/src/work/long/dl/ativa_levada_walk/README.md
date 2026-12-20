# Levada walk and the closed PR 10 — videos from the owner's footage

None of these has been published. All footage is the owner's own, filmed 29 Nov 2026. **AI label: no** (real footage, programmatic graphics, TTS voice).

## The idea
We walk along an unnamed levada and tell the island's story. At the water house the path meets the official trail **PR 10 Levada do Furado**, which was closed. The message: know the status before you go, or you walk three kilometres for nothing.

**Editorial rule.** The stretch we walked is not a classified trail. The videos never name it, show no sign with its name, and give no start point or directions. Do not add them to titles or descriptions either. The only trail named is PR 10, which is official.

## Files
| File | Format | Length | What it is |
|---|---|---|---|
| `ativa_madeira_levada_slow_walk_stories_1920x1080.mp4` | 16:9 | 4:28 | Slow walk with stories and infographics. Music only. Subtitles `.en/.pt/.de/.ru.srt`, chapters `*_chapters.txt`, thumbnail `thumb_slow_walk_stories_1280x720.jpg` |
| `ativa_madeira_levada_slow_walk_music_only_1920x1080.mp4` | 16:9 | 4:28 | The same walk with no cards: music, a title and one caption at the closure |
| `levada_story_{en,pt,de,ru}_1080x1920.mp4` + `.srt` | 9:16 | 1:01 | Voiced story: forest, terraces, rain and fields, levadas, sugar, 3,000 km, the levadeiro, then STOP at PR 10 |
| `levada_facts_walk_{en,pt,de,ru}_1080x1920.mp4` | 9:16 | 0:59 | Fact cards over full-frame slow motion, music only, STOP at PR 10 |
| `levada_history_{en,pt,de,ru}_1080x1920.mp4` + `.srt` | 9:16 | 0:39 | Voiced: how levadas were built |
| `pr10_closed_quiz_{en,pt,de,ru}_1080x1920.mp4` | 9:16 | 0:24 | Quiz "Why is there tape here?" Answer: PR 10 Levada do Furado is closed. Music only |
| `cover_*.jpg` | | | Covers for Reels and TikTok |

## Slow walk with stories (16:9): structure
The vertical picture sits in the centre. The left column carries the story cards, the right column one infographic per story, and a 1419–2026 timeline runs above it.

| Time | Story | Infographic |
|---|---|---|
| 0:16 | 1419: an island of laurel forest | "madeira = wood" |
| 0:36 | Terraces, the poios | stepped slope |
| 0:56 | Europe's first sugar island | water → mill → sugar; Funchal → Flanders, Venice |
| 1:16 | Rain in the north, farms in the south | island cross-section with the levada |
| 1:36 | The levadas: over 3,000 km by hand | cliff, rope and basket of the rocheiros |
| 1:56 | After sugar came the vine | 1776, toasts to American independence |
| 2:16 | Gardens: flowers off the ships | strelitzia, jacaranda, camellia, agapanthus; bananas below 300 m |
| 2:36 | The levadeiro's path, a 550-year-old workplace | channel and path |
| 2:59 | **STOP**: PR 10 starts here, closed | status row "PR 10 · CLOSED", text of the official sign |
| 3:16 | Why trails close | storms, landslides, fallen trees |
| 3:32 | Know before you go | QR code to azenha.ai/ativa |
| 3:49 | PR 10 Levada do Furado | elevation profile from the trail data; 11 km, 5 h, 7 tunnels |
| 4:08 | Madeira Ativa end card | QR code, store badges |

A small Madeira Ativa mark stays at the bottom left. The bottom-right corner is empty for the channel watermark.

## Facts and sources
- **Madeira Ativa is the only source.** Every fact comes from the app.
  - History page (`ativa/madeira_history.html`): 1419 and the laurel forest; poios; sugar, Flanders and Venice; levadas from the 1460s, over 3,000 km, rocheiros, levadeiro; wine and 1776; flowers and their origins; bananas below 300 m; the timeline years.
  - PR 10 trail record (`ativa/levadas.json`): Ribeiro Frio → Portela, 11 km, 5 hours, moderate, 880 m / 645 m, 7 tunnels, entry fee, elevation profile, status "closed".
  - Closure wording, "closures follow storms and landslides and change without much warning": the app's trail pages.
- **Where the closure is.** Checked against OpenStreetMap geometry: the taped bridge is at the junction where the Levada do Furado (PR 10) begins, 10 m from its line. The sign in the footage is the official four-language "Percurso encerrado / Trail closed" sign.
- **"Madeira Ativa already listed PR 10 as closed".** The status export of 23 Nov shows PR 10 closed, and the owner confirmed it for the day of the walk.
- **Before posting, check PR 10's status.** If it has reopened, the present-tense lines need a date. The on-screen cards already carry "29 Nov 2026".

## People and sound
- **People:** four album files with people, or possibly people, are excluded and unused: `IMG_3612.MOV`, `IMG_3591.MOV`, `IMG_3605.HEIC`, `IMG_3610.HEIC`. All other clips were checked with a person detector and by eye.
- **Natural sound:** the music-only videos have none; breathing and voices were on the phone track. The two voiced videos keep low natural sound only from clips where whisper found no speech.

## Credits for descriptions
- Music: "Calm Game Music 1" by Airwolf89 and "COTTAGECORE" by lindseysewell (CC0, freesound.org).
- Voice: Kokoro TTS (Apache 2.0) for English; Piper TTS (CC0 voices) for PT, DE and RU.
- Icons: Lucide (ISC).
- Trail data © OpenStreetMap contributors, elevation EU-DEM.

## Known limits
- The Portuguese voice (Piper) is the weakest: understandable, with an accent on some words.
- No route map: the GPS under the trees is too noisy for an honest line.
- The 16:9 files are encoded at about 2.7 Mbit/s to stay under GitHub's 100 MB limit.

## Rebuild
- **Voiced and quiz videos:** `src/lev_build.py [tour|history|quiz]` (texts in `src/script.json`).
- **Slow walk segments:** `src/slow_pick.py`, then `src/slowtv.py`.
- **Stories version:** `src/facts/facts2.py` (cards in `src/facts/story.json`).
- **Vertical facts walk:** `src/facts/vfacts.py seg <0-6>`, then `build <lang>` (cards in `src/facts/vcards.json`).

The stabilised clips are not in the repository; the originals are in the owner's iCloud album.
