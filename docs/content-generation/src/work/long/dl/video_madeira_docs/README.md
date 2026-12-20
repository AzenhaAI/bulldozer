# Madeira documentaries — levadas, water mills, sport

Three short documentaries for the YouTube channel, 16:9. None has been published.

**Update:** re-voiced with Kokoro TTS (Apache 2.0): Madeira Ativa videos use bf_emma, the Azenha.AI mills video uses bm_fable. Each video now also has `*_en_subs.mp4` with burned-in English subtitles (max 42 characters per line, 2 lines).

## Files
| File | Length | Brand |
|---|---|---|
| `ativa_how_levadas_were_built_1920x1080.mp4` + `.en.srt` + chapters + `thumb_levadas_1280x720.jpg` | 2:32 | Madeira Ativa |
| `azenha_water_mills_of_madeira_1920x1080.mp4` + `.en.srt` + chapters + `thumb_mills_1280x720.jpg` | 2:31 | Azenha.AI (studio) |
| `ativa_sport_and_outdoors_1920x1080.mp4` + `.en.srt` + chapters + `thumb_sport_1280x720.jpg` | 2:25 | Madeira Ativa |

**Format:** 1920×1080, H.264 High, 30 fps, AAC-LC 48 kHz stereo, faststart, about −14 LUFS. The shot changes every 7–15 s. The last 10 s of each video is an end card. The bottom-right corner carries no text.

**AI label: not needed.** The videos contain no AI-generated or AI-animated visuals. They use only:
- archival public-domain images and real photos, with a slow push-in;
- programmatic diagrams, maps and charts;
- screenshots of azenha.ai.

The narrator voice is synthetic (Piper TTS). If the channel discloses AI voices, tick "Altered or synthetic content" anyway.

**Music:** none. Add a track in YouTube Studio (Editor → Audio) at a low level under the voice.

## Fact sources
**Levadas**
- `ativa/madeira_history.html`: started in the 1460s; over 3,000 km; rocheiros in wicker baskets; the levadeiro; 1419 laurel forest; poios; sugar and engenhos.
- `levadas.json`: 44 PR routes, 16 levadas, 86 km.
- `trails_status.json`: fees and booking since 1 Jan 2026.
- PR 10 Levada do Furado is labelled **closed, Nov 2026**. Check its status before posting.

**Mills**
- [AHM journal, 2021, "Levadas e Moinhos de Água na Ilha da Madeira"](https://ahm-abm.madeira.gov.pt/index.php/ahm/article/view/50): rodízio free-jet wheels, precursors of the Pelton turbine, 4–35 m head, 21 mills.
- [Elucidário Madeirense](https://elucidariomadeirense.pt/en/articles/2315): the claim that the first mill was at Caniço.
- [Visit Madeira, São Jorge watermill](https://visitmadeira.com/en/where-to-go/madeira/north-coast/santana/watermill/) and [Serragem da Achadinha](https://visitmadeira.com/en/where-to-go/madeira/north-coast/santana/serragem-da-achadinha/).

**Sport**
- `levadas.json`: 44 routes, 225 km.
- `miut_data.json`: 95 finishers from 9 countries in 2008; 2,638 from 49 in 2026.
- `elevation.json`: MIUT Legend 110 km, +7,200 m.
- `race/` folder: 129 race editions with results (132 pages, 3 of them cancelled).
- Events filters on azenha.ai/ativa, screenshot taken 28 Nov 2026.

## Credits for the descriptions
- Voice: Kokoro-82M TTS (Apache 2.0).
- Routes © OpenStreetMap contributors.
- Archival images (public domain):
  - "Lavada road", 1890s (Rijksmuseum);
  - A History of Madeira, R. Ackermann, 1821;
  - Madeiran village, watercolour, mid-1800s;
  - sugar-cane postcard, c. 1900;
  - Torreão sugar factory, c. 1960 (ABM).
- Mills video and its thumbnail: "Rodízio mill, Marín (Galicia) · Photo: Bene Riobó, CC BY-SA 4.0". Because of this photo, the video and its thumbnail are shared under CC BY-SA 4.0.

## Open questions for the owner
- Confirm the rights to the app photos (`ativa/hero/*.jpg`) and to the user photos 2, 3, 8, 9 and 10. They carry no author credit. Photos 8 and 9 have no confirmed location, so the video does not name one.
- There are no real photos of paragliding, canyoning or mountain biking. The sport video shows landscapes there, with no activity tag.
  - Real photos can be dropped in through `src/sport.json`.
  - Generated clips can be used instead, but each one then needs the AI label.

## Re-render
Run `src/doc_build.py src/<name>.json`. Set `MIN_SHOT=7.5` for the sport video. `--preview 0,3` writes still frames only.

The build needs:
- Piper with `en_US-libritts_r-medium` (speaker 14);
- Pillow, numpy and ffmpeg;
- the Inter fonts;
- the `ativa/` data;
- the helper `build.py` from the video pipeline.

`src/shots.js` and `src/shot2.js` retake the page screenshots, and `src/thumbs.py` makes the thumbnails.

Every video was checked by an independent reviewer for facts, layout, audio and format. The fixes it asked for are in this version.
