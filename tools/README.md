# Tools

## build_content.py: the content export

Turns the Google sheet exports into the content files the apps load, checks them first, and reports what changed compared to the live files. It never changes the sheets or the live files; it only writes into the output folder.

### What Raf exports

One CSV per sheet tab, exported as it is, with these names:

- `decks.csv`
- `deck_filters.csv`
- `deck_labels.csv`
- `questions.csv`
- `follow_ups.csv`
- `messages.csv`
- `decksfav.csv`
- `who_questions.csv` (optional: without it the who question files are not built and everything else is built as before)

German and Spanish live in the same sheets, in the `_de` and `_es` columns. Any column named `FIELD_de` or `FIELD_es` is used for that field in the German or Spanish file. Spanish is built only once the questions sheet has a `question_es` column; without it the build is English and German exactly as before.

### How a chat runs it

1. Put the CSVs in one folder, for example `csv/`.
2. Have a read only clone of the iOS repo (`qwava-app`); the live files are in `Qwava/Qwava/`.
3. Run:

```
python3 -I tools/build_content.py csv out /path/to/qwava-app/Qwava/Qwava
```

4. Send Raf the printed report first, then the files from `out/`.

The live folder is the last state pushed to GitHub. If Raf has content in Xcode that is not pushed yet, the change report compares against the older state; say so.

### Only the decks sheet changed

For a change that touches only the `decks` sheet, such as new colors, `decks.csv` alone is enough. Run this from the repo root; it uses the script's own functions and writes `decks.json`, `de_decks.json` and `es_decks.json`:

```
python3 -I - csv out /path/to/qwava-app/Qwava/Qwava <<'PY'
import os, sys
sys.path.insert(0, "tools")
import build_content as b
src, out, live = sys.argv[1:]
rows = b.read_csv(src, "decks")
keys = [r["deck_key"] for r in rows]
bad = [(r["deck_key"], c) for r in rows for c in r if c.endswith("_color") and not b.COLOR.match(r[c])]
bad += [(r["deck_key"], f + s) for r in rows for f in ("title", "subtitle", "description", "explanation") for s in ("", "_de", "_es") if not r[f + s].strip()]
bad += [n for n in ("deck_filters", "deck_labels", "questions") if {x["deck_key"] for x in b.read_live(live, n)} != set(keys)]
if bad or len(keys) != len(set(keys)):
    sys.exit(f"Not built: {bad or 'duplicate deck_key'}")
os.makedirs(out, exist_ok=True)
b.write_json(out, "decks", b.deck_entries(rows))
for code in ("de", "es"):
    b.write_json(out, code + "_decks", b.deck_entries(rows, code))
print(*sum(b.changes(out, live), []), sep="\n")
PY
```

A new deck, or a change in any other sheet, needs the full export.

### What it builds

`decks`, `decksfav`, `deck_filters`, `deck_labels`, `questions`, `follow_ups`, `messages`, `who_questions` (when its CSV is there), and the `de_` and `es_` twin of each except `deck_filters`. In `es_questions` and `de_questions`, `deck_name` is the translated deck title. Same format as the live files: json, 1 space indent, UTF 8, trailing newline. On the November 2026 sheets it rebuilt all 13 live files byte for byte.

### The columns added in January 2027

All of them are optional: a sheet export without them builds exactly as before.

- `deck_filters`: `match_how_met`, `match_interests`, `match_distance`, `general`, `match_rhythm`. With these the script builds `person_matching.json` (version 4) into the output folder: which decks each person setting unlocks, in deck order, plus the general pool and a new `rhythm` section. Before, that file was written by hand. It ships inside both apps, so the built file replaces the bundled one in the iOS and the Android project and reaches users with the next app release.
- `deck_filters`: `person_closeness` goes into `deck_filters.json` as one more field per deck. The apps ignore it until they learn to read it.
- `decks`: `keywords`, `keywords_de`, `keywords_es`. Every deck in `decks.json`, `de_decks.json` and `es_decks.json` gets a `keywords` list in its own language. The apps ignore it until search and the deck back use it.

The rules for what goes into these columns are in `DECK_COPY_RULES.md` (keywords and their families) and on the Notion page Smarter deck recommendations (the match columns and what the apps still need).

### Blockers and warnings

Blockers stop the build and nothing is written. Fix them in the sheet and export again:

- colour codes that are not `#` plus six hex digits (decks and labels)
- missing ids, titles, question text, or German or Spanish text
- duplicate deck keys, question ids, follow up ids, message ids, or a tag twice on one deck
- a deck missing from deck_filters or deck_labels, or one there that is not in decks
- a question, follow up or person matching entry pointing to a deck or question that does not exist
- values outside the allowed lists (depth, vibe, audience, closeness, category, recommend, tier, message fields)
- follow up ids not starting with `fu_`
- match columns: a value that is not one of the person settings, `general` other than `yes` or empty, a `person_closeness` that is not a closeness level
- keywords: a dash, or a deck with English keywords and none in German or Spanish
- who questions: a duplicate id or text, an id that is not `who_<deck_key>_<number>`, a deck that does not exist, a missing translation, a `shape` or `requires` value outside the list, a dash, a text without exactly one question mark at the end (Spanish also one `¿`)
- dashes in questions and follow ups (every language) and in German and Spanish messages

Warnings are listed, the build goes ahead, and Raf decides:

- new questions over the English, German or Spanish average (computed from the sheet every run)
- widget eligible questions over 78 characters
- a question without both of its follow ups
- German or Spanish status (`de_status`, `es_status`) not `done`
- dashes in English share messages
- a decksfav colour that is not a code (it uses `white`)
- who questions over 86 characters, or with a German or Spanish status not `done`
- `who_questions.csv` missing although the live folder has the file
- keywords: a deck with none, a set that is not six, a keyword over 16 characters or twice in one set, a keyword on more than six decks, a keyword that only this deck has and that is already in its own title, subtitle, description or explanation
- a deck with `recommend` never that still has match values, or a `person_closeness` outside the deck's own closeness levels

Not checked here: word width in who questions. It needs the app font, so the chat that writes them checks it (`WHO_QUESTION_RULES.md`).

### Change report

After the build it lists, per file, what is new, removed or edited compared to the live files, in every language, with the old and new text for every edited field, and whether the order changed.

### Changing the script

New fields, sheets or rules go into the script in a Decks chat, tested against a fresh export: the build of an unchanged export must still match the live files byte for byte.

## store_screenshots.py: the App Store screenshots

Turns the exports in a release folder into the files App Store Connect accepts. Raf designs each screen once; the script makes the rest. It never changes the `Originals` folder.

### What Raf exports

One PNG per screen into `Originals` inside the release folder (Dropbox, `Qwava_app/Qwava-Material/01 App/Appstore/AppstoreNN/Originals`), named:

- `qwava-EN-01.png` for iPhone, 1320 x 2868
- `qwava-EN-ipad-01.png` for iPad, 2064 x 2752
- `qwava-EN-duo-01.png` for the iPhone Duo closed, 1398 x 2034
- `qwava-EN-duo-open-01.png` for the iPhone Duo open, 2853 x 2007

`EN`, `DE` and `ES` are the languages. Illustrator adds one pixel to the width or height when the artboard does not sit on whole pixels; the script cuts it off.

### How a chat runs it

1. Ask for access to the release folder on Raf's Mac. Writing the finished files there needs Raf's yes in that chat.
2. Check first, and send Raf the report before anything is written:

```
python3 -I tools/store_screenshots.py /path/to/AppstoreNN
```

3. With blockers, stop. Raf fixes the exports, then check again. Never build a set that has to be built twice.
4. With no blockers:

```
python3 -I tools/store_screenshots.py /path/to/AppstoreNN build
```

5. Open one finished file and look at it, then tell Raf how many files were written.

### What it writes

Next to `Originals`, under the same names: every screen at its exact size, without the alpha channel (App Store Connect rejects it), and for each iPhone screen a second file `_MediumDisplays` at 1206 x 2622 for the required medium display row. iPad and Duo need one size each.

### Blockers

- a screen missing in one language that another language has
- a name that does not follow the pattern
- a size that is not the expected one, or more than one pixel over
- real transparency
- a flat grey band at the bottom or right edge, which means the artboard sits off the artwork

Removing the alpha channel and the extra pixel is the normal job and is not reported.

Not covered: the Play Store images. Check them by hand: 24 bit PNG or JPEG without alpha, the feature graphic exactly 1024 x 500.

## App preview videos (App Store)

Raf records each preview in the Simulator (iPhone 17), one per language. A raw recording is always rejected: it has no audio track, an sRGB colour tag, a variable frame rate and the wrong size. A chat converts it in two passes, decoding to raw video first so the sRGB tag is dropped:

```
ffmpeg -i IN.mp4 -vf "fps=30,scale=886:1920:flags=lanczos,setsar=1" -pix_fmt yuv420p -f rawvideo - | \
ffmpeg -f rawvideo -pix_fmt yuv420p -s 886x1920 -r 30 -i - -f lavfi -i anullsrc=r=48000:cl=stereo \
  -c:v libx264 -preset slow -crf 18 -profile:v high -level 4.0 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 128k -ar 48000 -ac 2 -shortest -movflags +faststart OUT.mp4
```

Check with `ffprobe`: 886 x 1920, H.264 High, 30 fps constant, bt709, a silent AAC stereo track at 48 kHz, 15 to 30 seconds. Then look at one frame to confirm the language.

- One file serves both Dynamic Island rows.
- The iPhone Duo takes the same 886 x 1920 file. A Duo recording has a wider shape and can't be used.
- Name the results `qwava-preview-en.mp4`, `-de`, `-es`, in the release folder.

## Deck colors

- `check_deck_colors.py`: front, back and outline of every deck. `python3 -I tools/check_deck_colors.py decks.csv`
- `check_text_colors.py`: subtitle and spot of every deck, and the similar pairs. `python3 -I tools/check_text_colors.py decks.csv`
- `deck_colors_order.py`: all decks as color fields in one continuous order. `python3 -I tools/deck_colors_order.py decks.csv order.png`
- `deck_colors_snapshot.csv`: the last agreed colors.

How to use them in a chat: `DECK_COLOR_GUIDE.md`.
