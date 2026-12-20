# PR 23 Levada da Azenha — the levada the studio is named after

None of these has been published. All footage is the owner's own: one 10.5-minute walk filmed on 30 Nov 2026 in Caniço. **AI label: no** (real footage, programmatic graphics, TTS voice).

PR 23 is an **official trail**: the board with the PR code and the tile "Vereda da Levada da Azenha" are in the first seconds of the footage. It can be named and shown freely.

## Files
| File | Format | Length | What it is |
|---|---|---|---|
| `ativa_pr23_levada_da_azenha_slow_walk_1920x1080.mp4` | 16:9 | 5:04 | Slow walk with 22 story cards (incl. the Madeiran rodízio tradition) and infographics, music only. Subtitles `.en/.pt/.de/.ru.srt`, chapters `*_chapters.txt`, thumbnail `thumb_pr23_slow_walk_1280x720.jpg`. Full YouTube kit in `UPLOAD.md` |
| `pr23_levada_da_azenha_story_{en,pt,de,ru}_1080x1920.mp4` + `.srt` | 9:16 | 0:52 | Voiced story "The levada we are named after" |
| `azenha_studio_why_the_name_{en,pt,de,ru}_1080x1920.mp4` + `.srt` | 9:16 | 0:29 | Studio short "Why we are called Azenha", with a studio-branded end card |
| `pr23_guess_the_trail_{en,pt,de,ru}_1080x1920.mp4` | 9:16 | 0:24 | Quiz: 4 clues, then the tile as the answer. Music only |
| `pr23_what_is_this_stone_{en,pt,de,ru}_1080x1920.mp4` | 9:16 | 0:24 | Quiz: the millstone. Music only |
| `pr23_levada_da_azenha_facts_walk_{en,pt,de,ru}_1080x1920.mp4` | 9:16 | 1:06 | Fact cards over full-frame slow motion, music only, for TikTok and Reels |
| `cover_*.jpg` | | | Covers for Reels and TikTok |

## Facts and where each comes from
- **The official PR 23 board, in the footage:**
  - distance 1.3 km, duration 20 min;
  - lowest point 271 m, highest 304 m;
  - from the ER 204 road at Azenha to the Caminho Velho do Castelo;
  - six points of interest: stone washhouse; well dug into volcanic slag; stone bridge with a round arch; mill ruins; terrace walls in rough and dressed stone; wooden bridge.
- **Plaque at the start, in the footage:** "Percurso Cultural · Rota da Azenha · Veredas do Caniço", an initiative of the parish of Caniço.
- **Panel "Ponte da Azenha", in the footage:** the stone bridge carries the levada over the Córrego do Vale Paraíso; its water once drove several azenhas ("várias azenhas").
- **Panel "Ponte das Capitanias", in the footage:** the Ribeira do Caniço drew the dividing line between the captaincies of Funchal and Machico.
- **Madeira Ativa, PR 23 record:** status open; no entry fee; bus lines 110, 113 and 155 near the start; parking 69 m away. The app lists 0.9 km of mapped path, so the videos use the board's 1.3 km.
- **Madeira Ativa, history page:** levadas (1460s, over 3,000 km, by hand), terraces, rain and farms, sugar, wine and 1776, flowers, the levadeiro.
- **The studio's mills research** (see `../video_madeira_docs/`): an azenha is a water mill; on Madeira, mills traditionally turned on a horizontal wheel (rodízio). The Elucidário Madeirense records the claim that Madeira's first water mill stood at Caniço.
- **The owner's own statement:** the mill ruins on the trail are the azenha itself, the mill the levada is named after. The mill's name on the board is not legible in the footage, and the web search did not confirm one, so the videos give no name for it.
- **The studio name:** Azenha.AI is named after this levada. "An azenha takes a flow and turns it into something useful. We do the same with data."

## What was left out of the edit
- **0:07–0:14:** the road with cars.
- **5:14–5:37:** walkers ahead on the path. Found by the person detector and confirmed by eye.
- **0:55–0:59 and 3:58–4:03:** wall panels with old photographs of people.
- **The strelitzia shot at 3:35:** a whip pan that falls apart in slow motion.
- **All camera sound:** the videos carry music, and a voice where noted.

**How people were checked:** a person detector over the whole video at 2 frames per second, then by eye on timestamped contact sheets, then on frames of every finished video.

## Voices and music
- English: Kokoro bf_emma (Apache 2.0). PT, DE and RU: Piper CC0 voices (tugão, thorsten-high, dmitri).
- Every voiced track was transcribed back with whisper. English and German are clean. The Portuguese and Russian voices slur the last studio line ("from Funchal"); the subtitles carry it correctly.
- Music: "COTTAGECORE" by lindseysewell and "Calm Game Music 1" by Airwolf89 (CC0, freesound.org). Icons: Lucide (ISC).

## Before posting
- Check PR 23's status in Madeira Ativa on the day. The videos say "PR 23 is open".
- Point 3 is the Ponte da Azenha at 5:44 of the original footage, and point 6 is the Ponte das Capitanias at 9:42; both are identified by their on-trail panels.

## Rebuild
1. `src/pick.py` writes `plan.json`; `src/seg.py <key> wide|tall` renders the slow-motion segments (`PLAN=plan_tall.json` for the vertical ones).
2. `src/az_wide.py` builds the 16:9 video (cards in `src/story.json`).
3. `src/clips.py`, then `src/az_short.py [story|studio|quiz_trail|quiz_stone]` (texts in `src/script.json`).
4. `src/az_tall.py build <lang>` builds the vertical facts walk (cards in `src/vcards.json`).

The scripts reuse helpers from `../ativa_levada_walk/src/`. The original video is in the owner's iCloud album.

## Micro-shorts and statics
- **`micro/`:** 48 clips of 10–12 s, music only, in EN/PT/DE/RU.
  - 8 quick facts (`fact_*`): what azenha means; how Madeira's mills worked; the first mill; what a levada is; why the studio is Azenha; the border stream; the washhouse; the 20-minute trail.
  - 4 true-or-false quests (`quest_tf_*`), with a countdown bar before the answer.
  - Calendar dates for the EN versions: 23.12–16.1 in `../UPLOAD_GUIDE.md`.
- **`static/`:**
  - 20 Pinterest pins (1000×1500);
  - a 10-slide carousel for Instagram and Facebook (1080×1350, `car_*.png`);
  - the same carousel as a PDF for LinkedIn.
- **Mill wheel:** every text says horizontal wheel (rodízio), as is the Madeiran tradition (Arquivo Histórico da Madeira, 2021). The dictionary sense of "azenha" with a vertical wheel is not used.
- **Rebuild:** `src/cuts.py` (texts in `src/cuts.json`); `src/pins.py`.
