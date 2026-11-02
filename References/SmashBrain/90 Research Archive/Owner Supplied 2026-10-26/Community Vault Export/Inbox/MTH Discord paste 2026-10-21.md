> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: source
source: MTH Discord (Jay [MTH], Paxton [MTH]) "ball knowledge" channel, pasted by owner 2026-10-21
status: raw - merge into MTH Ball Knowledge
---
# MTH Discord posts, 2026-10-02 to 2026-10-21 (condensed by Claude, the owner's paste)
merged into MTH Ball Knowledge 2026-10-21

## 2026-10-02 Jay: you don't need $100+/day on Roblox ads
- Ad system: more spend = more visibility bought, not more desire to click. Good concept + HIGHLY clickable icon + strong game = even $5/day works; CTR tells you whether the creative works.
- My Singing Brainrots launch: $25/day; ~7 days later the algorithm picked it up; peaked ~175,000 CCU the following week.
- "Ads buy traffic. They don't buy a hit." Low clicks or instant leaves aren't fixed by 10x spend.

## 2026-10-03 Jay: first 5 minutes matter more than the next 5 hours
- First session must show the fantasy, teach the core loop, give progression, and show what you're working towards.
- Don't make players grind to reach the fun; let them feel it immediately, then grind for BETTER versions. Show the dragon; show players far ahead so they want what those players have.
- 10 h of content is wasted if the average new player leaves at 8 min. Build the first session before the endgame.

## 2026-10-04 Jay: AI is making some devs worse
- Don't ask AI to decide the idea, loop, monetization, balance and thumbnail. Decide first, then use AI to attack it: why could it fail, where do players progress too fast or get bored, where would a new player leave.

## 2026-10-05 Jay: how to actually improve D1 retention
- Give players "unfinished business": an unreached zone, an upgrade being saved for, a rare item not yet gotten, a collection to finish, something they were close to.
- Pacing: constantly achieving while always seeing something bigger; a new goal is already in their head when one finishes.
- Then layer return systems (daily rewards, streaks, quests, rotating shops, events, limited items, new content); they shouldn't be the only reason.
- Retention + playtime need PTR too: they had a game with crazy stats except PTR. Thumbnail, title, concept and fantasy must make people want to play.

## 2026-10-06 Jay: retention systems can't save a boring game
- Retention = 50% "I WANT to play again" (fun loop, good progression, variety, unseen content) + 50% "I have a REASON to" (progression ahead, zones, items, quests, events, updates, timers).
- "More stuff" = expand what players already enjoy (racing: harder races, new maps, faster vehicles; collecting: better and harder finds, new places; upgrading: upgrades that change how you play).
- Players should leave because they're done for TODAY, not done with the GAME. Daily rewards, streaks, index and quests are multipliers on a game players already want to open.

## 2026-10-08 Jay: paid program poll (113 yes / 51 no); later launched as "Inner Circle", $29/month, rblxdevs.com (closed 10-19, reopening slots). Not relevant to the build; context only.

## 2026-10-08 Jay: first 5 minutes can make or break the game
- Metric: New User First Session Retention (% of new players still playing after X min). His targets: 60%+ at 5 min; 70-80% incredible (his targets, not universal genre benchmarks).
- First 60 s show why they clicked; no 3-minute tutorial or confused walking. The next 4 min keep delivering: core loop, rewards, something new, a clear goal.
- Metric: First Play Bounce Rate (leave after a very short session, incl. < 60 s); higher = worse. Per Jay, Roblox treats it as an important Home recommendation signal alongside PTR, play days and playtime.
- Method: open analytics, find the biggest drop in the first-session retention curve, replay that exact part as a newcomer (confused? bored? waiting? stuck? fun not reached yet?), fix that before adding zones.

## 2026-10-09 Jay: stop wasting money on ads
- Recommends starting ~$15-25/day (harder to say now that sponsored ads are more competitive).
- My Singing Brainrots: $15/day for 5 days = $75 total; stats looked good, ads turned OFF, the game blew up, ROI "nuts". "Ads = data for the Roblox algo."
- Aggressive spend only makes sense when confident and validated and wanting faster data (paying for faster testing, not success). Recommendations depend on multiple signals; good stats improve chances, no guarantee.

## 2026-10-11 Jay: monetize the pain points
- Sell what players want faster, are waiting for, are blocked by, or would find convenient.
- Roll a Gnome (one of their best-monetized games ever): gardens grow and players wait, so multiple wait-skip products became top sellers.
- The game must still be fun; invested players spend.
- Conversion rate (% who buy) vs ARPDAU (revenue per daily active user): a high conversion on 2-3 R$ items earns little. Have useful products at several price points.
- Don't make the free experience miserable to sell the fix.

## 2026-10-13 Jay: use funnel analytics
- Funnels track how many players pass each step (e.g. join -> first task -> first reward -> first upgrade -> tutorial done). Example: 1,000 start, 400 finish = 40% completion; 900 -> 850 -> 450 at step 3 = the drop-off to investigate.
- They show WHERE, not WHY. Use them for the tutorial, reaching zones, first loop completion, milestones, onboarding. Built into Creator Dashboard; you must fire funnel events in the game.

## 2026-10-15 Paxton: why a framework helps AI
- Own plug-and-play framework: Server / Shared / Client folders. ServerScriptService.Server (Data, Players); ReplicatedStorage.Shared (Network, Data, Configs folder, Modules folder); StarterPlayerScripts.Client (UI, Sounds, Particles, Modules folder).
- Core systems: data (save/load + server -> client replication, server authoritative), one networking module instead of remotes everywhere, sounds/particles tied to volume and mute settings, UI open/close/switch manager, configs + reusable modules.
- Give the AI access to the framework so it builds around it. "Don't overcomplicate it." He built whole games in 24 h with a framework before AI.

## 2026-10-15 Jay: thumbnail prompt tips (image only, not in paste); TikTok series link https://www.tiktok.com/t/ZTf1MpELJ/

## 2026-10-16 Paxton: play other games as a developer
- Ask WHY for everything (e.g. Pet Simulator 99: onboarding, zone structure, minigames, rewarding upgrades, always something new) and what problem each choice solves. Understand, don't copy blindly; think about what you'd change.

## 2026-10-19 Jay: how to get higher CTR
- Thumbnail = first impression; keep it simple (readable in about a second); it must match the game (e.g. "Steal an Egg" shows that fantasy at once); give a reason to click.
- The name matters as much; thumbnail + title work together; the concept must be easy to grasp.
- High CTR doesn't mean a good game; the game must deliver the advertised fantasy.

## 2026-10-21 Jay: how to increase New User First Session Retention
- Get players into the action at once: doing the core fantasy within 30 s, no 2-minute map walk.
- Teach ONE thing at a time; introduce mechanics when they become relevant.
- Reward early (first upgrade, pet, unlock).
- Always a clear next objective; never "okay... now what?"
- Test with someone who has NEVER played; watch without explaining; note confusion, hesitation, and where the fun stops. The retention curve says WHERE, watching says WHY.
