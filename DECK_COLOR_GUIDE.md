# Deck Color Guide

How a chat works on deck colors with Raf, step by step. The rules and limits themselves are in `DECK_COPY_RULES.md`, section "Deck colors". Read that first; it wins if something here differs.

## Where things stand (28 December 2026)

- All 65 decks pass every color rule: front, back, outline, subtitle and spot. No two decks with a similar front have a similar spot.
- `tools/deck_colors_snapshot.csv` holds all agreed values. Do not reopen a deck unless Raf asks.
- What was done before: the fronts, backs and outlines were set first. Then every deck that failed got a new pair of text colors. The light limit for fronts went from 4.6 to 4.8 (17 decks became darker). Then the similar pairs were solved.
- 28 December, fronts: Raf found some lighter decks too pastel in the app. 25 fronts changed. Most became slightly darker, and the light limit now depends on the color: warm 4.8, cool 5.2, weak 5.4. The check script tests it. After that, seven fronts were moved apart where the darker decks had come too close (Networking Unplug greyer, Play & Nostalgia bluer, Berlin Unfiltered darker and more teal, First Date more purple, Dressed for It and The Story Behind greyer, Next Stop darker).
- 28 December, text colors: on the darker backs the spots looked too bright to Raf. Each spot of a changed deck went slightly darker in its own hue, back to the contrast it had before the back changed. 17 subtitles on the darker fronts got more color in their own hue, never more than their spot. Raf then asked for the lowest spot contrast to be 5.6; eight spots went a small step lighter for that.
- Open: #39 Team Sync has a subtitle and a spot that are almost the same color, and the subtitle is the darker one. It needs a new pair, three options as usual. #07 Weeks Apart also has a subtitle slightly darker than its spot. Raf has not decided on these two. #63 is solved.
- Not a written rule yet: the lowest spot contrast of 5.6. The rule still says 4.5. Ask Raf before a new spot goes below 5.6.

## The five colors of a card

| Column in the `decks` sheet | Cell of the first deck | What it is |
|---|---|---|
| `subtitle_color` | I2 | subtitle, on the front |
| `explanation_spot_color` | M2 | spot color, on the back |
| `explanation_background_color` | N2 | back |
| `card_background_color` | O2 | front |
| `card_outline_color` | P2 | outline |

`credits_color` (the big number) and the other colors belong to Raf. Never change them; when they differ in a new export, keep his value and mention it.

## Start of a color task

1. Ask for the newest `decks.csv` and, for new hues, the full size Figma screenshot of the cards.
2. Run both checks: `python3 -I tools/check_deck_colors.py decks.csv` and `python3 -I tools/check_text_colors.py decks.csv`.
3. Compare the export with the snapshot. Report the differences in a few lines.
4. Name what fails and how many decks it is, then start with the first one.

Work on similar fronts one after the other, so the new colors are chosen against each other.

## One deck at a time: three options

Look at the image of the deck, test the hues, then send three pairs of subtitle and spot. No image in the message. Raf tries them in Figma, answers with a letter and "next". Then confirm the pick with both hex values and send the next deck.

Each deck has this form:

- Heading: number and title.
- One or two sentences: what fails, or which pair is too similar. For a pair, say which of the two decks changes and why.
- Front and back hex.
- Table: Option, Subtitle (front), Contrast, Spot (back), Contrast. For a pair, add the distance to the other deck.
- Short bullets: the front, the back, the similar decks, the weak points of every option, the hues left out and why.
- One clear pick with its reason, then the question: A, B or C?

How to choose:

- **The pick has to fit the goal.** If the goal is to separate two decks, never recommend the option that separates them least.
- The hue comes from the image: an object, the light, the outline of the drawing. Say which.
- The three options are three different hues, not three versions of one.
- Calm spots work best: strength 15 to 24. Raf found 25 too strong on a dark back.
- Aim for a distance above 8 from the spots of all decks with a similar front.
- A spot close to that of a deck with a clearly different front is fine. Name it as a weak point.
- On light fronts (contrast below about 5.2) the subtitle must be very pale. On dark fronts it can carry clear color.
- Contrast on dark backgrounds can look lower than its number. The rule stays at AA; Raf decides by eye between the options.
- When Raf changes a value himself, check it against the limits and offer the nearest value that passes.

For a pair, first ask which deck should change if both could. Raf may prefer the other one.

## When a front changes

Give front, back and outline together. Recheck the subtitle and spot of that deck, and the distance to every other front (not below 4).

## Seeing all decks

`python3 -I tools/deck_colors_order.py decks.csv order.png` draws all decks in one continuous order, without groups or breaks. Raf wants pure color fields here, never the cards with their images.

## Values into the sheet

Claude never edits the sheet. Send one CSV per column, or one for back, front and outline together (they sit next to each other):

- 65 rows in deck order, no header, one new and unique file name each time.
- Unchanged decks keep their exact text.
- Say the sheet (`decks`) and the cell to paste at (table above). Check the cell against the export first; a new column moves it.

Raf pastes, exports again and sends the file. Compare every cell with what was agreed, run both checks, then replace the snapshot.

## Values into the apps

The colors reach the apps through `decks.json`, `de_decks.json` and `es_decks.json`. How to build them, also from the `decks` sheet alone, is in `tools/README.md`. The colors are the same in all three languages.

- iOS: `Qwava/Qwava/`, the three names as they are.
- Android: `assets/decks.json`, `assets/de/decks.json`, `assets/es/decks.json`.
- Server: `decks.json`, `de/decks.json`, `es/decks.json`. The apps load them at launch, so an upload is live without an app update.

## A new deck

1. Front from a main color of the image, inside the limits for new decks. Name the nearest deck and its distance.
2. Back and outline from the front.
3. Three pairs of subtitle and spot, as above.
4. Both checks on the whole sheet with the new row in it.
5. Add the deck to the snapshot when Raf confirms.
