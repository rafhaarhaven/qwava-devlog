# Where things live

The map of documentation locations. This file lists locations only, never content, so it cannot go stale. The Notion pages are the single source of truth for product decisions; the code is the truth for constants; the devlog is the permanent dated record of what happened.

## Working rules

- The Claude project instructions: the only rulebook for how every chat works. Loaded into every chat automatically; never copied here or in Notion.

## Notion (private, fetch before every update)

- **Qwava, Now**: one screen with what is live, what is in progress, and the top open tasks. Read first in every chat; rewritten at every session end, never added to.
- **Build Log**: session log (current month only) and milestones.
- **Open tasks** (database): everything still to do, one row per task with Platform, When and Type. A finished task is deleted. Views: Next build, By platform.
- **Session log archive**: the older session log entries, by month. Read only when a session needs history.
- **Qwava, What the App Does Today**: the authoritative description of current app behavior, live and unreleased.
- **Parity, iOS and Android**: what Android still lacks, what is iOS only by design, and where Android has its own shape. Read before any Android session and before planning a twin.
- **Connection Rhythm, Evolution**: the relational layer: v1, v2, the person knowledge layer, the prompt slot, the v3 shelf, and every decision with its reasoning.
- **Your Space, Evolution**: the Your Space tab: sections, placeholder rules, recommendation engine, sync, guardrails.
- **Natural Reach, Evolution**: the sharing layer: the flow, what it writes, platform differences, expansion candidates.
- **Gentle Spark, Evolution**: the layer before the send: what a spark is, the shared rules, the four types of sparks, and where each idea stands (the who cards in the Home carousel, the line under the question of the day). Idea stage, nothing built. Read before any work on getting more people to send.
- **Person Prompt Engine, What Shows When**: the operational record of every suggestion surface about a person: slot priority, ask rules, coordination duties for future surfaces.
- **Notifications, Evolution**: the notification and nudge model: the three layer settings, the types and their times, the rhythm intervals, the Your Space nudge card rules, scheduling on iOS, the build order. Read before any notification or nudge session.
- **Analytics Events**: every analytics event, when it fires and its parameters, the same on iOS and Android, plus the opt out switch copy, and the TelemetryDeck dashboards with how to read them and what the data cannot answer yet. Read before touching any analytics code or reading the data.
- **Infrastructure and Accounts, what is set up**: the current state behind the app: Firebase plan, budget alert, recovery and backups, rules and sign in methods, API keys, Strato domains and certificates, Apple and Play account status, and what to do when something goes wrong. Never mirrored here; this repo is public.
- **Personalization Labels**: the tag system, per deck labels and priorities, and the advanced label wishlist.
- **Store Listings**: what the App Store and Google Play listings say right now, per platform and locale: name, subtitle, keywords, promotional text, descriptions, release notes, screenshot captions, feature graphic. Plus why each piece says what it says and what is still untested. Read before touching any store field.
- **No-Talk Growth Strategy**: the live Apple Search Ads setup, what to track, and the standing decisions on paid growth. Rewritten whenever the campaign changes, never added to. Never mirrored here; this repo is public.
- **Ads reviews, by date**: the dated Apple Search Ads reviews, newest first. Written once each and never edited again; a correction goes in the next review. A child of No-Talk Growth Strategy. Same rule.
- **Ads chat, how we work**: the handover for the Ads chat: scope, what to read at session start, the review routine and which screenshots to ask for, the standing decision rules, and what has already been tried and failed. A child of No-Talk Growth Strategy. Read at the start of every Ads session. Same rule.
- **Social Media Strategy**: Instagram cadence and post log. Same rule.
- **Pitch Deck, read alone version**: the pitch content. Same rule.
- **Pitch Research & Data**: the sources behind the pitch's market and loneliness numbers. Same rule.
- **Next Level**: product evolution: the ten ideas by pillar and the Qwava Plus candidate list. The input for business model and pitch roadmap work. Same rule.
- **Business Plan**: the money logic: Qwava Plus pricing, free caps, revenue scenarios, costs and break even, later revenue, and the investor narrative. Same rule.

## Code (the truth for constants and behavior)

- Prompt slot rules and tunables: `PersonPromptEngine.swift` in the iOS repo.
- Personalization tag activation and tiers: `PersonalizationEngine.swift`; per deck labels in `deck_labels.json` (bundled fallback, cached, refreshed from the CDN like the other content stores; German at `de/deck_labels.json`).
- Deck recommendation logic: `RecommendationEngine.swift`.
- Question suggestions and the person recommendation: `SuggestedQuestionEngine.swift`, `PersonMatchingStore.swift`; the matching content in `person_matching.json` (bundle only for now). Birthday card facts (window, wish sent, headline inset) for the person page and Your Space: `BirthdayPicks.swift`.
- Recommendation rules per deck (never, birthday, quiet): the `recommend` and `quiet_days` columns in `deck_filters.json`, read by `DeckFilterStore.swift`; per question `closeness` and `group_only` in `questions.json`.
- Cloud sync, merges and tombstones: `CloudSync.swift` and the stores it feeds (`FavoritesStore`, `SavedQuestionsStore`, `SharedQuestionsStore`, `PeopleStore`, `FollowUpsStore` for dismissals). Whether a sign out wipes the device: `AuthStore.signOutIsIntended`, read in `CloudSync.signedOut`. Removal records older than a year are dropped at the end of each merge by `SyncPruning.swift` (tests: `SyncPruningTests.swift`); Android twin `SyncPruning.kt` (tests: `SyncPruningTests.kt`).
- Follow up offer timing, language of the offer and dismissal stamps: `FollowUpsStore.swift`; content in `follow_ups.json` and `de_follow_ups.json` (tiers question, question_2, universal, later).
- Remote content and image loading: `RemoteContent.swift`, `RemoteDeckCover.swift`; the CDN manifest decides what is fetched remotely.
- Content cache headers: `.htaccess` in `/content/app/` on the Strato content server.
- Sharing: `QwavaShareSheet.swift` (one share sheet for every share, mail subject for mail apps, `isKeptForSelf` for saves that are not sends); the Natural Reach flow in `NaturalReachView.swift`. The image card: `ShareCardView.swift` (the three looks), `ShareCardRenderer.swift` (cover, PNG, file name), `ShareCardPicker.swift` (picker and the per person preselection). The download sheet (three looks to the system sheet, the copy row): `SaveCardView.swift`, opened from `QuestionPlayerView.swift` and `SpaceQuestionDetailView.swift`; iOS only for now. Android twins: `ShareCardView.kt`, `ShareCardRenderer.kt` (plus the FileProvider in `res/xml/share_card_paths.xml`), `ShareCardPicker.kt` with `ShareCardChoices`. On Android the save rule lives in `ShareResultReceiver.kt` (`isKeptForSelf`, by package name).
- Notifications: `NotificationScheduler.swift` (settings, permission, schedule and cancel per kind), `NotificationPlanner.swift` (what fires when, rebuilt on foreground and on changes), `NotificationTapHandler.swift` (tap routing); the More card in `NotificationSettingsCard.swift`. Asking for notifications: `NotificationAsk.swift` (the rules and the yes path), `NotificationAskOverlay.swift` (after a named send), the rhythm card in `SpacePersonReminderRow.swift`, `SpaceNotificationAskCard.swift` (Your Space). Android twins: `NotificationScheduler.kt` (also the two alarms per notification and the channels), `NotificationPlanner.kt`, `NotificationTapRouter.kt`, `NotificationReceivers.kt` (alarm and reboot), `NotificationSettingsCard.kt`; asking: `NotificationAsk.kt` (with the yes launcher), `NotificationAskDialog.kt` (after a named send), the rhythm card in `PersonReminderBoxes.kt`, `SpaceNotificationAskCard.kt`.
- Reminders about people: intervals per rhythm in `ReminderRules.swift`; the person sheet controls in `SpacePersonReminderRow.swift` and `SpacePersonBirthdayReminderRow.swift`; the Your Space nudge in `NudgeStore.swift` (who is due, two a day, Not now and its sync) and `SpaceNudgeCard.swift`. Android twins: `ReminderRules.kt`, `PersonReminderBoxes.kt` (both boxes), `NudgeStore.kt`, `SpaceNudgeCard.kt`.
- Analytics: `Analytics.swift` is the only file that calls TelemetryDeck (every event, the opt out key, `setEnabled` for the switch); the player, the share screen and the person page (`SpaceSentView`) take an `openSource`. The opt out switch and the hidden test device switch (five taps on the version line, a hold turns it off) sit in `MoreView.swift`. The download, copy and screenshot events, with the rule that drops a doubled screenshot notice: `Analytics.swift`, sent from `SaveCardView.swift` and the two question views; tests: `DownloadAnalyticsTests.swift`. Android twin: `Analytics.kt`, the switches in `MoreScreen.kt`.
- App opens and deep sessions behind the behaviour labels: `AppOpenTracker.swift`, and the deep session count in `QuestionPlayerView.swift`.
- App Check: the provider factory in `QwavaApp.swift`, set before `FirebaseApp.configure()`; the App Attest entitlement in `Qwava.entitlements`. Android twin: `AppCheckSetup.kt` in `src/debug` (debug provider) and `src/release` (Play Integrity), installed in `QwavaApplication.kt` after `FirebaseApp.initializeApp`. The fixed debug token for the simulator is set in the personal scheme Qwava Simulator, which is not in the repo. What is registered and enforced in Firebase: the Infrastructure and Accounts page.
- Sync merge rules under test: `SyncMergeTests.swift` in QwavaTests (`fillingBlanks`, `PeopleStore.merged`, `PeopleStore.foldingSameNames`). Android twin: `SyncMergeTests.kt` in `app/src/test` (`fillingBlanksFrom`, `PeopleStore.merged`, `PeopleStore.foldingSameNames`).
- Play counts across devices and Clear deck activity: `PlayCountMerge.swift` (base plus one count per device) and `PlayStatsMerge.swift` (the clear stamp, older counts ignored), applied in `PlayStatsStore.swift`, read and written in `CloudSync.swift` (`applyRemotePlayStats`, `pushPlayStats`); tests: `PlayCountMergeTests.swift`, `PlayStatsMergeTests.swift`. Android twins: `PlayCountMerge.kt`, `PlayStatsMerge.kt`, applied in `PlayStatsStore.kt` and `CloudSync.kt`; tests: `PlayCountMergeTests.kt`, `PlayStatsMergeTests.kt`.
- Android primary button: `ui/components/QwavaButton.kt` (`QwavaPrimaryButton`), twin of iOS `DesignSystem/Buttons+CTA.swift`; every main call to action uses it, so its look changes in one place.
- Android release build: R8 is on; the keep rules live in `app/proguard-rules.pro` (Gson field names in `data` and `models`, App Check, Credential Manager). Resource shrinking stays off, since deck covers load by name.
- App language: `AppLanguage.swift` (the language list, file prefix, server folder, cache suffix, date locale); tests: `AppLanguageFilesTests.swift`. The phone widget (`WidgetLanguage` in `QwavaWidget.swift`), the watch widget (`WatchWidgetLanguage`) and the watch app (`WatchLanguage` in `WatchStore.swift`) each keep their own list of codes; all four change together when a language is added. Android twin: `AppLanguage.kt` (`ALL`, assets folder, server folder, cache tag, date locale); tests: `AppLanguageFilesTests.kt`. Android strings for a new language: one more code in `TRANSLATIONS` in `docs/convert.py`, which writes its `values` folder.
- Permission texts that iOS shows (Photos): the key in `Info.plist`, its three languages in `InfoPlist.xcstrings` next to `Localizable.xcstrings`; they follow the phone's language, not the app's.
- Watch language: the phone sends the pick in `WatchStatusStore.swift` (`sendLanguage`); the watch receives it in `WatchLanguageReceiver.swift` and stores it in the shared App Group, read by `WatchLanguage` in `WatchStore.swift` and by `QwavaWatchWidget.swift`.
- Deck card height in the carousel: `DeckCardSizing.swift` (design height, the air on short screens, the image floor), asked by `CardCarouselView.swift`; tests: `DeckCardSizingTests.swift`.
- Tab page headers: `PageHeader.swift` (title, subline, buttons, how far the title sits from the top); Android twin `ui/components/QwavaPageHeader.kt` (`TITLE_TOP` sets the top space for all five tabs); the minimum top air where the status bar sits on the side (iPhone Duo): `MinimumTopSpace.swift`, also used by `SpaceDetailScaffold.swift` and `HomeSearchOverlay.swift`.
- Random deck order: `PersonalizationEngine.seededShuffle`; the seed starts random per launch in `MainTabsView.swift` and `FavoritesView.swift`; tests: `SeededShuffleTests.swift`. Android: the seed starts random per launch in `HomeShuffle` (`PersonalizationEngine.kt`) and `FavoritesShuffle` (`FavoritesOrder.kt`); tests: `SeededShuffleTests.kt`.
- Home order on Android: sort and pin for the app run in `HomeOrder` (`PersonalizationEngine.kt`); the 30 minute reset after a long time away in `AwayReset.kt` (`HomeComeback`, called from `MainActivity` onStart and onStop); tests: `AwayResetTests.kt`.
- UI smoke test: `TabSmokeTests.swift` in the `QwavaUITests` target (tabs, plus `testSeeAllPageFitsAfterRotation`, which finds the daily questions See all link by the identifier `dailyArchiveSeeAll`, and `testYourSpaceInAnotherOrderFitsTheScreen`, which passes a reversed order as the launch argument `-qwava_space_order`); the debug only launch switch it uses lives in `UITestMode.swift` (read by `RootView`, `Analytics`, `MyQwavaView`, `SpaceNotificationAskCard`).
- Your Space section order: `SpaceSection.swift` (the sections, the default order, `SpaceLayout.repaired`, `SpaceLayoutStore` and its sync rule), drawn by `MyQwavaView.swift` (`visibleSections`, `sectionGap`), arranged in `SpaceArrangeView.swift`, synced as `spaceLayout` in `CloudSync.swift`; tests: `SpaceLayoutTests.swift`. Its two analytics events are sent from `SpaceArrangeView.swift`; tests: `SpaceOrderAnalyticsTests.swift`.
- Keep or leave question on sign in: `SignInMerge.swift`, called from `CloudSync.signedIn`; tests: `SignInMergeTests.swift`.
- Sync merge rules, one file per rule, each with its tests: `SavedQuestionsMerge.swift`, `FavoritesMerge.swift`, `SentQuestionsMerge.swift`, `SyncStamps.swift` (follow up and reminder dismissals), `PeopleStore.withoutOrphans`, next to `PlayCountMerge.swift`, `PlayStatsMerge.swift` and `SyncPruning.swift`. The stores only call them. `CloudSync.swift` itself (what loads and uploads when) has no unit tests; its flows are the sync hand tests under Before a release.
- Reload on coming to the front: `ForegroundRefresh.swift` (10 minute gap), called from `QwavaApp.swift`. The 30 day window for sent questions: `SentWindow.swift`, used by `MyQwavaView.swift` and `SpaceSentView.swift`.
- Quick Mix choices: saved under `qwava_mix_participants`, `qwava_mix_familiarity` and `qwava_mix_depth` on both platforms (`MixView.swift`, `QuickMixScreen.kt`); Reset settings removes them.

## Before a release

- **iOS:** run "iOS build and tests" on the Actions tab of qwava-app and wait for the green check.
- **iOS, by hand in Xcode:** run `TabSmokeTests` (QwavaUITests) on the iPhone SE with iOS 18, the iPhone 17 with iOS 26, the iPhone Duo closed with iOS 27 and an iPad (the rotation tests only count there); all green before the upload.
- **iOS, sync by hand, iPhone and iPad on one account (about ten minutes):** (1) sign out, play a deck as a guest, sign in: the keep or leave alert appears; (2) sign out, do nothing, sign in: no alert, everything back; (3) signed out, Your Space, Favorites and the saved questions are empty and the section order is the default; (4) airplane mode, heart a question, Sign out: "Sign out without saving?" appears and Cancel keeps everything; (5) on the iPhone unheart a question, remove a deck bookmark and delete one send, then pull down on the iPad: all three gone and they stay gone.
- **Android:** run "Android build and tests" on the Actions tab of qwava-android and wait for the green check.

## GitHub checks (qwava-app)

- `.github/workflows/random-check.yml`: runs on every push; flags unseeded random calls in SwiftUI view code.
- `.github/workflows/layout-check.yml`: runs on every push; flags `containerRelativeFrame` in SwiftUI code unless marked `// layout ok` (it froze Your Space on iOS 27.0 and 27.1).
- `.github/workflows/ios-build.yml`: runs only by hand, on a Mac runner; the full build plus QwavaTests.

## GitHub checks (qwava-android)

- `.github/workflows/random-check.yml`: runs on every push; flags unguarded random calls in Compose code.
- `.github/workflows/android-build.yml`: runs only by hand, on Linux; the unit tests in `app/src/test`, then the debug build. Writes `google-services.json` from the repository secret `GOOGLE_SERVICES_JSON`.

## This repo

- `/devlog/`: one file per month, one entry per session, newest at the bottom. The permanent dated record.
- `QUESTION_WRITING_RULES.md`: the rules for writing and reviewing deck questions. Read before any Decks content session.
- `DECK_COPY_RULES.md`: the rules for deck copy. Read before Decks and Copy sessions.
- `GERMAN_COPY_RULES.md`: the rules for the German version, register, length, punctuation and what never gets translated. Read before any translation session.
- `tools/build_content.py`: builds the content files from the sheet exports, checks them and reports what changed. How to run it is in `tools/README.md`. Every content export runs it.
- `tools/store_screenshots.py`: checks the App Store screenshot exports of a release and writes the upload files (both iPhone sizes, iPad, iPhone Duo, no alpha). How to run it is in `tools/README.md`. Check and report first, then build.
- The README holds the devlog rules.

