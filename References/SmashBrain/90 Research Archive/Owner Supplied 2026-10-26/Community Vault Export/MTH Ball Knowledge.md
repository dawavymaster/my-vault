> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
status: second-hand
updated: 2026-10-16
---
# MTH "ball knowledge" (Jay + Paxton, MTH Discord, Oct 2026) - owner pasted 2026-10-16
Second-hand advice from a studio that shipped My Singing Brainrots (~175k CCU peak) and Roll a Gnome. Their own targets, not universal facts.

## Lessons
- **Ads buy traffic, not a hit.** Start ~$15-25/day; MSB spent $15/day x 5 days ($75), then turned ads off once stats looked good. CTR says if the icon works. Ads = data for the algorithm.
- **First 5 minutes > next 5 hours.** Show the fantasy in the first 60 s, teach the loop, give progression, show what you're working toward (let me see players far ahead of me). Build the first session before the endgame.
- **Metrics:** 5-min new-user retention 60%+ (70-80% great). First Play Bounce Rate (leaving in < 60 s) is a Home recommendation signal with PTR, play days, playtime. Find the biggest drop in the first-session curve and replay that exact part as a new player.
- **D1 retention = unfinished business:** a zone almost reached, an upgrade almost affordable, a rare not yet found, a collection to finish. Daily rewards/streaks/quests/events are multipliers on top, not the reason.
- **Retention is 50% "I want to play" (fun core loop, variety) + 50% "I have a reason" (more progression, goals).** Expand what's already fun instead of adding random systems. Players should leave because they're done for today, not done with the game.
- **PTR still gates everything:** great stats are useless if nobody clicks (thumbnail, title, concept, fantasy).
- **Monetize pain points:** sell solutions to what players already want faster (Roll a Gnome's top sellers = skip the waiting). Mix price points; conversion rate alone misleads, watch ARPDAU. Never make the free game miserable to sell the fix.
- **Funnels:** track onboarding steps, first loop, zone reached, milestones in Creator Dashboard funnels; they show WHERE players drop.
- **AI:** decide yourself first, then use AI to attack the idea (why it fails, where the economy breaks, where a new player leaves).
- **Framework (Paxton):** Server / Shared / Client folders; reusable Data (server-owned, replicated), Network, Sounds, Particles, UI manager, Configs. Our Swoozy template already is this.

## What it means for UFO for Eggs
- First 60 s must reach a launch + extraction; the first chicken + cash within ~2-3 min. Show big rare animals and far-zone UFOs of other players at spawn (the "I want that" thing).
- Always leave a visible next goal: next zone gate on the zone bar, next upgrade price on the boards, uncollected index entries.
- Funnels already planned (join -> train -> board -> stop -> extract -> safe -> place -> upgrade); make sure every step fires.
- Best monetization fit: skip hatch timer, stat multipliers, extra pen cells - never paid escapes.
- Related: MASTER_DIGEST (Part 36 mentor knowledge), [[Design Rules]], [[Game Dev Playbook]].

## Added 2026-10-21 (owner paste, posts 2026-10-02 to 2026-10-21)
Only points the Lessons above did not already have. Source: MTH Discord paste 2026-10-21. Still second-hand anecdotes from one studio. Market cross-checks: 00 Market Research MOC.
- **2026-10-02 Jay - you don't need $100+/day.** More spend buys more visibility, not more desire to click. Good concept + very clickable icon + strong game: even **$5/day** works. Low clicks or instant leaves are not fixed by 10x spend. MSB launch: **$25/day**, the algorithm picked it up **~7 days later**, peak **~175k CCU** the week after. (The 10-09 post says $15/day x 5 days; the two posts give different numbers, so treat both as rough.)
- **2026-10-03 Jay - don't make players grind to reach the fun.** Let them feel the fun at once, then grind for BETTER versions (show the dragon). 10 h of content is wasted if the average new player leaves at 8 min.
- **2026-10-05 Jay - pacing.** Players keep achieving while always seeing something bigger; the next goal is already in their head when one finishes. Return systems (daily, streaks, quests, rotating shops, events, limited items, new content) are layered on after that.
- **2026-10-06 Jay - "more stuff" = more of what they already enjoy.** Racing: harder races, new maps, faster vehicles. Collecting: better and harder finds, new places. Upgrading: upgrades that change how you play.
- **2026-10-08 Jay - first 60 s.** No 3-minute tutorial, no confused walking. The next 4 min keep giving: core loop, rewards, something new, a clear goal. (Same day: paid "Inner Circle" group, $29/month, rblxdevs.com. Context only, not a recommendation.)
- **2026-10-09 Jay - when to spend more.** Big spend only once the game is validated and you want faster data: you pay for faster testing, not for success. Sponsored ads are more competitive now. Home recommendations use several signals; good stats raise the odds, no guarantee.
- **2026-10-11 Jay - pain points.** Roll a Gnome sold **several** wait-skip products, all top sellers (gardens grow, players wait). Invested players spend. A high conversion on 2-3 R$ items earns little; check ARPDAU.
- **2026-10-13 Jay - funnel example.** 1,000 start, 400 finish = 40 % completion; 900 -> 850 -> 450 = step 3 is the leak. Funnels are in the Creator Dashboard, but only if the game fires the events.
- **2026-10-15 Paxton - framework + AI.** Give the AI the framework so it builds around it; one Network module, sounds/particles tied to the mute settings, one UI open/close manager. "Don't overcomplicate it." He shipped whole games in 24 h with a framework before AI. (Jay, same day: thumbnail-prompt tips, image not pasted; TikTok series https://www.tiktok.com/t/ZTf1MpELJ/)
- **2026-10-16 Paxton - play other games as a developer.** Ask WHY for every choice (Pet Simulator 99: onboarding, zone structure, minigames, rewarding upgrades, always something new) and what problem it solves. Understand, don't copy blindly; know what you'd change.
- **2026-10-19 Jay - higher CTR.** The thumbnail must read in **about 1 second**, match the game (Steal an Egg shows its fantasy at once) and give a reason to click. **The title matters as much**; thumbnail + title work together, and the concept must be easy to get. High CTR is not a good game; the game must deliver what the thumbnail promised.
- **2026-10-21 Jay - raise New User First Session Retention.** Player is doing the core fantasy **within 30 s** (no 2-minute map walk). Teach ONE thing at a time, when it becomes relevant. Reward early (first upgrade, pet, unlock). Always a clear next objective. Test with someone who has NEVER played; watch without explaining; note confusion, hesitation, and where the fun stops. The curve says WHERE, watching says WHY.

## What this means for UFO for Eggs (action checklist 2026-10-21)
Tags: **HAS** = in the game (code), **PARTIAL**, **MISSING**, **UNVERIFIED** = built but not seen working in Studio/live. Judged from `STATUS.md` (bottom), `DECISIONS.md` (newest), `Release Readiness 2026-10-19.md`, `HANDOFF 2026-10-21.md`, `Analytics Plan.md` and `UfoConfig.luau` (products). Money items are suggestions for the owner.

**First 5 minutes**
- [ ] **Funnel events cover the first 5 min** - HAS (code): 13-step Onboarding funnel (Joined -> FirstPadPrompt -> FirstLaunch -> FirstExtract -> FirstEscape -> FirstEggPlaced -> FirstHatch -> FirstCash -> FirstUpgrade -> FirstTrain -> TutorialDone -> FirstPenExpand -> FirstRebirth) + Session funnel (Joined, Min2, Min5, Min10...). Studio selftest passes; live data UNVERIFIED until launch. Check: day 1 after publish, every Onboarding step has data in the Creator Dashboard.
- [ ] **New-user 5-min retention 60 %+ (Jay's target, not a platform benchmark)** - PARTIAL: the Session funnel counts every join, not only new players. Check: read the Dashboard's new-user first-session retention curve; Onboarding `Joined` -> `FirstHatch` should be >= 60 %. Find the biggest drop and replay it as a new player.
- [ ] **Core fantasy within 30 s** (Joined -> FirstLaunch <= 30 s; first egg home <= ~90 s) - UNVERIFIED: tutorial step 1 is the launch pad, but no timed fresh-profile run yet (TAE Polish audit row 2 open; one kid-playtest run got stuck on "Launch your UFO!" on 10-19, later run OK). Check: stopwatch 3 fresh-profile runs.
- [ ] **Teach one thing at a time** - HAS: 11-step tutorial driven by gameplay (launch, grab, escape, place, hatch, collect, upgrade, train). Check: each step names one action only; Rebirth/Wheel/Helper are not shown before they matter.
- [ ] **Reward early** - HAS: first Wobblechick hatch + Cash; Speed L1 cut to $80 (~25 s after the tutorial hatch) on 2026-10-20 so run 2 isn't a guaranteed catch.
- [ ] **Always a clear next objective** - UNVERIFIED: objective banner after the tutorial is on the Release Readiness unverified list; zone bar showing the next zone HAS.
- [ ] **Show the "dragon"** (players far ahead, big rares) - PARTIAL: other plots, leaderboards and big-egg effects exist; multiplayer view never tested with 2 players. Check: from spawn, another player's best animal/UFO is visible.
- [ ] **Never-played test, watch without explaining** - MISSING: only agent "kid playtest" seats so far. Action: owner watches one real child who has never played, says nothing, writes down each hesitation.
- [ ] **Build the first session before the endgame** - PARTIAL: 9 zones + 18 Thrust levels exist while the first session is still unverified. Suggestion: no new zones until the first live 5-min and D1 numbers are in.

**Retention (D1)**
- [ ] **Unfinished business at logout** - HAS: zone bar, Index, pen steps (1/3/6/9), rebirth, growing eggs, offline Cash card. PARTIAL: "your eggs finished hatching" / "free spin ready" notifications wait on the owner's API key + strings (Notifications Setup.md).
- [ ] **Return systems as multipliers only** - HAS: daily rewards, playtime gifts, quests, wheel, Daily Deal, events, Friend Boost.

**Monetization (suggestions for the owner)**
- [ ] **Wait-skip products** - HAS: Hatch Now R$3/6/9/15/25 by time left, Grow All! R$9, Fast Hatch pass R$199, x2 Hatch 15 min R$9, x3 Offline Cash R$12, Faster Helper R$199. Check after launch: rank products by Robux in Monetization; if skips lead (as in Roll a Gnome), that confirms the fit.
- [ ] **Watch ARPDAU, not conversion** - PARTIAL: many items are R$3-15 (Hatch Now, Grow All, boosts). Jay: high conversion on tiny items earns little. Check revenue share of < R$20 items in week 1; the owner decides any price change.
- [ ] **Several price points** - HAS: R$3 up to R$3,999 (Skip Rebirth VI), passes R$99-249, Starter R$49, Pro R$99, cash packs R$9-399.
- [ ] **Free game not miserable** - HAS: no paid escapes, flight speed or zone unlocks (Lune test `no_pay_to_escape`); paid random items PolicyService-gated with odds shown.

**CTR / PTR and ads (suggestions for the owner)**
- [ ] **Thumbnail reads in ~1 s and shows the fantasy** - PARTIAL: owner icon + Thumbnail 1 (alien egg / UFO, 2026-10-17); 3-5 thumbnails planned in the Asset Requests (UFO beaming an egg, chase, pen). Check: shrink each to phone-tile size; can a kid say what you do in the game?
- [ ] **Title + thumbnail together** - HAS: "UFO for Eggs" says the fantasy plainly. Check the thumbnail shows a UFO + an egg in the same frame.
- [ ] **Game delivers the thumbnail's promise** - HAS: the alien monster from the thumbnail is the zone-1 guardian, starter UFO matches the icon (DECISIONS 2026-10-17).
- [ ] **Ads as data, small** - PARTIAL: plan says $15-25/day x 5 days (Metrics and Pacing Report). Jay says $5/day can work. Check CTR and first-play bounce daily; if low, fix icon/first minute, don't raise spend.

**Process**
- [ ] **AI attacks decisions, doesn't make them** - HAS: audit/breaker seats; keep owner rulings final.
- [ ] **Play other games as a developer** - HAS: TAE compare rounds R6-R14; add a "why does TAE do this" column next time.

