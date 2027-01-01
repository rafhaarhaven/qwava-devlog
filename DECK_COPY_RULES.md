# Qwava Deck Copy Rules

The single source of truth for writing deck titles, subtitles, descriptions, explanations, search keywords, and personalization labels. Read this before writing or editing any deck-facing text. `decks.json` and `deck_labels.json` (served from the CDN) are what the app actually reads; Raf applies edits to them manually. For question writing, read `QUESTION_WRITING_RULES.md` instead.

## Where each text lives

The front of a deck card shows the title, subtitle, and description together on one screen. The back shows the explanation plus the attribute lines (audience, closeness, vibe, depth, categories). A personalization label is a small colored pill that can appear on the card at certain times or situations.

## Title

- 2 to 4 words, no punctuation.
- Character budget: most titles sit between 9 and 16 characters. 17 is the practical ceiling. Anything at 18 or more breaks layouts and gets renamed (this happened to "Unfinished Business", 19 characters, renamed to "Left Unfinished").
- Read it aloud. It should sound like something you would say when handing the deck to a friend.

## Subtitle

- One short sentence ending with a period.
- 22 to 25 characters. 27 is the hard ceiling.
- Sets the mood in one breath. Example: "Building it all alone."

## Description

- One sentence ending with a period.
- 57 to 62 characters. 65 is the hard ceiling.
- Use the comma list structure: "X, Y, and Z" with three concrete nouns or noun phrases. Example: "Cold drinks, slow plans, and everything the heat changes."
- Mobile line wrap: avoid a long word landing at the start of the second line. Check how it breaks on a narrow screen and reorder if needed.

## Explanation (back of card)

- Exactly two sentences, 120 to 160 characters total.
- First sentence frames the theme, second says who or what the deck is for.
- Example: "Some days are too hot for anything but good company. Easy questions for shade, cold drinks, and afternoons that move slowly."

## No repetition on the front

Title, subtitle, and description appear together, so no meaningful word may repeat across them. "Hot Day" with subtitle "For when it's really hot" fails; "Around the Table" with description "family tables" fails. The explanation is on the back, so it may reuse front words freely.

## No dashes, anywhere

No hyphens and no em dashes in any deck text or label. Use commas, or reword.

## Personalization labels (deck_labels.json)

- 2 to 3 words, short enough to sit next to the deck number without touching it. "Builder's Weekend" was too long on a two digit deck number and became "Build Mode".
- Title case for every significant word: "Treat Yourself", not "Treat yourself".
- Unique within a trigger group. If three decks can appear together on a Friday, only one may say "Friday Pick"; the others need their own labels. Generic "X Pick" is fine once per group, at most.
- Playful and inviting, never pushy or guilt based. Re-engagement labels especially: "Still Here" and "Getting Dusty" work because they are warm and a little funny, not nagging. Nothing in Qwava punishes the user.
- Priorities within a tag start at 1 and run consecutively with no gaps and no duplicates. Priority 1 wins the carousel slot.

## Deck colors

The front color is the calm base; all decks should feel like one family. Check every new or changed color with `python3 -I tools/check_deck_colors.py decks.csv` before presenting it. How a chat works on colors with Raf, step by step, is in `DECK_COLOR_GUIDE.md`.

- Front (`card_background_color`), light: contrast with white up to 9.5 for existing decks, up to 8 for new decks. How light a front may be depends on its color, because a light front with a cool or a weak color looks pastel next to its image and too bright in dark mode:
  - Warm fronts with clear color (red, orange, brown, yellow, olive; hue in Lab from 20 to 110, strength 20 or more): contrast 4.8 or more.
  - Cool fronts (green, teal, blue, violet, magenta, pink; every other hue): 5.2 or more.
  - Weak fronts of any hue (strength below 20): 5.4 or more.
- On a lighter front the subtitle has to be almost white to pass AA (4.5). At 4.8 yellow, lime and mint subtitles keep visible color; pink, coral and light blue stay almost white until about 5.2.
- A front that looks pastel has two causes, too light or too little color. Try a darker version first and keep the hue; more color often runs into a neighbor deck. A front that is light and very strong (No Right Words, Before Weekend) gets darker and a touch calmer.
- Front, saturation: S in HSB from 30 to 70.
- Front, visible strength: chroma in Lab (root of a² + b²) not above 55. S in HSB misses it: magenta with S 70 looks far stronger than brown or teal with S 70.
- No exceptions: every deck is inside every range. A new or changed color has to pass all of them before Raf sees it.
- Front, hue: comes from a main color of the deck image, never from a small detail and never from a formula. If the image has no free main color, say so.
- No two fronts look alike. Color distance (CIEDE2000): below 4 is almost the same, 4 to 6 is similar, above 6 is clearly different. With every option, name the nearest deck and its distance; a change must not create a pair below 4.
- Aim for more than 6 while there is room. 4 to 6 is allowed when the nearest deck and its distance are named. The distance counts lightness and saturation as well as hue, so when a hue is taken, move the lightness or the saturation first. Rough room inside the ranges: about 110 colors at a distance of 6, about 280 at 4, so with many more decks 6 cannot hold for every pair.
- Back (`explanation_background_color`): the front mixed with 27 percent black, each RGB channel times 0.73. Accepted range 22 to 32 percent.
- Outline (`card_outline_color`): the front mixed with white until it is 20 steps lighter in L*. Accepted range 18 to 22.
- Subtitle (`subtitle_color`), on the front: passes AA, contrast 4.5 or more. It is always lighter than the spot (the check tests it) and can be almost white on the lightest fronts.
- When a front and its back get darker, the text colors follow: the spot goes slightly darker in its own hue, back to the contrast it had before, and the subtitle takes more color in its own hue, never more than the spot.
- Spot (`explanation_spot_color`), on the back: readable and calm, contrast from 5.6 to 8. Below 5.6 the spot looked too weak next to the other decks (Raf, 28 December 2026). Visible strength (chroma in Lab) from 8 to 30. Same hue as the subtitle, darker and with more color. For a new spot aim for a strength of 15 to 24; 25 already looked too strong on a dark back.
- Never the same color for subtitle and spot: one of them would be too bright or fail AA.
- Two decks with a similar front (distance below about 8) do not get similar subtitle and spot colors. The limit for the spots is a distance of 6; for a new one aim for more than 8. The list of similar pairs in the text color check has to be empty. The hue is free and comes from the image or the topic.
- Check both text colors with `python3 -I tools/check_text_colors.py decks.csv`. For one new pair add the deck number and the two colors; it also shows the decks with the closest fronts.
- New text colors come as three pairs of subtitle and spot per deck, in three different hues, with hex and contrast, no image, and one clear pick that fits the goal. Raf tests them in Figma, whose AA check gives the same numbers.
- When a front changes, back and outline are recalculated with it, and Raf gets all three values together.
- When a range changes, decks move in proportion to how far out they are. Never push them all to the same edge value.
- Show new front colors on the card with the real image, old next to new, with the hex. Raf tests them in Figma before the CSV is made.
- The last agreed colors of all decks are in `tools/deck_colors_snapshot.csv` (number, title, back, front, outline, subtitle, spot). Compare a new export with it first, and replace it whenever Raf confirms new values in the sheet.

## Search keywords (decks sheet)

Each deck has six search keywords per language, in the columns `keywords`, `keywords_de` and `keywords_es` of the `decks` sheet, separated by a pipe. They let the search find a deck by words that are not in its copy, and they are shown on the back of the deck under the explanation (decided 1 January 2027), so they also tell the reader more about what the deck is for.

- Six per deck and language: up to two family words and at least four own words (see Keyword families below).
- Words people would type into search, one or two words each.
- An own word is never a word that is already in that deck's title, subtitle, description or explanation in the same language; the search finds those anyway.
- A word from a category name is allowed when the deck should lead for it: a category is shared by many decks, a keyword belongs to one, and a keyword match ranks above a category match. Example: "relationship" on Still Curious.
- Not translations: each language gets the words its speakers use.
- A mix per deck: who it is for, the situation, and other words for the topic.
- No keyword that promises something the deck is not.
- Every keyword reads well as a tag on the card: it finishes the sentence "this deck is about" or "this deck is for". A search phrase like "how are you" fails this.
- No keyword longer than 16 characters, so six fit on the back in every language.
- Nothing the deck would not say about itself out loud. "second date" on a deck that is also for new friends and colleagues fails this.
- Normal spelling per language, so German nouns keep their capital letter. No dashes.
- Check every set with a script: six entries, no repeat inside the set, no own word found in the deck's own copy, none over 16 characters, every family word spelled exactly as in the list, no own word that is a family word or a form of one.

### Keyword families

Keywords are not unique per deck. A family word is a keyword shared by a small group of decks that belong together more closely than a category says (decided 1 January 2027). It lets one search show the whole group, and later a tap on a keyword can show the other decks that carry it.

- A family has two to six decks. With more it turns into a category again; split it.
- A deck carries at most two family words. A deck with no honest family gets none; never force one.
- Family words come from the fixed list below and are spelled exactly the same on every deck. A new family is added to the list first.
- An own word is never a family word or another form of one ("icebreaker" next to the family "icebreakers").
- German and Spanish have their own family words, found the same way as titles, not translated one to one.

Exceptions, and how to add one:

- A family word stays on the card even when it is already in that deck's copy ("family" on Growing Up, "weekend" on Before Weekend). Without it the family breaks.
- A word from a category name is allowed as a keyword when the deck should lead for it.
- A new exception is written here with its reason and one example before it is used, so the next chat does not have to guess.

The families (English):

- catching up: Weeks Apart, Months Apart, What a Year, Weekend Debrief
- reconnecting: Months Apart, Back Again, Years Apart
- dating: First Date, Tell Me More
- old times: Old Classmates, Old Colleagues, Still Close, Play & Nostalgia, Then vs Now
- family: Growing Up, Sibling Stories, Around the Table, Before I Was Born
- generations: Before I Was Born, Your Age, My Age
- work life: Career Journeys, Between Meetings, Team Sync, Creative Collab, Old Colleagues
- founders: Ideas & Ventures, Startup Talk, Founding Solo
- abroad: Across the Map, Crossing Borders
- travel: Next Stop, Lisbon First Time, Crossing Borders
- city life: Lisbon First Time, Berlin Unfiltered, Local Secrets
- icebreakers: Hot Takes, Tiny Theories, The Story Behind, Hidden Talents, Networking Unplug, Shared Struggles
- weekend: Before Weekend, Weekend Debrief, Out Tonight
- game night: Your Move, Play & Nostalgia
- deep talk: Real vs Ideal, Turning Points, Real Resilience, Sliding Doors, Left Unfinished, Future Me
- routines: The Morning, Good Nights, At Home, Digital Life, Everyday Joys
- pop culture: Press Play, Movie Nights, Brain Food
- free time: Off the Clock, Game On, Your Move
- seasons: The Quiet Season, The Long Days, Hot Day
- rest: Slow Down, Crowd or Quiet, Good Nights
- hard times: No Right Words, Real Resilience
- celebrations: Make a Wish, Around the Table

The family words in all three languages (English, German, Spanish). All 70 decks have their keywords since 1 January 2027:

- catching up, Was gibt's Neues, ponerse al día
- reconnecting, Wieder melden, retomar contacto
- dating, Dating, citas
- old times, Alte Zeiten, viejos tiempos
- work life, Berufsleben, vida laboral
- abroad, Ausland, en el extranjero
- founders, Gründen, emprender
- travel, Reisen, viajes
- deep talk, Tiefe Gespräche, charla profunda
- icebreakers, Eisbrecher, rompehielos
- routines, Routinen, rutinas
- hard times, Schwere Zeiten, momentos duros
- game night, Spieleabend, noche de juegos
- weekend, Wochenende, fin de semana
- seasons, Jahreszeiten, estaciones
- city life, Stadtleben, vida de ciudad
- pop culture, Popkultur, cultura pop
- free time, Freizeit, tiempo libre
- family, Familie, familia
- rest, Erholung, descanso
- celebrations, Feste, celebraciones
- generations, Generationen, generaciones

Read a deck's copy again before giving it a family word: Shared Struggles sat in "hard times" in the first list, but it is a light deck about everyday annoyances and moved to "icebreakers". Cultural Bits left "abroad" for the same reason: it is about where you come from, not about living in another country. Game On left "game night": it is about sport, and stays in "free time". Your Age, My Age left "family": it is also for a student or a younger colleague, and keeps "generations".

No family yet: Cultural Bits, Unwritten Rules, Shifting Roles, Food, Simply, Dressed for It, Worth It, Still Curious. "couples" becomes a family when a second deck for partners exists.

## deck_key naming

One lowercase word, no separators of any kind: `localsecrets`, `firstdate`, `aroundthetable`. The key is permanent once shipped, so choose it to survive a title rename (the deck "Left Unfinished" still uses key `unfinished`).

## Attributes (deck_filters.csv)

- `audience`: pipe separated from `couple|small_group|large_group`.
- `closeness`: pipe separated from `just_met|kind_of_familiar|close_friends`. Think about the real situation: a deck for strangers who share a situation (solo founders at an event) can be `just_met` even if its questions go deep.
- `category`: 2 to 4 values from the 8 category codes.
- `depth_default`: which depth levels are on when the deck first opens. This drives question targets: at least 15 questions per depth level overall, and 20 or more for each level in the default. A 60 question deck with default `medium|deep` wants roughly 15 light, 25 medium, 20 deep.

## Working style

- Give at most two options when a decision is needed, with a clear recommendation.
- Verify every character count with a script before presenting. Never eyeball it.
- Present copy in the chat for approval first; Raf applies approved text to the JSON files manually.
