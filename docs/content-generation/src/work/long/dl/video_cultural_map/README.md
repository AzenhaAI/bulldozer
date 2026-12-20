# The Cultural Map of the World, Explained — video package

BullDozer long video, YouTube 16:9. Built from `youtube/HANDOFF_video_generation.md` and `youtube/PLAN.md` (section 3).

## Files
| File | What |
|---|---|
| `bulldozer_cultural_map_1920x1080.mp4` | Final video: 1920×1080, 30 fps, H.264 High + AAC 48 kHz stereo, 9:20 |
| `bulldozer_cultural_map_1920x1080.en.srt` | English subtitles (the voice-over text, sentence by sentence) |
| `chapters.txt` | Final chapter timestamps (they match the published description) |
| `thumbnail_1280x720.jpg` | Copy of `40_thumb_bulldozer_cultural_map.jpg` |
| `src/` | Script and build code, to re-render after edits |

## Chapters (final)
See `chapters.txt`. The last 20 s (9:00–9:20) is end-screen space with no text.

## Rules followed
- Bottom-right corner (x > 1600, y > 860) carries no text in the generated graphics; the screen recordings of azenha.ai keep their own small footer to the left of it.
- No AI-generated people. Only charts, screen recordings of azenha.ai and voice.
- Numbers only from the handoff's fact list / the WVS wave 7 files (`AzenhaAI/bulldozer`, `src/data/surveys/wvs-secular.json`, `wvs-emancipative.json`). The axis ranges (≈0.24–0.68, ≈0.17–0.57) are the min and max of those files.
- Portugal is not in wave 7 — said in the "limits" chapter.
- **No music** is in the file: no licensed track was available in this environment. Add one in YouTube Studio (Editor → Audio, YouTube Audio Library) at a low level under the voice, or send a licensed file to mix in.

## Credits for the description
- Voice: Piper TTS, LibriTTS-R voice (CC BY 4.0).
- Data: World Values Survey wave 7, Welzel's SACSECVAL & RESEMAVAL indices (public aggregates).
- Store badges: official Apple / Google artwork.
- Altered or synthetic content: the narrator voice is synthetic; there are no generated visuals. YouTube's label targets realistic content that could be mistaken for real people or events, which this is not; check the current policy in YouTube Studio when uploading, and tick it if the channel discloses AI voices.

## Re-render
`src/synth.py` (one wav per sentence) → `src/build_long.py` (records the two azenha.ai pages, renders, mixes, writes SRT + chapters).
Needs: Piper + `en_US-libritts_r-medium` (speaker 14), Playwright Chromium, ffmpeg, Pillow, Inter fonts, the WVS files above, and the helper `build.py` from the video pipeline (copied into `src/`).
