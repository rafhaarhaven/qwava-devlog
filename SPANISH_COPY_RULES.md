# Qwava Spanish Copy Rules

The single source of truth for the Spanish version of Qwava. Read this before translating any deck copy, question, follow up, message line or UI string. It sits alongside `QUESTION_WRITING_RULES.md` and `DECK_COPY_RULES.md`, which still apply: this file only records what is different in Spanish. `GERMAN_COPY_RULES.md` is the model; where a lesson was learned in German, it is carried over here so it is not learned twice.

Started November 2026, before the first translated row. The whole library (deck copy, 4,330 questions, 8,840 follow ups) was translated and reviewed by the end of November 2026. It grows with the translation: every settled word and every trap caught goes in here.

## Which Spanish

**One neutral Spanish for every country.** Qwava does not ship a Spain version and a Latin America version. A reader in Mexico City, Bogotá, Buenos Aires, Madrid or Miami should read every line without noticing where it was written.

**When no neutral word exists, the Latin American one wins.** Most Spanish speakers live there. If the users later turn out to be mostly in Spain, the library gets adapted then.

How to choose a word, in this order:

1. A word every country uses the same way (`teléfono`, `trabajo`, `amigos`, `casa`).
2. A rewrite that avoids the regional word altogether.
3. The Latin American word, in its most widely understood form.

**No regional slang, from anywhere.** Not `guay`, `vale`, `tío`, `mola`, `curro` (Spain), and just as much not `chido`, `padre`, `chévere`, `bacán`, `ahorita`, `chamba`, `plata` (Latin America). Neutral warmth comes from `genial`, `increíble`, `qué bueno`.

## Register

**tú, never usted.** Qwava is a friend handing you a question, not an institution. This holds at every closeness level, including a person the user has just met.

**ustedes for a group, never vosotros.** This also bans the vosotros verb forms and pronouns: `habéis`, `tenéis`, `sois`, `os`, `vuestro`. `¿Quién de ustedes...?`, never `¿Quién de vosotros...?`.

**No voseo.** No `vos`, `tenés`, `querés`, `sos`.

**Write for the ear.** Same rule as English. Read every line aloud. If it sounds written rather than spoken, rewrite it.

**Plain Spanish.** No office Spanish, no therapy register, no long noun chains (`la realización de`, `llevar a cabo`). Someone who is not a writer should be able to say the line out loud without stumbling.

**Simple past for finished things.** `¿Qué hiciste hoy?`, not `¿Qué has hecho hoy?`. The perfect tense stays for life so far: `¿Qué no has probado nunca?`.

**Drop the subject pronoun.** `¿Qué harías?`, not `¿Qué harías tú?`. Keep `tú` only where there is a contrast (`¿Y tú?`).

**`lo` and `la` for a person as direct object, not `le`.** `¿Quién lo conoce mejor?`

Exception: when the person's gender is unknown (`tu hermano o hermana`, `alguien`, `esa persona`), `lo` or `la` would pick one, so use `le` or rephrase without the pronoun: `¿Sabe que le elegirías?`, `¿Qué te frena de buscarle?`.

## What gets translated

Only text a user reads. Everything else is machinery and stays English forever.

**Translate:** `title`, `subtitle`, `description`, `explanation`, `question`, follow up `text`, message `text`, label `label`.

**Never translate:** `deck_key`, `question_id`, `followup_id`, `message_id`, and every attribute value (`depth`, `vibe`, `closeness`, `audience`, `category`, `component`, `recency`, `widget_eligible`). The app turns `fun` into a display label in code, so the Spanish word for it is written once in the string table, not once per row.

The IDs are the link between the English, German and Spanish rows. **Never renumber or reuse a retired ID.**

**The English row is the source.** Translate from the English, and look at the German only as a second opinion on what the question means. Never translate from the German.

## Gender: never make the reader pick

**This is the rule Spanish breaks most easily.** Adjectives and participles agree with the person, so a plain translation forces a gender on the reader: `¿Cuándo te sentiste orgulloso?` speaks to men only.

**Never use a double form.** No `orgulloso/a`, no `orgullos@`, no `orgullosx`, no `orgullose`. Nobody says them out loud, and Qwava is written for the ear.

**The fixes, in order of preference:**

- **Turn the adjective into a noun.** `¿Cuándo sentiste orgullo?` instead of `orgulloso`. `con confianza` instead of `seguro de ti mismo`. `¿Qué te da nervios?` instead of `nervioso`.
- **Turn it into a verb with `te`.** `¿Qué te cansa?` instead of `¿Cuándo estás cansado?`. `¿Qué agradeces?` instead of `agradecido`. `¿Qué te preocupa?` instead of `preocupado`.
- **Use `una persona`.** The adjective then agrees with `persona`, for everyone: `¿Eres una persona organizada?`.
- **Use an adjective with one form.** `feliz`, `capaz`, `valiente`, `fuerte`, `libre`, `joven`, `triste`, `alegre`, `grande`, `paciente`, `sociable`, `puntual`.

**Small words that carry gender without looking like it:**

- `tú mismo` becomes `quien eres` or just `tú`: `ser quien eres`, `para ti`.
- `solo` in the sense of alone becomes `a solas`, `por tu cuenta` or `sin compañía`.
- `bienvenido` becomes `Hola` or `Qué bueno que estás aquí`.
- `¿Estás seguro?` in an alert becomes the question itself: `¿Quieres borrarlo?`.
- `listo` about the reader becomes `¿Empezamos?` or `Todo listo`, where `listo` agrees with `todo`.
- `amigo` about the reader becomes `amistad`: `¿Qué hace buena una amistad?`.
- `juntos` about the reader and one other person picks a gender for both. "Back when we worked together" is `en nuestro antiguo trabajo` or `en aquel trabajo`; "since we got together" is `desde que somos pareja`; "both of us, far apart" is `tú allá y yo aquí`.
- `nuestra amistad` leaves out family. Where a deck must also work for a cousin (Across the Map), say `lo nuestro` or `tú y yo`.

**The self.** `el niño que fuiste` picks a gender. Use `tu yo de la infancia`, `tu yo del futuro`, `tu yo de antes`, `tu mejor versión`.

**Third parties are different.** Where the question is about someone else, the usual plural is fine, since nothing is imposed on the person answering: `tus amigos`, `tus hermanos`, `tus padres`, `tus colegas`, `los vecinos`. For one unknown person prefer `alguien` or `una persona`: `alguien que admiras`.

**Roles instead of people** where it reads naturally: `la dirección` for a director, `quien manda` or `tu jefe` (third party) for a manager.

**Groups that include the reader.** A question to the whole table (`¿Quién de aquí...?`, `mientras estamos todos`) may use the plural `todos`, as for third parties: no single reader is made to pick. Avoid `nosotros` where an easy noun exists: `esta familia`, `lo nuestro`, `tú y yo`, `esta generación`.

**Siblings.** `tu hermano o hermana` for one sibling, so nobody answers about a brother they do not have. Follow ups refer back with `esa persona`, `le` or no pronoun.

## Punctuation

- **Opening and closing marks, always both.** `¿` with `?`, `¡` with `!`. Every question has exactly one pair.
- **The opening mark sits where the question starts**, which can be the middle of the line, and the next word stays lowercase: `Si pudieras volver, ¿qué cambiarías?`. This is the natural home for the English "If..., what...?" questions.
- **Accents are not optional**, including on capitals: `¿Qué`, `¿Cuál`, `¿Cómo`, `¿Cuándo`, `¿Dónde`, `¿Quién`, `¿Por qué`, `Última`, `Ánimo`. A missing accent on a question word is the most visible mistake a Spanish reader can find.
- **Quotation marks: `“` and `”`.** The form used across Latin America. Not `«` `»`.
- **No dashes, ever.** No hyphens, no em dashes, no `raya` for dialogue. Same as English and German.
- **The ellipsis character `…`** is fine and matches the English rows that use it.
- **No apostrophes.** Spanish does not use them; one in a Spanish row is a leftover from the English.

## Length

Spanish runs 15 to 25 percent longer than English, and every question also carries the opening `¿`. The layouts were built for English, so the ceilings do not move.

**Meaning comes first.** A Spanish line may be longer than its English line when that is what it takes to keep the sense. Never shorten a line just to match the English length. German learned this the hard way in October 2026: a row by row comparison with English cost meaning and was dropped.

**1. Hard ceilings (they protect the layout).**

- No question over 86 characters.
- No widget eligible question over 78.
- No follow up over 67.
- Deck copy stays inside the ceilings in `DECK_COPY_RULES.md`: title 17, subtitle 27, description 65, explanation 160 and exactly two sentences.

Where Spanish cannot fit, cut an idea rather than shrink the type.

**2. A Spanish average (it catches drift).** Spanish gets its own average, not tied to English or German. Measured on the complete library in November 2026 (4,330 questions, 65 decks):

- Questions: **61.0** (median 61), against 64.4 in English and 59.5 in German.
- Widget eligible questions: **53.9** (411 questions).
- Follow ups, `question` tier: **40.2**; `question_2` tier: **33.8**.

New or rewritten rows aim at or below these. Recompute with a script every session, as for English.

**Verify with a script before presenting anything.** Never eyeball a character count.

## Traps caught in review

- **`¿Por qué` means why.** English "What did you argue about?", "What would you pay for?", "What were you known for?" must not become `¿Por qué discutías?`, `¿Por qué pagarías?`, `¿Por qué te conocían?`: a Spanish reader hears "why". Use `¿Sobre qué...?`, `¿En qué gastarías...?`, `¿Qué fama tenías...?`. `¿Por qué` plus a noun (`¿Por qué calle...?`) is fine. Script check: every `¿Por qué` whose English row has no "why" or "reason" gets a human look.
- **`hasta ahora` and `hasta el estribillo`** mean "only now" in Mexico and "until now" elsewhere. Use `solo ahora`, `solo con`.
- **Rioplatense slips in.** The traps above came from one writer drifting toward Buenos Aires Spanish. Run the regional list in the table on every batch, not only the Spain words.

## Constructions that save characters

- **Ask directly.** English "What's something you do that..." is `¿Qué haces que...?`, never `¿Qué es algo que haces que...?`. `¿Cuál es una cosa que...?` is almost always just `¿Qué...?`.
- **Turn the noun phrase into a verb.** `¿En qué eres bueno?` has a gender problem; `¿Qué haces bien?` solves the gender and is shorter.
- **Split long conditionals into a statement plus a question.** `Te dan una empresa y te dicen: haz lo que quieras. ¿Qué haces?`
- **Avoid adverbs ending in `mente`.** They are long and sound written. `de verdad` for `verdaderamente`, `hace poco` for `recientemente`, `estos días` for `últimamente`, `casi siempre` for `normalmente`, `enseguida` for `inmediatamente`.
- **Use a colon for a reported thought.** `¿En qué momento pensaste: esto sí es mi vida?`

## Long words

Spanish builds far fewer long words than German, but the rule and the measurement are the same, and the question marks stay glued to the first and last word.

- **Hard limit: no single word wider than 327 points in the question player font** (Inter 42, weight 500, optical size 32), punctuation included. A second look above 315.
- **Follow ups: no word wider than 280 points** in the share card font (Inter SemiBold 28, tracking minus 0.2), a second look above 250.
- **Keep a long word away from both ends of a question**, where `¿` or `?` adds to its width.
- The usual suspects are the `mente` adverbs and nouns like `responsabilidades` or `agradecimiento`. The fix is a phrase: `lo que te toca` instead of `tus responsabilidades`.

Measure with the same script as German: the widest word of every row, with Pillow and `Inter-Variable.ttf` from the iOS repo.

## Neutral vocabulary

Words that differ by country, and what Qwava says. This list is settled as rows come up; add to it rather than deciding again.

| Idea | Qwava says | Not |
|---|---|---|
| phone | `teléfono` | `móvil`, `celular` |
| computer | `computadora` | `ordenador` |
| to drive | `manejar` | `conducir` |
| car | `auto` | `coche`, `carro` |
| flat | `casa`, or `apartamento` when the type matters | `piso`, `departamento` |
| to miss someone | `extrañar` | `echar de menos` |
| to get angry | `enojarse` | `enfadarse` |
| to drink | `tomar` | `beber` in everyday lines |
| juice, potatoes | `jugo`, `papas` | `zumo`, `patatas` |
| cool, great | `genial`, `increíble` | any regional slang |
| to chat | `conversar`, `hablar` | `platicar`, `charlar un rato` where it sounds local |
| weekend | `fin de semana` | `finde` |
| morning | `por la mañana` | bare `mañana`, which also means tomorrow |
| in the morning, at night | `por la mañana`, `por la tarde`, `por la noche`, `de noche` | `a la mañana`, `a la noche` (Rioplatense); `a la mañana siguiente` is fine |
| cake | `pastel` | `torta` (a sandwich in Mexico), `tarta` |
| fridge | `refrigerador` | `heladera`, `nevera`, `refri` |
| club | `discoteca` | `boliche`, `antro` |
| butter | `mantequilla` | `manteca` |
| living room | `sala` | `living`, `salón` |
| food box | `recipiente` | `táper`, `tupper` |
| wardrobe | `clóset` | `ropero`, `armario` |
| tiring | `agotador`, `cansancio` | `cansador` |
| in a rush | `con prisa` | `a las apuradas` |
| just, only then | `apenas`, `solo`, `hace un momento` | `recién` in the Rioplatense sense; `recién llegado` and `recién sacado` are fine |
| to turn around | `cambiar`, `rescatar`, `volcar` | `dar vuelta` |
| deck | `deck`, `decks`, masculine: `un deck`, `los decks` | `mazo`, `baraja` |

**Home splits three ways**, as in German: `casa` for the place, `en casa` for being there, `hogar` for belonging.

**Work:** `trabajo` and `vida laboral` for everyday register, `camino` where the sense is the path, `carrera` only where ambition is the subject, `profesión` only for the occupation itself. Never `trayectoria`, which is stiff. `reunión`, not `meeting` or `junta`. `apoyo` for support.

**Comfort splits:** `calma` or `sentirse a salvo` for being safely held, `consuelo` for consolation, `algo acogedor` for cosy warmth. Never `confort` or `zona de confort`.

**Time:** `la última vez` for the most recent single instance, `ahora mismo` for right now, `estos días` for an ongoing stretch.

## Loanwords

Keep the English word when Spanish speakers everywhere actually say it: **podcast, startup, app, look, selfie, brunch, hobby, playlist**. `deck` stays English too, because it is Qwava's own word and matches the store texts.

Translate when an everyday Spanish word exists: `reunión`, `correo` or `mensaje`, `fin de semana`, `equipo`, `viaje`. Reaching for English where Spanish has a good word makes the app sound like a translation.

## UI strings

**`Localizable.xcstrings` in `qwava-app` is the truth for every string in the app.** Raf edits it by hand, so CSVs from earlier handovers are out of date. Before writing a new string, look up its neighbors there in all three languages, and read the Swift file of the screen when the text depends on what sits around it.

Settled wording:

- **Your Space** is `Tu espacio`, on the page and in its settings. The settings heading "Your page" is `Tu espacio` too, and "Arrange your page" is `Ordena tu espacio`.
- **Closeness and familiarity** are both `confianza`. The heading or question above names it, so the options stay short:
  - Person page (`¿Cuánta confianza se tienen?`): `Aún poca`, `Algo`, `Mucha`
  - Quick Mix and watch: `Poca`, `Bastante`, `Mucha`
  - Filters: `Poca`, `Algo`, `Mucha`
  - The lowercase keys sit inside a sentence and keep the full phrase: `aún poca confianza`, `algo de confianza`, `mucha confianza`.
- **When you last talked** (`¿Cuándo hablaron por última vez?`): `Hace mucho`, `Hace semanas`, `Hace poco`. Every option has to work as a spoken answer to the question above it.
- **"Saved" belongs to the heart**, in every language: saved questions, `gespeicherte Fragen`, `preguntas guardadas`. "Favorites" means decks, so never use it for questions. Saving a question as an image uses the download words: Download, `Herunterladen`, `Descargar`.
- **Onboarding slide 1** is `Decks para cada ocasión.` The headline has to fit on one line on an iPhone 15.

## Banned words

The English list carries over through its Spanish equivalents:

- **comportamiento** and **conducta** (behavior). Say what the person does.
- **energía** in the wellness sense. Use `compañía`, `tiempo para ti`, `ganas`, or name the actual thing.
- **rasgo** and **característica** (trait).
- **límite** in the boundary sense.
- **confort**, **trayectoria**.

Also avoid: therapy register generally (`gestionar tus emociones`, `sanar`, `tu proceso`), and anything that implies the user has fallen behind. Nothing in Qwava guilts the user, in any language.

Check with a word boundary and with the conjugated and plural forms, so `límites` is caught and an ordinary word that only contains the letters is not.

## Fixed formulas

English repeats a phrase on purpose; Spanish repeats its own equivalent, not a variation.

- Deck explanation, second sentence: English "Great for ..." becomes **`Ideal para ...`**. Every deck, no variation.

## Titles are read, not translated

A deck title has 17 characters and has to sound like something you would say handing the deck to a friend. A literal translation almost never survives that, and Spanish titles run long. Find the Spanish idea instead: a saying, a half sentence everyone completes, the feeling rather than the description. Articles can usually go.

Deck labels follow the same thought: 2 to 3 words, short enough to sit next to the deck number. Spanish capitalises only the first word of a label (`Plan de viernes`), not every word as English does.

The same applies to questions. Some will not survive a literal translation at all and need a Spanish question that lands the same way.

## The card front

Title, subtitle and description appear together, so a repeated word is visible. **Do not introduce a repeat in Spanish that the English does not have.** A repeat is allowed only where the word is needed to understand what the deck is about.

## Every question must stand alone

**The most important rule, carried over unchanged.** A question can reach the reader through Quick Mix, a widget, the watch, or a shared message. In none of those places is the deck name visible. The question has to carry its own context.

Spanish is tempting to shorten by dropping the anchor, because the deck name seems to do the work. It does not. Keep it, and add it even where the English lacks it if the line would otherwise be unclear on its own: `este fin de semana`, `esta semana`, `en invierno`, `en verano`, `por la mañana`, `de noche`, `con este calor`, `en el trabajo`, `en Lisboa`, `en Berlín`, `tus hermanos`, `esta mesa`.

Verify with a script per deck: every row should contain at least one anchor word for that deck's context.

## Localize, do not translate

- **References to English** become `otro idioma` or `tu idioma`, not `al español`: "a phrase you can't translate into English" is `imposible de traducir a otro`. A Spanish speaker in Berlin or Miami speaks more than one language, and English is not the other one for everyone.
- **Seasons are not months.** Half of the Spanish speaking world has summer in January. Never tie a season to a month, to Christmas, or to the school year. `en verano` is fine; `en las vacaciones de agosto` is not.
- **Places and customs** that only exist in the United States or Germany get the nearest thing a reader in any Spanish speaking country knows, or a plain description.
- **Money** stays without a currency: `mucho dinero`, not an amount in euros or dollars.
- Words with no equivalent get a description, as German did with `finsta` (`una cuenta privada`).

## The app_line register

The Natural Reach `app_line` messages name Qwava and explain what it is. Keep them plain and modest, the way German does. Enthusiasm that reads casual in English reads like an advert in Spanish too.

## Check the whole library, not just the deck

Lessons from German, applied from the first batch:

- **Duplicates across decks.** Two questions with slightly different English can collapse into the same Spanish. Check the whole library before every delivery.
- **False positives in the banned word check.** Use word boundaries.

**The script check for every Spanish batch:**

- ceilings: 86, 78 widget, 67 follow ups, and the deck copy ceilings
- exactly one `¿` and one `?` per question, `¡` and `!` in pairs
- no dashes, no apostrophes, no `«` `»`, no double spaces
- question words with their accent after `¿`
- no vosotros forms, no `usted`, no voseo
- no double gender forms (`o/a`, `@`, `x`)
- the regional word list above
- the banned words
- a watch list of adjectives that usually speak to the reader (`orgulloso`, `cansado`, `seguro`, `nervioso`, `contento`, `preocupado`, `agradecido`, `emocionado`, `tranquilo`, `listo`, `solo`, `mismo`, `bienvenido`); each hit gets a human look, since some are fine
- the widest word per row against 327 and 280 points
- every `¿Por qué` whose English row has no "why" or "reason"
- duplicates against every row already delivered
- the running Spanish average

## Files

The spreadsheet holds every language side by side: one `_es` column per translatable field, next to its `_de` twin, plus an `es_status` column in `questions` and `follow_ups`. That is the working surface, and it means a changed English row shows immediately which Spanish row went stale.

The export splits them. A user only downloads their own language.

```
/app/v1/decks.json          English
/app/v1/de/decks.json       German
/app/v1/es/decks.json       Spanish
```

Untranslated fields fall back to the English rather than exporting empty, so a missing Spanish title can never render as a blank card.

## Working style

- Give at most two options when a decision is needed, with a clear recommendation.
- Verify every count with a script before presenting. Never eyeball it.
- Translate deck by deck, not in arbitrary blocks, so the voice stays consistent inside a deck.
- Claude delivers each batch as a CSV for import; Raf brings it into the sheet and sends the export back for a check. Claude says so clearly whenever something needs a manual change instead.
- Raf reads Spanish by ear. When he changes a line, the reason goes into this file so the next batch already follows it.
