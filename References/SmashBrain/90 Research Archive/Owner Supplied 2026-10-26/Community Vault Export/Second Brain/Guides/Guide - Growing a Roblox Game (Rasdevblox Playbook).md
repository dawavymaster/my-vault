> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
source: "https://www.youtube.com/@rasdevblox"
---
# Guide - Growing a Roblox Game (Rasdevblox Playbook)

**Use this for:** taking a game from idea to its first real players. It condenses 48 videos from Channel - Rasdevblox into one checklist, and everything the creator claims about Roblox features was checked against the official docs (see *What was verified* at the bottom).

**The whole channel in one line:** pick a proven idea people already want, make the icon and title earn the click, make the first 60 seconds fun and obvious, give a reason to come back tomorrow, then seed a little traffic and fix your single worst number, one change at a time.

## 1. Idea and niche
- [ ] Pass the **one-sentence test**: "Fortnite: last player alive wins." If you can't say yours in one sentence, simplify. Video - Rasdevblox roblox growth, for idiots like me, Video - Rasdevblox every reason your roblox game has 0 players (ranked)
- [ ] **Remix, don't invent, and don't clone.** Combine 2-3 proven mechanics plus one twist ("steal like an artist"). A 1:1 copy fades. Video - Rasdevblox how to get a good roblox game idea (that make MILLIONS), Video - Rasdevblox how to start a successful roblox game in 2026
- [ ] Look for ideas off Roblox: app stores, Fortnite's browse tab, trending YouTube/TikTok, and real-life games (hide and seek, floor is lava, survive X nights). Video - Rasdevblox every way to get players on roblox (ranked), Video - Rasdevblox how to get infinite roblox game ideas that make millions, Video - Rasdevblox how to find MILLION dollar roblox game ideas
- [ ] Pick a niche you can win: obbies, tycoons and sims are easy to build but saturated, so they need a twist; horror and RPGs are harder but have less competition at the top. Video - Rasdevblox how to pick the BEST niche on Roblox
- [ ] Run the **console test**: would friends watching put their phones down? Add stakes (something to lose). Video - Rasdevblox every reason your roblox game has 0 players (ranked)
- [ ] Scope an **MVP**: one map, one loop (Jailbreak started with a prison, a bank and cars). Ship in weeks, not years. Video - Rasdevblox roblox growth, for idiots like me, Video - Rasdevblox every step to actually make your dream roblox game (and make money)
- Case study: Video - Rasdevblox How 99 Nights Beat Roblox: trend combination + title-is-the-pitch + one mascot icon + co-op loop.

## 2. Icon, thumbnail and title (packaging)
- [ ] Icon: **one focal point**, high contrast, a readable exaggerated emotion, a simple background, 0-2 big words, a little intrigue (Doors, Rainbow Friends). Avoid generic AI-looking art and raw screenshots. Video - Rasdevblox how to make a killer roblox icon (and blow up), Video - Rasdevblox how to realistically explode on roblox in 3 minutes
- [ ] **Two-second / glance test**: show it for 2 s; can a stranger say what the game is? Check it at phone size. Video - Rasdevblox how to make a killer roblox icon (and blow up), Video - Rasdevblox If I Had 0 Players on Roblox, I'd Do THIS
- [ ] Title: short, clean, no emoji spam or "New ... 2". He contradicts himself (mysterious "Doors" vs "say exactly what it is"), so choose per genre and test. Video - Rasdevblox how to realistically explode on roblox in 3 minutes, Video - Rasdevblox how to get your first players in 5 minutes
- [ ] Thumbnails (16:9): show the game looking fun to a kid. Upload 2-5 and let thumbnail personalization test them.
- [ ] Change **one element at a time** and wait about a week before judging. Video - Rasdevblox how to trick the roblox algorithm into growing your game, Video - Rasdevblox How To Grow A Small Roblox Game
- See also Thumbnails and Icons and Skill - Logo and Graphic Design.

## 3. First session (first 60 seconds)
- [ ] An instant reward in 0-5 s (coins, speed, a pet). Video - Rasdevblox DOUBLE your players with THIS easy trick
- [ ] Clear direction: an arrow, one line of text, one objective at a time; no loading screens, no confusing menus, no long tutorial. Video - Rasdevblox how to get your first players in 5 minutes, Video - Rasdevblox If I Had 0 Players on Roblox, I'd Do THIS
- [ ] Fun within ~8-15 s (Slap Battles-style). Video - Rasdevblox 10 easy ways to make the roblox algorithm push your game, Video - Rasdevblox roblox growth, for idiots like me
- [ ] No purchase prompts in the first session. Video - Rasdevblox DOUBLE your players with THIS easy trick
- Why: Roblox tracks first-play bounce (sessions under 60 s and 61-180 s), which is verified below.

## 4. Core loop and reasons to return
- [ ] Write your loop as **action -> reward -> reason to repeat** (click, earn, upgrade, rebirth). Video - Rasdevblox how to keep players addicted to your roblox game
- [ ] Visible progression (XP bars, levels, per-item progress; XP even for a loss). Video - Rasdevblox how to keep players addicted to your roblox game
- [ ] D1 hooks: daily reward or streak, daily quests, events. See [[Guide - Daily Rewards with DataStore]]. Video - Rasdevblox how to make the roblox algorithm love your game
- [ ] D7+ hooks: rebirth/prestige, rare hunts, trading, seasonal content, leaderboards ([[Guide - Leaderstats and Leaderboards]]). Video - Rasdevblox how to make the roblox algorithm love your game, Video - Rasdevblox every reason your roblox game has 0 players (ranked)
- [ ] Social: an invite button (`SocialService:PromptGameInvite`, verified), group goals, co-play. Co-play is an official signal. Video - Rasdevblox every way to get players on roblox (ranked), Video - Rasdevblox how to keep players addicted to your roblox game
- [ ] A favorite prompt (`AvatarEditorService:PromptSetFavorite`, verified). Video - Rasdevblox 10 easy ways to make the roblox algorithm push your game
- [ ] Sessions: instant matchmaking and no dead time. Don't rely on AFK padding, because it isn't verified that idle time counts. Video - Rasdevblox how to make the roblox algorithm love your game
- **Ethics line:** the channel also teaches casino-style tricks (Video - Rasdevblox the dark method to grow your roblox game, Video - Rasdevblox how to keep players addicted to your roblox game). Use streaks to reward coming back, not to punish leaving. Avoid pressure wording with kids, because Roblox's guidance says to avoid "LAST CHANCE, ACT NOW".

## 5. First players and algorithm signals
- [ ] Publish in **Beta Mode** first if you want feedback before a full launch.
- [ ] Make sure you meet the **publishing requirements** for the audience you want (see below; all-ages needs verification, 2FA, a questionnaire, a fee option, and 250 highly engaged plays). Video - Rasdevblox 10 things every roblox dev hates, Video - Rasdevblox The New Rules of the Algorithm (2026)
- [ ] **Seed data** cheaply: small ads plus free channels (TikTok/Shorts clips of real gameplay, Discord, dev communities, friends). The goal is data, not a spike. Video - Rasdevblox the entire roblox algorithm explained in 3 minutes, Video - Rasdevblox how to make the roblox algorithm love your game, Video - Rasdevblox your roblox game has ZERO players, and here's why
- [ ] Don't run ads until players stay; ads can't fix a game problem. Video - Rasdevblox If I Had 0 Players on Roblox, I'd Do THIS, Video - Rasdevblox How To Grow A Small Roblox Game
- [ ] Build an audience before launch: devlogs on one platform for weeks ahead. Video - Rasdevblox roblox growth, for idiots like me
- [ ] Open Creator Hub analytics and fix the **single worst** number: play-through rate -> packaging; first-play bounce -> first minute; short sessions -> content/pacing; D1 -> hook; D7 -> long-term goals; low spend -> fair offers. Wait a week, then repeat. Video - Rasdevblox how to trick the roblox algorithm into growing your game, Video - Rasdevblox The Most Valuable Roblox Algorithm Video You'll Ever Watch, Video - Rasdevblox every way to get players on roblox (ranked)
- How traffic sources fit together: Video - Rasdevblox Every Way a Game Gets Players, Explained in 6 Minutes. See Analytics and Retention Metrics, Advertising and Sponsorships, Social Media Marketing.

## 6. Updates and monetization
- [ ] Monetize with cosmetics, convenience and speed; never lock core gameplay or go pay-to-win; use small, optional prompts. Video - Rasdevblox how to make the roblox algorithm love your game, Video - Rasdevblox 10 easy ways to make the roblox algorithm push your game
- [ ] If you sell anything random (eggs, crates, spins, keys, luck boosts), show **all outcomes with percentages before purchase**, and gate them with `PolicyService` (`ArePaidRandomItemsRestricted`). These rules are verified. See [[Guide - Game Passes and Developer Products Shop]], Game Passes, Developer Products.
- [ ] Update consistently with limited events. See LiveOps and Events. Video - Rasdevblox 10 easy ways to make the roblox algorithm push your game
- [ ] Reinvest once something works, and make many small games for reps rather than one forever-project. Video - Rasdevblox 10 Stages of Roblox Devs, Video - Rasdevblox If I Had 0 Players on Roblox, I'd Do THIS
- Reality check on earnings: Video - Rasdevblox How Much Do Slop Games Actually Make, Video - Rasdevblox What $100,000 Buys You Inside a Kids' Game.

## Mindset
- Finishing a game and growing it are separate skills. Most devs stall at "first traction you can't explain", so write down what changed when numbers moved. Video - Rasdevblox 10 Stages of Roblox Devs, Video - Rasdevblox the 7 levels of growing on roblox, Video - Rasdevblox 10 things every roblox dev hates

## What was verified (create.roblox.com/docs and Roblox Help, Oct 23, 2026)
- **Discovery signals:** play-through rate; first-play bounce (<60 s and 61-180 s); D1, D2-7 and D8-28 retention; playtime (capped at 60 min per session); co-play; qualified sessions; spend. The creator's "CTR" corresponds to Roblox's **play-through rate**; his "under 3%" threshold is **not** an official number.
- **Ads Manager:** ads bring sessions but don't directly change Recommended For You ranking. His specific bid and budget numbers were **not verified**.
- **Beta Mode** exists for pre-launch testing.
- **Images:** icons 512×512; thumbnails 16:9 (1920×1080, under 3 MB); thumbnail personalization uses 2-5 images.
- **Publishing requirements:**
  - Personal use: any account in good standing.
  - Trusted Friends/16+: an age check.
  - All ages (Kids 5-8 / Select 9-15) needs all of these:
    - identity: ID verification if 18+, facial age estimation if under 18, a parent link if under 13
    - 2FA
    - the Maturity & Compliance questionnaire
    - one of: a refundable 1,000 Robux fee, a 50,000 Robux expedited review, or 2 consecutive months of an active Plus/Premium subscription
    - 250 unique plays from highly engaged, age-checked 16+ users within 60 days (shown in the Audience Reach dashboard)
  - This confirms the creator's "250 highly engaged players" figure. His "$5/month subscription to publish" is only one of the fee options.
- **APIs:** `SocialService:PromptGameInvite`, `AvatarEditorService:PromptSetFavorite`, `PolicyService:GetPolicyInfoForPlayerAsync` (`ArePaidRandomItemsRestricted`, `IsPaidItemTradingAllowed`).
- **Paid random items policy:** every outcome and its percentage must be shown before purchase (the total is 100%). This also applies to keys or tickets bought with Robux-bought currency and to luck boosts. Free random rewards don't need odds.
- **Younger audiences:** avoid pushy, urgent purchase wording; PolicyService integration is required.
- **Not verified:** his revenue figures, CCU anecdotes, ad cost-per-player numbers, the session-length targets (10-15 min), whether AFK time counts, and anything his own website reports.

## Not covered on purpose
The channel occasionally mentions faked analytics, botting or fake engagement, but only to criticize them. They're against Roblox's rules and aren't included here.

## Related
- Skill - Game Design · Skill - Monetization · Skill - Logo and Graphic Design · Skill - UI and GUI
- Roblox Policies and Age Guidelines · Business and Growth Home

Back to Second Brain Home
