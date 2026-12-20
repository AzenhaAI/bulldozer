# Upload kit for Tue 1.12, 19:00: The Cultural Map of the World, Explained

## Files
| What | File | Where in YouTube Studio |
|---|---|---|
| Video | `bulldozer_cultural_map_1920x1080.mp4` (9:20) | Create → Upload |
| Thumbnail | `thumbnail_1280x720.jpg` | Details → Thumbnail |
| Subtitles | `bulldozer_cultural_map_1920x1080.en.srt`, plus `.pt.srt` (Portuguese (Portugal)), `.de.srt` (German), `.ru.srt` (Russian) | Subtitles → Add language → Upload file → With timing |
| Dubbed audio | `bulldozer_cultural_map_1920x1080.pt.m4a`, `.de.m4a`, `.ru.m4a` (each 9:20, same timing as the video) | Languages → Add language → Add dub → upload the file. If the channel has no "Add dub" button yet, skip this step: viewers still get the translated subtitles. |

## Title
```
The Cultural Map of the World, Explained (Inglehart–Welzel, 63 Countries)
```
Backup titles for "Test & compare":
- `Where Does Your Country Sit on the World Values Map?`
- `How to Read the Inglehart–Welzel Cultural Map (World Values Survey)`

## Description
Paste the text below as is. In the PORTUGAL_QUIZ_URL line, put the link to the Portugal Short once it is out (30.11); if it is not out yet, delete that line.
```
The Inglehart–Welzel cultural map plots 63 countries from the World Values Survey (wave 7, 2017–2022) on two value dimensions: traditional vs secular, and survival vs self-expression. Here's how to read it, and where the extremes are.

📊 Interactive cultural map: https://azenha.ai/bulldozer/stories/cultural-map?utm_source=youtube&utm_medium=social&utm_campaign=culture
🔍 Explore both dimensions yourself: https://azenha.ai/bulldozer/explore/?bx=wvs-secular&by=wvs-emancipative&utm_source=youtube&utm_medium=social&utm_campaign=culture#bivariate
🎯 Guess the country from 5 numbers: PORTUGAL_QUIZ_URL
📱 BullDozer for iPhone: https://apps.apple.com/app/id6797664814?pt=129240922&ct=youtube_culture
🤖 BullDozer for Android: https://play.google.com/store/apps/details?id=ai.azenha.bulldozer&referrer=utm_source%3Dyoutube%26utm_medium%3Dsocial%26utm_campaign%3Dculture

Chapters
0:00 63 countries, two questions
0:30 What the World Values Survey is
1:30 How to read the two axes
3:00 The four extremes
5:00 USA vs Japan, Russia vs China
6:30 Find your own country
7:30 What this map can't tell you
8:30 Next: Hofstede's cultural dimensions

Extremes in WVS wave 7
• Most secular: Czech Republic
• Most traditional & most survival-oriented: Egypt
• Most self-expression: Germany

Sources
• World Values Survey, wave 7 (2017–2022): https://www.worldvaluessurvey.org
• Indices: Christian Welzel's secular values (SACSECVAL) and emancipative values (RESEMAVAL), country averages, 0–1 scale
• Data files used in the video: https://github.com/AzenhaAI/bulldozer (src/data/surveys)

Voice: Piper TTS, LibriTTS-R voice (CC BY 4.0). Charts and screen recordings: Azenha.AI.

#culturalmap #worldvaluessurvey #inglehart #dataviz
```

## Tags
`cultural map, inglehart welzel cultural map, world values survey, cultural map of the world, cultural values by country, inglehart welzel, secular values, self-expression values, how to read a dashboard`

## Settings
- **Audience:** not made for kids.
- **Category:** Education. **Video language:** English.
- **Altered or synthetic content:** No. The visuals are charts and screen recordings. The voice is TTS, which does not require the label.
- **Playlist:** "Cultural Map & Hofstede Dimensions (BullDozer)". If the playlist does not exist yet, create it with the description from `PLAN.md`.
- **End screen** (last 20 s, 9:00–9:20):
  - "Subscribe";
  - the Portugal Short, if it is out, otherwise "Best for viewer".
- **Cards:** at 6:30, a link to the Portugal Short.
- **Visibility:** Schedule for 1.12, 19:00 (Lisbon).

## After it goes live
1. **Pinned comment on the video:**
   `Portugal isn't in World Values Survey wave 7, so it's missing from this map. Where do you think it would land? Drop your guess for both axes (0–1) 👇`
2. **Pinned comment on the Portugal Short:**
   `How do countries differ in values, not just numbers? → <link to this video>`
3. **Music:** none in the video. If you want some, add it in Editor → Audio, quietly under the voice.

## Not promised
The last chapter, "Next: Hofstede's cultural dimensions", announces a video that does not exist yet; it is planned in `PLAN.md` for January. If you would rather not promise it, rename the chapter in the description to "8:30 What's next".

## Dubs (PT / DE / RU)
- **Voices:** Piper TTS, CC0: pt_PT tugão, de_DE thorsten-high, ru_RU dmitri. For the description: "Dubbed audio: Piper TTS (CC0 voices)".
- **Timing:** every sentence starts at the time of the English one, and none runs into the next.
- **Speed-up:** at most +14 % in Portuguese, +4 % in German and +8 % in Russian.
- **Spoken vs written text:** the dubs are voiced from a separate spoken version in which the numbers are written out (`src/dub/cm_{pt,de,ru}.json` → `say`). The subtitles keep the digits, e.g. "0,574".
- **Check:** whisper transcription of each track. The numbers in the spoken texts match the English. The Portuguese voice is the weakest at place names.
- **Rebuild:** `src/dub/cmdub.py [pt de ru]`.
