# Qwava screens in Paper: what exists, what is missing, how to build

Updated: 2026 12 30

The Paper file "Qwava, screens from code" documents the state of the iOS app as screens rebuilt from the Swift code. It is not a design source: the code is. Read this file before any work on the Paper file.

## 1. Where it is

* Paper file: "Qwava, screens from code", in the folder "Projects". File ID `01MA98HAJGW8NNCADAQ1CED9VY`.
* Paper is reached through the Paper tools on Raf's Mac (tool names start with `mcp__remote-devices__Paper__`). The Mac must be on with Paper open.
* An older Figma draft exists ("Qwava, Your Space (from code)"). It stopped on 27 Nov 2026 and is not kept up to date.

## 2. Limits to plan around

* Paper Free has a weekly and a daily limit on tool calls. Both were hit (20 Dec weekly, 29 Dec daily). When a limit is hit, stop, report what is half built, and continue after the reset.
* Save calls: update many instances in one `update_props` call, create artboards in one batch, duplicate an artboard instead of rewriting it, and take a screenshot per group of screens, not per screen.
* `duplicate_nodes` on a full Your Space artboard returns a very long list of IDs. Use it only when it replaces several writes.

## 3. How a screen is built

1. Read the Swift file of the screen in `qwava-app` at its latest commit. Copy texts, sizes, spacings and colors from the code. Never write copy from memory.
2. Take example content from the bundled JSON files (`decks.json`, `questions.json`, `follow_ups.json`, `who_questions.json`, `deck_filters.json`). Deck colors always come from `decks.json` of the same commit.
3. Build with the components listed below. A new kind of screen gets its own component with simple props (texts, colors, switches), so states are one prop apart.
4. Name every artboard with its case ("Signed in, notifications off"). Name layers by what they are. Mark anything that is not in the app ("drop the image here", "off, 45%").
5. Check with a screenshot, say plainly what was checked and what was not, then release the working indicator.
6. Before work on the person page or any card about a person, read the Notion page "Person Prompt Engine".

Paper rules that matter: layout with flex only (no margin, grid or tables); artboards 402 wide; `height: fit-content` for scrolling screens, 874 for fixed ones; a component cannot contain another component; local images do not work inside components.

## 4. Type, colors, images

* Font: Inter. Sizes from `BrandFont`: caption 12, callout 14, body 17, headline 20, h3 22, h2 28, h1 34, displayL 42, displayXXL 82. Weights: light 300, regular 400, medium 500.
* Tokens in the file: page and surface colors, ink colors, primary colors, placeholder colors, text sizes and radii (28 tokens, names start with `--color`, `--text`, `--radius`).
* Sheets on pink (`PrimaryLight`) use card color `#FAEEF0` (`SurfacePrimary`). Inset boxes use `#F2F2F7` (`SurfaceCardInset`).
* Switches are drawn in `PrimaryDark` by Raf's choice. The app draws them in system green. Every screen component with switches has a `toggleColor` prop.
* Deck images load from the content server: `https://content.qwava-app.com/app/v1/images/<image_base>.jpg` and `<image_base>_small.jpg`. Also there: `favorite01`, `placeholder_decks`. Not there: `placeholder_qwava_01` to `07`.
* Bundled images cannot be loaded and are labeled frames: onboarding posters, WelcomeImage, BannerWatch, BannerWidget, GoogleG, the placeholder covers of Your Space.
* Hand drawn approximations: tab bar, toolbar icons, segmented controls, menus, time pickers, card shadows.
* Example people: Anna, Jonas, Mara, Lena, Tomás. Times use the 24 hour clock.

## 5. Components

* `Ca1` DeckCardVertical, `Ca2` DeckCardHorizontal: deck cards on Your Space.
* `Ca3` QuestionCard (big or small, with mini deck and send button), `Ca4` SentStub (prop `several` for the pill shared by several people), `Ca5` PersonChip, `Ca6` SectionHeader.
* `Ca7` TabBar, `CaA` StatusBar, `CaB` PageHeader (tab pages), `CaI` DetailHeader (pushed pages).
* `Ca8` DeckCardHome (cover), `Ca9` DeckCardHomeBack, `CaO` WhoCardHome (front, back, came back for a person).
* `CaC` QuickMixPanel, `CaD` QuestionPlayerScreen (heart, share, download; from deck line; saved heart).
* `CaE` OnboardingSlide, `CaF` SignInScreen.
* `CaG` PersonAskCard, `CaH` FollowUpOfferCard, `CaJ` PersonSettingsScreen.
* `CaK` MoreContent, `CaL` NotificationsPageContent.
* `CaM` SpaceDeckColorCard (birthday card and plan card), `CaN` SpaceWhiteCard (reminder card and notification ask).
* `CaP` FiltersSheet, `CaQ` SearchScreen (decks and questions given as text lines), `CaR` WhoCardsPageContent, `CaS` CardLookPicker (the three looks of the image card, used on the share and download screens), `CaT` ShareScreen (every share case; it builds the message text from the lines that are switched on, the way the code does), `CaU` YourNameScreen, `CaV` SentInfoSheet.

## 6. Pages and screens

Code date says which commit day the screens were read from.

**1. Start** (code 29 Dec): splash; onboarding 1 to 4; welcome; sign in empty; sign in filled; your name after signing up, empty and typed (`SetDisplayNameView.swift`).

**2. Home** (code 29 Dec for who cards, 20 Dec for the rest, colors 29 Dec): default; centered card on its back; who card after its deck; who card turned (Keep them in mind); who card that came back for a person.
Also, code 29 Dec: filters sheet off; filters sheet on; search "apart" (decks and questions); search "nickname" (questions only); search "debrief" (decks only); filters on, with the dot on the filter icon and "64 of 65 decks". The card back shows the saved count ("60 questions, 2 saved").

**3. Quick Mix** (code 20 Dec): default; changed selection; no questions (not reachable with today's content); three players from a Quick Mix with the from deck line (short, medium, long).

**4. Question player** (code 20 Dec, toolbar 29 Dec): three players from a deck (short, medium, long). Code 29 Dec: a player with the dot on the depth filter icon; share screen (Natural Reach) in four cases (no names yet with both pickers; names shown and nobody picked; a person picked with the recency known; a person picked with both answers known); the same screen with Customize message open in three cases (as it starts; greeting and Qwava mention off with low pressure and catchup on; every line on with the link off); the name prompt after a send with no name (`SharePersonPrompt.swift`, no chips); download screen; depth filter open (`DepthFilterSheet` in `QuestionPlayerView.swift`).

**5. Favorites** (code 20 Dec): empty shelf; saved questions card first; saved questions deck player short, medium and long (code 29 Dec); Favorites settings sheet (code 29 Dec).

**6. Your Space** (sections code 20 Dec, top zone code 29 Dec, colors 29 Dec; order of sections and the shared pill code 29 Dec: Your people above Sent out lately, one pill "Sent to Anna and Jonas" for a question sent to both): A new user with placeholders; B active user; C birthday card; D birthday card and reminder card; E plan card; F plan card and reminder card; G mix of birthday, plan, reminder and notification ask; H a sent question opened with the mini deck at the bottom (`SpaceQuestionDetailView.swift`, code 29 Dec); I the sheet from its three dots, who it went to (`SpaceSentInfoSheet.swift`); J the same sheet with the menu of a name open.

**7. Person page** (code 29 Dec): slot as recommendation; slot as the ask "How close are you?"; slot as follow up offer. Same history under all three.

**8. Person settings** (code 29 Dec): nothing set; some answers; everything set.

**9. More** (code 29 Dec): guest with banners; signed in, notifications off; signed in, notifications on; page Notifications and reminders off; the same page on with all options open; page Who comes to mind? on with hidden items; the same page off.

**Added 2027 01 01** (code of 31 Dec 2026, commit `5ed62a9`), 52 screens, the file holds 122:

* Start: sign in with the alert "Reset your password?".
* Home, row three: sort menu (long press on shuffle); who card with the dialog "What should Qwava hide?"; the reminder offer after Remind me; search with nothing typed; search with "Nothing came up."
* Question player, row two and the end of row one: completed screen in three cases (every question played on the deck color; "That's this round of X" with the hint about other depths; Quick Mix, plain); alert "Go to original deck?"; depth sheet with a grey level and the grey switch; name prompt in three cases (chips, two chips picked, a new name typed); the card "Want a gentle nudge to stay in touch with Anna?" after a named send.
* Favorites: alerts "Clear favorite decks?" and "Clear saved questions?"; sort menu.
* Your Space: K settings sheet; L and M its two Clear alerts; N Arrange your page; O the same for a new user; P See all decks (Recently played); Q its sort menu; R See all sent; S Daily questions; T a question opened that was never sent; U detail of the names menu on a shared pill.
* Person page: slot as birthday card; the asks "How did you meet?", "What do you both enjoy?", "How far apart do you live?"; the Noted stub.
* Person settings: alert "Delete Anna?"; detail of the three states of the Remind me box while reminders cannot run.
* New page **10. Outside the app** (`PaA`): the widget Qwava in three sizes; the widget Qwava Classic in three sizes; table mode on the lock screen and in the Dynamic Island; every notification text; the watch app, its Mix Settings and the watch widget. Widget backgrounds are bundled pictures, drawn as plain color.
* More: alerts Install on Apple Watch, Reset settings, Sign out, Sign out without saving, Delete your account, Enter your password; the two keep or leave questions after sign in; Edit name; widget tutorial (video as a labeled frame); detail of the Language and Start page menus.

**Added later on 2027 01 01**, 9 screens, the file holds 131:

* Your Space: V See all decks, Most played (groups On repeat, Often, A few times, Just once); W A to Z; X In deck order; Y Still to explore; Z Arrange your page in an own order (the link back to the default is active).
* More: alerts "You were signed out" and "Could not delete your account" (its message is the error text of the sign in service, shown as a placeholder).
* Home: the who card dialog for a topic question ("Hide questions about siblings?").
* Question player: the image card in its three real looks (white, frame, deep), 360 by 450, positions taken from `ShareCardView.swift`.

**Pages 11 and 12, added 2027 01 01**, 40 screens, the file holds 171:

* **11. iPad** (`PaB`): row one portrait, 834 by 1210; row two landscape, 1210 by 834. **12. iPhone Duo** (`PaC`): row one open, 951 by 669; row two closed, 466 by 678.
* The same ten screens in every row: Home; Home with a card on its back; Quick Mix; question player; deck completed; Favorites; Your Space (top of the page); person page; More; sign in. Each artboard is one screen high and clips what is below.
* Rules taken from the code: wide layout (iPad and open Duo) starts the carousel at the left with cards 320 wide and no scaling; Quick Mix panel 500 wide under a header 548 wide; More and sign in in a 500 column; player text at most 640 and buttons 452 wide; Your Space sections as rows (question cards 380 wide, big deck cards 440 wide); person page as a grid of 380 columns. The closed Duo uses the phone layout.
* Taken from Raf's simulator screenshots of Dec 2026: the iPad tab bar is a floating pill at the top with the five names; the Duo has a strip of about 86 on the right with time and wifi on top and the tab bar as a column of five icons below, floating over the cards.
* Known differences: the Home card is the phone component scaled, so its height is about 515 where the code gives 560 on iPad and about 485 on the open Duo; the small vertical deck card stays 158 wide where the wide layout uses 210; sheets (share, filters, settings) are not drawn for these devices.

**Page 13, added 2027 01 01**, 65 artboards, the file holds 236:

* **13. All decks, front and back** (`PaD`): one artboard per deck, named by number and title, front (`Ca8`) and back (`Ca9`) side by side, five per row in deck order.
* Where each value comes from: texts and colors from `decks.json` (the number on the cover uses `credits_color`, the back uses the three `explanation` colors); "Best suited for", "Participant familiarity level" and "Category" from `deck_filters.json` with the words of `Models/Filters.swift`; the question count is counted from `questions.json`.
* To rebuild after a content change: make one row per deck from those three files and pass the rows inside a single `write_jsx` call; a file cannot be passed.
* Corrected on the way: `Ca9` showed a line "Conversation level" and the old audience words. The deck data carries no depth or vibe, so the app shows neither line; `Ca9` now hides empty lines, and the five older back screens changed with it.
* Not shown: highlight labels on the cover (they depend on day and time) and the saved count.

How they were built: one `write_jsx` call on the page root (`root_node_Pa1` to `Pa9`) creates several artboards at once, each a `div` with `position: absolute`, `left`, `top`, width 402. Helper constants and small functions before the JSX are allowed. System alerts, menus and dims are plain layers drawn on top of the screen with `position: absolute`. New component: `CaW` CompletedScreen. `Ca4` has the prop `several`, `Ca9` the prop `savedCount`, `CaB` and `CaD` the prop `filterDot`, `CaQ` shows the placeholder with an empty query and "Nothing came up." with a query and no results.

## 7. Example content in use

* Search: "apart" gives Weeks Apart, Years Apart and 5 questions; "nickname" gives 3 questions and no deck; "debrief" gives Weekend Debrief and no question. Real results from `decks.json` and `questions.json`.
* Filters on: 6+ people, Just met and Work & Ambition off gives "64 decks matching filters".
* Share and download screens: "When did you feel closest to me?" from Still Close; the message lines come from `messages.json`, picked to fit the recency and closeness shown on each screen.
* Who comes to mind? page: the hidden items are invented (topic Siblings, decks Founding Solo and Old Classmates, one question from Weeks Apart).

## 8. Known gaps

Checked on 2026 12 30 against the iOS code of 29 Dec and the Notion page "Qwava, What the App Does Today". The file held 68 screens then; it holds 236 since 2027 01 01.

**Out of date (the screen exists, the app changed since)**

* Your Space sections (apart from their order and the shared pill) and Quick Mix were read on 20 Dec and not checked again.

**Missing screens, inside the app**

* The reminder offer in its phone settings variant ("Open Settings") and its link variant ("Turn on reminders?"); the empty lines of the three See all pages.

**Missing, outside the app's own screens**

* Short screens, German and Spanish, dark mode, Android; on iPad and the Duo everything beyond the ten typical screens.

**Known differences in what is built**

* On the Who comes to mind? page the group label sits above its card; in the code it sits inside the card.
* The search screens show no keyboard and no tab bar; whether the tab bar stays visible was not read from the code.
* Not checked by screenshot: onboarding 2 to 4, sign in empty, your name empty, two Person settings states, two signed in More states, Your Space C to F and I, who card front, filters off, search "nickname" and "debrief", Favorites settings, Who comes to mind? off, share with names and nobody picked, the third Customize screen.

## 9. Keeping it current

When a release changes a screen that exists here, the screen is rebuilt from the new code and its code date in section 6 is updated. Deck colors are refreshed from `decks.json` in one `update_props` call per page.
