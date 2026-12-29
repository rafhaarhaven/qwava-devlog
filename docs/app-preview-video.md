# App preview video (App Store)

How the App Store preview videos are made before a release: one video per language (English, German, Spanish), recorded by a script in the Simulator, then converted for App Store Connect. Any chat that makes or changes the videos reads this file first.

## What App Store Connect accepts

- 886 x 1920, H.264 High, constant 30 fps, bt709.
- A silent AAC stereo track at 48 kHz. A recording without any audio track is rejected.
- 15 to 30 seconds. The script aims at about 29 seconds, so there is a margin.
- One file per language serves both Dynamic Island rows and the iPhone Duo.
- The conversion that gets there: "App preview videos (App Store)" in `tools/README.md`.

## How it is recorded

- A UI test in the `QwavaUITests` target of qwava-app plays the script below: every tap, swipe and wait, with the times from the table.
- `xcrun simctl io booted recordVideo` records the Simulator screen (iPhone 17) while the test runs.
- The test starts the app with launch arguments, debug builds only, as `-UITestMode` already does:
  - the app language (en, de, es), one run per language
  - a fixed Home order with the six decks below, so every run and every language shows the same decks
  - no who cards on Home, so position 5 is always a deck
- The questions inside the deck may differ between runs and languages. That is fine.
- The script lives in qwava-app; this file is the description. When they disagree, fix the one that is wrong, and keep both the same.

## The decks on Home, in this order

| Position | Key | English | German | Spanish | Role |
|---|---|---|---|---|---|
| 1 | `nextstop` | Next Stop | Nächster Halt | Próxima parada | first and last frame |
| 2 | `meetings` | Between Meetings | Zwischen Terminen | Entre reuniones | |
| 3 | `before` | Before Weekend | Freitagsgefühl | Ya es viernes | |
| 4 | `stillclose` | Still Close | Bis heute | Hasta hoy | the card that flips |
| 5 | `weeks` | Weeks Apart | Wochen später | Semanas después | the deck that opens |
| 6 | `brainfood` | Brain Food | Kopffutter | Para la mente | only its edge shows next to deck 5 |

## The script (about 29 seconds)

Move is how long the swipe, tap or animation takes; Hold is how long the screen stays still after it. Start is the second it begins.

| # | Start | Action | Move | Hold |
|---|---|---|---|---|
| 1 | 0.0 | Home, deck 1 on screen | | 1.0 |
| 2 | 1.0 | Swipe to deck 2 | 0.5 | 1.0 |
| 3 | 2.5 | Swipe to deck 3 | 0.5 | 1.0 |
| 4 | 4.0 | Swipe to deck 4 | 0.5 | 1.0 |
| 5 | 5.5 | Tap the info icon, the card flips | 0.5 | 2.0 |
| 6 | 8.0 | Tap again, the card flips back | 0.5 | 0.8 |
| 7 | 9.3 | Swipe to deck 5 | 0.5 | 1.0 |
| 8 | 10.8 | Tap deck 5, question 1 opens | 0.5 | 1.2 |
| 9 | 12.5 | Swipe to question 2 | 0.4 | 1.0 |
| 10 | 13.9 | Swipe to question 3 | 0.4 | 0.9 |
| 11 | 15.2 | Tap the heart on question 3 | 0.2 | 0.8 |
| 12 | 16.2 | Swipe to question 4 | 0.4 | 0.9 |
| 13 | 17.5 | Tap share, the share screen opens | 0.4 | 0.8 |
| 14 | 18.7 | Scroll down to the message | 0.6 | 1.0 |
| 15 | 20.3 | Scroll back up | 0.6 | 0.4 |
| 16 | 21.3 | Close the share screen | 0.4 | 0.4 |
| 17 | 22.1 | Swipe to question 5 | 0.4 | 0.9 |
| 18 | 23.4 | Tap the filter icon, the sheet opens | 0.4 | 1.2 |
| 19 | 25.0 | Close the filter sheet | 0.4 | 0.3 |
| 20 | 25.7 | Close the question, back on Home at deck 5 | 0.5 | 0.6 |
| 21 | 26.8 | Swipe back to deck 4 | 0.4 | 0.15 |
| 22 | 27.4 | Swipe back to deck 3 | 0.4 | 0.15 |
| 23 | 27.9 | Swipe back to deck 2 | 0.4 | 0.15 |
| 24 | 28.5 | Swipe back to deck 1, the video ends | 0.4 | 0.4 |

The video ends on the same deck it starts with, so it loops cleanly when the App Store replays it.

## Before every release

1. Check that the six decks still exist under the same keys, and that nothing new on Home sits before position 6.
2. Run the recording once per language.
3. Convert each file as in `tools/README.md` and check it with `ffprobe`: size, fps, the silent track, under 30 seconds.
4. Look at one frame of each video to confirm the language.
5. Name the files `qwava-preview-en.mp4`, `qwava-preview-de.mp4`, `qwava-preview-es.mp4`, in the release folder.

## Changing the script

Change the table here and the UI test together, then add up the new total with a script: it must stay under 30 seconds. A change of a few tenths in one row is enough to go over.
