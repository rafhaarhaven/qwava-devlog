# Qwava Who Question Rules

The single source of truth for writing who questions. Read this before writing or editing any of them. It sits alongside `QUESTION_WRITING_RULES.md`, `GERMAN_COPY_RULES.md` and `SPANISH_COPY_RULES.md`, which still apply: this file only records what is different. A chat that has read these files needs no handover.

Started 22 December 2026, with the first set (Years Apart). The rules grow with the work: every rule added and every trap caught goes in here.

## What a who question is

A prompt that brings one person to mind. It is not a conversation question: nobody answers it out loud. The user reads it, a face comes up, and the next step is a question from a deck sent to that person.

Who questions belong to Gentle Spark, the layer that gives the user a small trigger before a send. Their first place is the who cards in the Home carousel. Where they show, how often, and what the card looks like are product decisions and live on the Notion page "Gentle Spark, Evolution". This file is about the text only.

## The pool

- Every who question belongs to one deck and is about people related to that deck's theme.
- State on 24 December 2026: 606 questions for 64 of the 65 decks, in all three languages. The first pool (22 December) had 461; a second pass on 24 December added 145 across 58 decks, most of all to the small ones. First Date has none on purpose.
- Size per deck: 15 for the five reconnecting decks (Weeks Apart, Years Apart, Back Again, Still Close, Old Classmates), 10 to 13 where a theme brings up many people, 8 to 10 for most. No deck with who questions has fewer than 6; Unwritten Rules, Good Nights and No Right Words have 6.
- Why the small decks were filled up: a sent or "Not for me" question is retired for good, so a deck with 3 to 5 runs dry first.
- A weak who question teaches people to swipe past all of them, so no filler. A small set is better than a padded one.
- A new deck gets its who questions together with its other content, 5 or more where the theme carries them.
- The pool has to be big enough to rotate for about a year.

## The rules

1. **Always a positive memory.** The person comes up through a good moment, never through a loss, a fight or something left undone.
2. **Fits its deck.** The person is related to the deck's theme.
3. **Reconnecting is welcome.** A who question may bring up someone the user would like back in their life.
4. **One face, not a category.** A concrete moment ("stayed out way longer than planned") brings up one person. "A friend you miss" brings up nobody, or guilt.
5. **The answer is always a person.** Never a place, a thing or a story.
6. **About them, never about what the user did not do.** No "haven't", "forgot", "lost touch", "should", "meant to". This is the guilt line.
7. **A person the user can still write to.** Avoid prompts that mostly bring up someone who has died (grandparents, "who taught you...") or a former partner ("first crush"). A warm memory with nobody to send to does not end in a send.
8. **Almost everyone has an answer.** Most of the pool works for anyone. A question that needs something not everyone has (siblings, children, a partner, a pet, a sport) is allowed, but it must carry a key in the `requires` column. See "Requirements" below.
9. **Stands alone.** It works without the deck name next to it, so the same pool can feed other places later.
10. **Mixed shapes inside a set.** See the shapes below. Five questions of the same shape feel like one question.
11. **Check shapes across the whole pool too.** The same opening in many decks reads like a formula. "Who did you last" (42), "Who would you love" (31), "Who do you want" (22) and "Who comes to mind" (15) are the most used in the first pool; prefer other openings for new ones. Two questions may share a sentence pattern when they ask about something different (Raf: "strong" and "generous" are two different qualities).
12. **Same craft as the deck questions.** Written for the ear, at or below the current library average length (recomputed by script from `questions.json`, 64.5 in December 2026), never over 86 characters, one sentence, one question mark, no dashes, straight apostrophes, no banned words, no duplicate of an existing question.

## The shapes

Each shape finds a different person. The value goes in the `shape` column.

- `last`: the last time something happened. "Who did you last hug hello after years of not seeing each other?"
- `first`: who was there first, or always. "Who did you love seeing every day ten years ago?"
- `still`: who is still there. "Who could you call after years and pick up where you left off?"
- `would`: who you would love to see, call or meet. "Who would you love to run into by accident this week?"
- `trigger`: something brings them to mind. "Who comes to mind when you scroll way back in your photos?"
- `only`: the one person who knows or does a certain thing. "Who knows a version of you that nobody around you now has met?"
- `gave`: what someone gave you just by being there. "Who made an ordinary year one of your favorites?"

A set of 10 uses at least five shapes, and no shape more than three times. A new shape is fine when a question fits none of these; add it here first.

## Traps from the first pool

- **Songs, sleep, good morning messages and dates** pull towards a partner or a former partner. Turn the scene towards friends: dancing, sleepovers, a concert ticket.
- **Recipes, old photos, gifts and family tables** can bring up someone who has died. Prefer the present tense ("who do you call when", "who still").
- **Hard topics** (Real Resilience, Shared Struggles, No Right Words): the line is about the person who helped or could use a kind word, never about what happened.
- **Work decks:** the colleague, never the job itself.
- **Gendered nouns in German and Spanish** (friend, colleague, classmate, best friend): rewrite with "who", "from an old job", "from school" or "friendship".
- **Spanish regional double meanings:** `desde la otra acera` is slang in Spain; use `desde el otro lado de la calle`.

## Requirements

Added 22 December 2026. Raf's example: he has no siblings, so a question about siblings brings nobody to mind and should never reach him.

- `requires` holds one short key when a question only works for users who have or do a certain thing. Empty means anyone can answer.
- Starting list of keys: `siblings`, `children`, `partner`, `pet`, `plays_sport`. Add a key here before using a new one.
- Tag while writing, when it is clear what the question assumes. Tagging later means rereading the whole pool in three languages.
- The apps do nothing with the key yet. Until they do, a tagged question is not shown to anyone, so nobody gets a question they cannot answer.
- This is for a single question. When a whole deck only fits some users (the solo founder deck), no key is needed per question: the planned "not for me" tap on the card hides that deck's who questions. That rule lives in the app and is defined in a Development chat; the idea is on the Gentle Spark page.
- Sibling Stories (`siblings`) is the one deck where every question carries a key, because every question needs a sibling. Its lines never say "which of your siblings", since many people have only one.
- First Date gets no who questions: they would bring up a date, a crush or a former partner (rule 7).
- Keep tagged questions the exception. A deck's set must still work without them.

## Languages

All three languages are written in the same step, deck by deck (decided 22 December 2026, after a test with Years Apart; before that the plan was English first). A who question without its German and Spanish is not done; set `de_status` and `es_status` to `done`.

- German and Spanish follow their own rules files. They are written from the English, for the same face, not word for word: the warm detail has to survive.
- "Who" is gender neutral in both, but it changes form: `wer`, `wen`, `wem`, `wessen` in German; `quién`, `a quién`, `con quién`, `de quién` in Spanish. Adjectives about the user still follow the gender rules.
- Length: never over 86. The German and Spanish library averages (59.5 and 61.0 in December 2026) are the aim; a line may run longer when the meaning needs it.
- Vary the opening inside a set in every language. English "comes to mind" twice became `Wer fällt dir ein` and `An wen denkst du`, `¿Quién te viene a la mente` and `¿En quién piensas`.
- Raf reads all three languages and judges the tone by ear. The script cannot check whether a line sounds like a person.

## Where the content lives

A tab `who_questions` in the content Google sheet, with these columns in this order:

`who_id, deck_key, text, shape, text_de, text_es, de_status, es_status, requires`

- `who_id` is `who_<deck_key>_<number>`, two digits (`who_years_01`). Continue from the deck's highest number. Never renumber or reuse an id; the apps remember which ones a user has seen.
- `deck_key` is the same key as in every other sheet.
- `de_status` and `es_status` are `done` once that language is written.
- `requires` is empty for most rows. See "Requirements" below.
- Rows are grouped by deck, in deck number order, and by id inside a deck. The apps find rows by `deck_key`, so the order is only for reading the sheet.
- Left out on purpose: a paired deck question (the app can pick one from the deck) and any display numbers (those are rules in code).

The apps will read `who_questions.json`, `de_who_questions.json` and `es_who_questions.json`, each row with `who_id`, `deck_key`, `text`, `shape` and `requires`. `tools/build_content.py` builds and checks them when `who_questions.csv` is in the CSV folder (since 22 December 2026, see `tools/README.md`). A new `shape` or `requires` value has to be added to the `ALLOWED` list in that script too. The apps do not load the files yet; that is work for a Development chat.

Claude never edits the sheet. Claude delivers CSV rows in the column order above, Raf pastes them and sends the export back for a check. One CSV per batch of four decks, named after the deck numbers (`who_questions_29_to_32.csv`), rows in deck order. No header row: the file holds only the rows, ready to paste under the last row of the tab.

## The script check

Run it on every new who question before anything is shown:

1. Length against the current library average and the 86 ceiling.
2. One question mark at the end, no dashes, no curly quotes, no double spaces.
3. Banned words.
4. Duplicates against all of `questions.json` and against every who question already written.
5. Ids in the right format and continuing in order.
6. Shape values from the list above, and the shape mix per deck. `requires` empty or a key from the list.
7. German and Spanish: the same form checks, plus one `¿` and one `?` in Spanish, accents on question words, the banned words, and the regional and gender watch lists from the Spanish rules.
8. The widest word in every language, by the player width rule in `GERMAN_COPY_RULES.md`: never over 327 points, a second look above 315. This check was missing for the first pool, and eight words had to be fixed afterwards.

## Working style

- Present a deck's set in the chat first, then deliver the CSV once Raf agrees.
- Say which questions you doubt and why.
- Work deck by deck.
