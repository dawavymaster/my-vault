> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab Polish Prompt (revenue + players + retention)

Paste into the Catch a Crab chat once its systems exist. Everything Build A Nest learned on 2026-10-03/04 about polishing for revenue, players and retention. Related: [[Catch a Crab]], [[Build a Nest]], [[Playtest Report 2026-10-04]], [[Analytics Log]].

```
Catch a Crab's systems are built. Now POLISH AND IMPROVE it for the most players, retention and revenue. Work in rounds:
measure -> pick the biggest problem -> fix -> test on all devices -> publish -> log -> repeat. Tell me what you changed after each round.

BEFORE STARTING (every round): use your skills (roblox-dev, roblox-ui, superpowers), read the vault (Design Rules, Lessons Learned,
Catch a Crab, Playtest Report 2026-10-04, Analytics Log, Growth/, Robux Prices, Roblox Wiki "Analytics and Growth" +
"Monetization and Economy") and run `graphify query "Build a Nest retention revenue polish"` in C:\Users\<user>\Notes\Roblox.
Build A Nest (.tools\BuildANest\*.luau) is the worked example of almost everything below - READ it, never edit it.

1. MEASURE (Creator Hub in the built-in browser; ask me to sign in if it's signed out - never type passwords)
- Funnels (onboarding + up to 10 recurring), retention D1/D7, session length, Error report (near real time), economy, custom events,
  Ads Manager (CTR, cost per play). Funnels/retention lag ~5 h - check "Data last updated". Under ~50 users = hints, not proof.
- Run the PaceBot (copy .tools\BuildANest\PaceBot.luau): time to each zone, first rebirth, when content runs out.
- Play it yourself as a NEW player on iphone_14 (most players are on phones).

2. FIRST 10 MINUTES (biggest lever)
- Tutorial with a solid yellow spotlight + dark shade + arrow, then a part 2 that teaches the next systems (collect again, upgrade,
  Index, daily reward, "fill this to rebirth"). "Have fun!" only at the very end. Steps must survive players doing things early.
- First rebirth reachable in ~10-15 min of real play (Build A Nest: 60% quit right before it at $250K -> $150K). Next Goal bar always
  shows the next target. Never let a new player see a pop-up during the tutorial.

3. RETENTION
- 7-day daily rewards (exclusive Day 7 crab), daily quests (3 a day + bonus), playtime gifts up to 2 hours (they reset each visit),
  Index with milestone rewards, Rebirth + Rebirth Shop, weekly events (Saturday Admin Abuse; a Sunday special like Build A Nest's
  "Rainbow Sunday"), tide weather + mutations, What's New panel per update (bump NewsVersion, lines <= ~28 chars).
- Phone notifications: opt-in prompt after a daily claim + "your daily reward is ready" next day (Open Cloud package).
- Friends: friend boost (%), "<name> JOINED!" reward, invite prompt at a happy moment.

4. REVENUE (kid-friendly, honest)
- Lots of cheap buys 5-36 R$, charm prices 99/149/199/249, managed pricing OFF. Starter Pack (real 24 h), Daily Deal (real timer),
  a cheap first-buy card right after the FIRST rebirth (dimmed background, never on top of another window), "get the rest" for small gaps,
  2x boosts, server-wide items (Server Luck, paid tide weather like Build A Nest's weather products), gifting every pass.
- Sell things where players look: tapping a boost/weather icon opens the shop at that section. Thank-you card after every buy; rainbow
  global chat line only for gamepass buys/gifts. No fake limited offers, never reward likes/favourites, real odds shown.
- Rewarded video ads card (only shows when Roblox has an ad; needs eligibility: questionnaire + 2K MAU).

5. MOBILE + FEEL
- Same layout as PC, just scaled. NO buttons inside Roblox's move area (move the DynamicThumbstickFrame to start ~55% down and keep tiles
  above it; re-apply on resize). Windows ~90% wide, scroll, never under the top bar. Swipe-safe taps. Text >= ~22 px on phones.
- Juice: pops, sounds on every action, confetti only for big moments, calm loading screen (wallpaper 0.6 + shade 0.5).
- Performance: destroy closed windows' contents, one animation loop per screen, particles capped, phones get fewer.

6. GAME PAGE + GROWTH (ask me before changing anything public)
- Icon + 3 thumbnails + gameplay video, clear description of the real features, Discord as a Social Link (never a URL in the
  description; permanent invite https://discord.gg/sqrGdq7cTc), codes posted in Discord.

RULES THAT NEVER CHANGE: server validates everything; admins = owner 3744109040 + B13 352164159 with two server locks; Studio never
touches live data (_Studio names); HTTP off when publishing; never change privacy; kid-friendly; Free Icon Pack v3.1 "1st Outline 256px"
icons only; studs look, FredokaOne, no z-fighting; one badge.

EVERY ROUND ENDS WITH: selftest passing, screenshots on iphone_14 / iphone_16_pro_max / ipad_9th_generation / hd_1080 (show me),
installed in EDIT mode, saved + published with SaveStudio.ps1 "Catch" -Publish, version checked on Creator Hub, vault Changelog /
Lessons / Design Rules / Analytics Log / Request History updated (graphify --update only when no other chat is running one).
```
