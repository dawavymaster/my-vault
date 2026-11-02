> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# How Roblox players, retention, and revenue work

Written 2026-10-02 for Claude. This is how the systems work. Numbers below are only the ones already taken from the +1 Anime Awakening Creator Hub. Anything without a number is a mechanism, not a measurement.

Live game: +1 Anime Awakening. Experience 10767673359. Place 70614926971178.

## Where a player comes from

A person has to see the game, tap it, and join. Those are different steps.

- Sponsored ads. You pay for impressions. A click is not a play. Plays can lag about 48 hours in Ads Manager. On 2026-10-02 the Awakening campaign had 34.2K impressions, 1,029 clicks (about 3%), and 163 new players from sponsored ads.
- Home recommendations. Roblox only fills this after real people join from "Recommended for You" and stick around. Awakening's Home Recommendations tab was empty. Zero impressions there means the algorithm has not started pushing the game.
- Search, friends, teleport, portal ads, continue play, featured. On that same pull, friends were 8 and other was 11. Search, teleport, portal, continue, and featured were 0.
- The icon and thumbnail decide the tap. The first minute decides if the tap becomes a session Roblox will recommend later.

Audience reach is a gate. Awakening was on Ages 16+ and trusted friends. Content rating was Minimal, but the questionnaire flagged a media feed the game does not have. Highly engaged players were 0 of 250. "Highly engaged" means real accounts that spent Robux in the last 60 days. Until reach widens, most kids never see the game. Expedited review was 50,000 Robux and is not recommended.

## What "a player" means in the hub

- Visit: they joined at least once. Awakening had 508 total visits on that pull. Visits are not people still playing.
- New user: first play in the window.
- DAU: distinct people who played that day. The 7-day chart said DAU 5 and was stale. The live server the same day showed 3 players, all on computer.
- Impression: the tile was shown. Click: they tapped. Play: they actually joined. Do not treat those as the same number.
- Not-interested rate: people who dismissed the tile. Awakening's was 0 on that pull, on a tiny sample.

## Session and retention

- Session length: how long one visit lasts. The lagged chart said about 0.7 minutes and looked broken next to a live place average of 6.5 minutes. Trust the fresher place number, and say which one you mean.
- First-session retention: share still playing after 5 minutes. The lagged chart said 26% and the sample was tiny.
- D1: of people who first played on a day, the share who come back the next day.
- D7 and D30: same idea at a week and a month.
- Stickiness: DAU divided by MAU. A high number means the same people return. Awakening's lagged stickiness was 7%, on a tiny base.
- The hub lags about 2 days. A chart that ends before a publish does not describe the new version. Compare cohorts only after the new version has its own days.

A recommendation loop needs play-through and a return. Ads can fill the top. They do not create D1. If people leave before a win, Roblox has nothing good to recommend.

## The funnel, in play order

Awakening onboarding, last 28 days before the late 2026-10-02 fixes:

Joined 395, trained on bag 346 (87.6%), gained 10 power 333, entered stage 1 320, beat stage 1 316, collected the win 297, bought a fighter 290, hatched 280, finished tutorial 278. Then first rebirth 63. That is 22.7% of finishers. That was the biggest drop.

Stages: 283 at stage 1, then 218, 147, 105, 80, and stage 6 fell to 36 (55% churn). Stage 6 was the boss at 20K power. Later stages held most of the small group that remained.

Rebirths: 63, 40, 29, then almost nobody quit through rebirth 10. The second rebirth also improved after rebirth was made easier (40 of 63, 63.5%).

Read a drop as "the step is unclear, too hard, or not worth it." Do not add a new system on top of a drop.

## Revenue

Roblox pays the creator a share of Robux players spend. The hub shows Robux, not dollars. DevEx is a later cash-out and was not measured here.

Two product types:

- Passes: bought once, kept. Awakening passes included VIP 199, Auto Rebirth 149, character passes from 270 to 540, training passes from 90 to 585, Starter Pack 19, 2x Speed 29.
- Developer products: can be bought again. Lucky spins 19, 79, 199. Power boosts 36, 180, 360. Revive 9. Revenge 18. Some 10x wins products at 59 and 75.

On that pull, 152 buy prompts were shown and 5 were purchased (3.3%). The store was opened 27 times and an item was clicked 3 times (11%). Hourly spend over 3 days was 87 Robux, 76 from passes and 11 from developer products. Payer conversion on the lagged daily chart was about 0.04%. Those charts undercount a day that has not closed.

What the numbers mean:

- Prompt shown vs bought: did the ask show up at a moment they understood.
- Store open vs click: did they even look at an item.
- Robux per paying user: only meaningful after there are payers. Do not average a handful of Robux across empty days and call it a price test.
- Do not change Robux prices unless the owner asks. A weak prompt is usually timing, not the price.

Premium, regional pricing, and price optimization exist in Roblox. They were not turned on as a strategy in this note. Do not assume they are on.

## Other stats worth naming

- Favorites: people who saved the game. Not a retention number.
- Concurrent and server size: who is in a server right now. Awakening's live peak that day was 3. Server size on a different game (Build a Racetrack) was 6. Small is normal early.
- Crash rate and memory: Awakening client crash rate was 0. Average client memory was 1.42 GB, up from 0.68 GB the day before. Frame time P10 was 54 fps. Worth watching, not a rewrite by itself.
- Errors: asset fetch failures and sound timeouts can be Roblox hiccups. Script errors are the ones Claude should treat as bugs. That day's 176 errors had no script errors.
- Notifications opt-in: the share who allow Roblox to ping them. Not in the 2026-10-02 pull. When it is, it is a return channel, not a new player channel.
- Qualified play and play-through: Roblox's recommendation signals. They stay empty until organic joins exist. You cannot type them in.

## What to optimize, in order

1. Can a new player get a win in the first minute.
2. Can a tutorial finisher rebirth once and understand why.
3. Can they pass the first hard wall (Stage 6 on Awakening).
4. Only then ask for Robux, after that win, for one thing they already understand.
5. Only then expect Home recommendations. Ads keep filling the top while 1 through 4 are weak. They do not replace them.

## Build a Nest

Separate game. Do not mix its design with Awakening's funnel. Its reference for "numbers that feel good" is the cash-per-second climb, offline earnings, rebirth that expands the plot, and a friend cash bonus. None of those are live stats yet. There is no Creator Hub row for Build a Nest in this note.
