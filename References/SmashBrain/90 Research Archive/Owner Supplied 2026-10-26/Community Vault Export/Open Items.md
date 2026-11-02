> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Open Items

## Egg VS Egg (2026-10-06)
- [ ] Game icon + thumbnails, first publish (Private), device sweep (iphone_14 / iphone_16_pro_max / ipad / hd_1080).
- [ ] Live 2-player test: trading (request -> offer -> ready -> confirm), Quick Join, 2v2, invite reward.
- [ ] Look check in a real playtest (Studio captures don't draw 3D): flyer + crack at round end, webs/puddles/stink clouds/chick train, damage numbers.
- [x] Chicken Train number-without-model at round end (fixed 2026-10-09, check once in a playtest).
- [x] Selftest pop-ups on the tester's screen (fixed 2026-10-09).
- [ ] Optional: VFX Forge plugin (owner installs + accepts its agreement), then upgrade effects.
- [ ] Icon + thumbnails (BvB style, Blender hero egg), first publish when the owner says.

## Waiting on you
- **Catch a Crab reach (your choice, costs ad money):** the game is Ages 16+ until 250 highly engaged players. Most ad clickers can't play. Options: new ad campaign with the Engagement goal, or an age 16+ filter; or the refundable publishing fee (never the 50,000 R$ expedited review). See [[Analytics Log]] 2026-10-06.
- **Roll a Lumberjack:** Max Players = 6 done (v13). Owner importing lighting presets. Auto-place kept (owner: yes).
- **Catch a Crab v66 on a real phone:** open the Roblox menu (gifts on the edges? readable behind the menu?), close it (Here, have this! popup), claim. Scripts can't open the Roblox menu, so Studio only tested it with a test switch.
- **Catch a Crab analytics (~2026-10-08):** Progress funnel Seaweed conversion after v70 (was 39%), D1 after v66, first purchase (8 prompts, 0 buys so far).
- **Catch a Crab real-phone test** (owner said "in a little bit"): tutorial, menus, joystick room, trap, a real 6 R$ purchase .
- [x] ~~Catch a Crab questionnaire + genre~~ (done; the game is public). Reach is "Ages 16+ and trusted friends" until Roblox sees ~250 highly engaged players (Creator Hub > Audience reach). Never pay the 50,000 R$ expedited review.
- **Catch a Crab:** play v7 (grab crabs, open the Hut Shop + bucket). Make one real test purchase (cheapest: 2x Cash 6 R$) to see the thank-you card + boost live. Music: pick a track or keep it quiet? What did "claude rc" mean? 
- [x] ~~**Save (Ctrl+S) and republish** +1 Anime Awakening~~ (published v531, 2026-10-02 7:38 PM) (first-rebirth + Stage 6 + no early pop-ups fixes, 2026-10-02 late) and Build a Nest (scripts reinstalled after the crash).
- [x] ~~**Claude, next time Anime Awakening is open in Studio:** DataStore InternalServerError x120 on 2026-10-03 (4:29 AM, V531) kicked 1 player ("progress could not be loaded safely"). Check profile load retries (target 5 tries, growing wait) before the kick.~~ Fixed 2026-10-03 (7 tries ~40 s, no kick on temporary save errors).
- [ ] Test menu taps on a real phone (fix can't be fully tested in Studio).
- [ ] Optional: upload icons for Auto Rebirth and the 3 Power Boosts on the dashboard (they use Roblox's default image).

## Rules check (found 2026-10-02 - details in Policies, Safety and Age Ratings)
- [x] ~~**Paid random items (Roblox rule, required):** Robux eggs, Robux spin packs, and eggs bought with Wins (Wins can be bought with Robux) count as paid random items. Needed: check `PolicyService:GetPolicyInfoForPlayerAsync().ArePaidRandomItemsRestricted` and hide/disable them for restricted players (e.g. some countries); show every outcome's % before buying, next to the buy button (not only on the wheel); odds shown must include luck boosts (Luck potion, VIP, luck passes). Claude can build this - needs the owner's OK.~~ Done 2026-10-02 (PolicyService block, exact luck-aware odds, Odds buttons).
- [x] Anime names respelled (owner's choice: same pronunciation). Note: the looks are still the anime characters' looks, so some risk remains; move names (Kamehameha, Rasengan...) are unchanged.
- [x] ~~Questionnaire~~ submitted (seen 2026-10-03: rating Mild, Violence Repeated/Mild; Media Feed warning gone). Old note: **Owner (Claude was blocked from submitting it):** Creator Hub > Questionnaire > **Resume** (a draft is open; the old Minimal rating stays active until you submit). Honest answers:
  - Violence: Yes, Mild, Repeated (it's a punching game). This will probably change the label from Minimal to Mild.
  - Blood, Fear and Crude Humor: No.
  - Paid Random Items: **Yes**. The game uses PolicyService (Policy APIs).
  - Media sharing: No. Continuous Media Feed and Autoplay: **No**.
  - Everything else, from what Claude knows about the game: Gambling No, Strong Language No, Romance No, Alcohol No, Social Hangout No, Free-form User Creation No, Sensitive Issues No, Cross-Experience No, AI Interaction No, Paid Item Trading No.
- [x] Automatic data deletion set up 2026-10-02 (Creator Hub > Data Stores Manager > RTBF Deletion): Standard Key `AnimeAscension_Profiles_v1 / global / {UserId}` + Ordered Key templates for `AnimeAscension_Rank_Strength_v1`, `_Rebirths_v1`, `_Wins_v1`. Templates only run when Roblox sends a deletion request. Any NEW data store keyed by player needs a template too.
- [x] New products (VIP, spin packs) have managed pricing OFF. 2026-10-05: owner chose managed pricing for ALL items - VIP + Lucky Spin x1/x5/x15 turned on, now 70/70. Regional checkout prices can differ from the HUD price.

## Build a Nest (before publishing)
- [x] Passes (4), products (6) and the Welcome badge created 2026-10-02, ids in NestConfig. Managed pricing OFF on all.
- [x] Owner rock model added with variations (2026-10-02).
- [ ] **Owner: listen to the sounds Claude picked** (list in [[Asset IDs]] / NestConfig C.Sounds) and say which to swap.
- [ ] Note: the game owner owns every pass (Roblox rule), so in Studio you play with 8x luck + 2x cash + fast roll.
- [ ] Owner test of Update 1 (rolling, new look, loading screen) - tell Claude what to adjust.
- [ ] **Owner: try the new roll animation, podium/lever, offline popup and HUD (2026-10-03)** and republish. Not done from the reference: the X pattern on the podium corner cubes, the DRIVE button / boss timer (no matching feature yet).
- [ ] Check the loading-screen wallpaper tile (asset 91928640815502) shows once Roblox finishes checking the upload.
- [x] Full play-test 2026-10-02 night: everything works, selftest 26/26, owner save reset to a new player.
- [x] Polish from that play-test done in Update 1 (window sizes, header icons, build card).
- [x] ~~Max Players = 6~~ (set by Claude 2026-10-03).
- [x] ~~RTBF templates~~ (3 set up by Claude 2026-10-03).
- [x] ~~RTBF template for the gift store~~ (added 2026-10-03, 4 templates now).
- [ ] Import the Blender bird (`.tools/BuildANest/blender/NestBird.fbx`) via File > Import 3D.
- [ ] **Owner: try the two podiums (rings + birds) and the smaller plot (v53)** - are the bird prices / boosts right?
- [ ] Next limited pack before 2026-10-17 (edit `C.LimitedPack`).
- [ ] Maturity questionnaire (owner). Thumbnail (before/after nest). (Icon done 2026-10-03.)
- [ ] **Owner:** upload `Marketing/AnimeAwakening_Gameplay_RobloxPage.mp4` for +1 Anime Awakening (Configure > Places > Videos).

## Watching (daily analytics check)
- [ ] **Build a Nest after release:** set up the 7 funnel tabs on Analytics > Funnels (Onboarding, Roll, Shop, Starter, OfflineX3, Rebirth, Codes) and check the Economy page for Cash. Also check the onboarding funnel (Analytics > Funnels) - where do new players drop? Steps: Joined > Collected > Pulled Lever > Bought > Placed > 3 Rings > Rebirth.
- [ ] Does Stage 6 churn drop after the 20K change?
- [ ] Does rebirth 1 → 2 churn (was 55%) drop after the easier rebirths?
- [ ] First-rebirth rate after the Next Goal bar (was 33% of tutorial finishers).
- [ ] "PBR textures may not be visible" errors: grow or stay small?
- [ ] Highly engaged players toward 250 (unlocks all ages).

## Ideas ready to do (ask the owner)
- Upload the trailer as a game-page video directly (YouTube links were removed from game pages Sept 30 2026).
- Favorite prompt after a big moment (first rebirth) - we don't have one.
- Reward for inviting friends + custom invite text (we only have the invite button).
- Something new around 2-3 h of play (the "day-3 wall").
- A regular update schedule (every 2-4 weeks, Fri/Sat) with a new code each time.
- New game icon + 3-5 thumbnails with personalization on (recipe in Thumbnails and Icons). Watch the ad click rate before/after.
- Check Acquisition > Home Recommendations in the dashboard on the next analytics run.

## Later
- World 3 (only when you say so).

- One "Ledge rocks 1" (both lobbies) is fully buried inside a cliff, so it can't be seen. Left as is (harmless).

- Look at the new Snow Egg / Frost Egg in the World 2 lobby (Studio could not take a picture of them this session).

- Owner: check Audience reach > "Continuous Media Feed and Autoplay (Not Compliant)". The game has no media feed. View questionnaire / Restart and answer the media-feed question honestly (No), so the game can reach kids later.
- Watch after republish: first-rebirth %, Stage 6 churn, rebirth 1->2, ad plays (Ads Manager, 48 h delay).

- Notifications only send while at least one server is running; they get more reliable as player count grows.

## Build a Nest - revenue + retention plan (Claude's proposal 2026-10-03, waiting for the owner's pick)
From the vault (Getting Players 4b/4c, Tiny MTX Playbook, Cheap Hooks, Monetization Systems, Monetization Coach "gaps"):
Retention (week-1 players buy 6x more, 80%+ of revenue):
- [x] (v64) Daily login streak (7 days, show the Day 7 prize from day 1 - an exclusive bird).
- [x] (v64) Playtime gifts (5 / 10 / 20 / 30 min) - session length (hits are 19+ min).
- [ ] Free bird roll / gift every few hours + "ready" notification (opt-in) - 2-3 minute check-ins.
- [x] (v66) Next Goal bar ("Buy Robin: $1.2K / $3K") - players don't find what they can't see.
- [x] (v66) Invite friends (`PromptGameInvite`) + friend-joined bonus (6x invites); weekend events (Saturday peak).
Revenue (cheap first, then bigger):
- [x] (v64) Small cash bridge at the wall: when a ring/bird is just out of reach, one tap "Get the rest for ~9-19 R$" (Coach gap).
- [x] (v66) Auto Collect pass (~99-149): cash goes straight to you.
- [x] (v66) VIP pass (~249-299): +25% cash, gold name tag, daily VIP chest, VIP bird colour - no gate.
- [ ] Extra bird slot / "2 birds per stack" pass (~199) or bird luck pass.
- [x] (v66) Rewarded video ad: free 15 min 2x Cash for non-payers (AdService, policy-checked).
- [x] (v66) Charm prices: passes are 117 / 135 / 162 / 207 now; vault says 99 / 149 / 199 sell better. Owner decides.
- [x] (v64) Boost reminder in the last 90 s. Still open: bigger "Best value" tag on the middle cash pack.
Stats: the funnels are in (v59). After release: daily Creator Hub check (Analytics Guide) - onboarding funnel, D1/D7, payer %, prompt conversion; fix the biggest drop first, one change at a time.
- [ ] **Rewarded ads go live only after:** game public, 2,000+ monthly visitors, maturity questionnaire approved, creator ID verified + 2-step on (vault Monetization Systems). Until then the FREE 2x tile stays hidden live.
- [ ] Owner: test the INVITE button + friend-join cash with a real friend (Studio can't).

## Build a Nest - v71 follow-ups
- [ ] Owner: OK to upload the 3 thumbnails (all active for personalization) and the 19 s gameplay video to the game page? (`Marketing/BuildANest/`)
- [x] ~~RTBF for the leaderboard stores~~ - `BuildANest_LB_PerSec` already had one; Claude added `BuildANest_LB_Earned` (Ordered Key, 2026-10-03). 8 templates now.
- [ ] Owner device test round (phone, tablet, PC; VR is on but untested - turn off if not wanted). Console stays off until gamepad menu navigation exists.
- [ ] **Owner:** upload the gameplay video (Creator Hub > Build A Nest > Places > Videos > Upload Video, file `Marketing/BuildANest/BuildANest_Gameplay_RobloxPage.mp4`). 2 of 3 uploads left until Oct 31.
- [ ] After release: check which thumbnail wins (Places > Thumbnails, wait ~7 days before changing).
- [x] ~~Daily Deal dev product~~ - created by Claude 2026-10-03 (id 3716301383, 15 R$), live in v87.
- [ ] Owner: one real test purchase in a private server (Studio did not draw the purchase window on 2026-10-03).
- [ ] Owner: Discord access for Claude - create a Discord bot (Developer Portal), invite it with Manage Channels, put its token in a local file Claude can read (never in chat). Then Claude can make channels + post Admin Abuse Saturday announcements.
- [x] ~~Discord bot~~ - "Nest Bot" in Swoozy Games (2026-10-03). Next: owner OK on the Build a Nest channel plan.
- [ ] Owner: let players pick the "Event Ping" role (Discord Server Settings > Onboarding > Customization questions). Also give bentley_3 the Owners role; drag Nest Bot role above member/Mod if Claude should manage roles.
- [ ] Discord: post the real codes in #codes on release day. (Admin Abuse reminders: automatic since 2026-10-03.)
- [ ] After release: check real time-to-first-rebirth and session length in funnels; if players max out fast, make rebirth cost 10^n (C.RebirthCost).
- Weather (v123) numbers are a first guess: check after release how often players get mutations (custom event "Mutation"). Weather products are live (v132).
- Content plan for retention: Content Plan 2026-10-04 - owner to pick what to build first.
- Content plan next steps (v127 did 1 + 5): worlds, eggs, quests, events - Content Plan 2026-10-04.
- Check pacing after release with endless rebirths (cost x4 after the 3rd, tokens n per rebirth) - analytics "Upgrade" + "IndexMilestone" custom events.
- v134 suggestions (ranked) in [[Playtest Report 2026-10-04]]: post-rebirth-3 pacing (new tiers at rebirth 5/10/15), eggs, cheap first-buy offer, weather buy from the weather tile (done v152), notifications, split NestClient into modules.
- **Owner: close Obsidian once** - the new colours (graph + headings/folders) apply automatically when it closes (`.tools/obsidian_theme`), then reopen.
- Next for more players: [[Playtest Report 2026-10-04]] "Final stretch" list (go public/soft launch, thumbnails + video, notifications, codes/TikTok, eggs, weekend weather).
- Playtesters (owner, soon): watch for - rebirth pacing after 3, weather particle cost on old phones, gift flow between two real players (only code-tested), tap-any-ring building on touch.

## Build a Nest - ads (2026-10-04)
- Ads Manager campaign "Build A Nest [🐦]" (group Swoozy Games): goal Plays, audience New players, $5/day, Oct 4 10:30 AM - Oct 13 11:59 PM (LA time), card. Status Scheduled at 10:00. Check spend / CTR / plays / D1 retention after ~24-48 h (metrics lag up to 48 h).
- Audience Reach is "Ages 16+ and trusted friends" until 250 highly engaged players.
- Verified v151 (9:55 AM Oct 4) is the live version; Access still Public.

## Build a Nest v154 follow-ups (2026-10-04)
- Watch Creator Hub > Engagement > Notifications > Analytics (sends / clicks) after a few days; if sends are ~0, servers aren't up when reminders are due - then add an outside scheduler (Open Cloud API key + a small script).
- Watch the DailyDeal funnel: does the first-rebirth card raise first purchases?
- Admin Abuse "starts in 1 hour" notification: not built (needs a list of opted-in players + 1/day limit clashes with the daily reminder). Add if D7 is low.

## Build a Nest - rewarded video ad button not showing (2026-10-04)
- Code is fine: the "FREE 2x Cash - Watch" card only shows when Roblox says an ad is ready (AdService:GetAdAvailabilityNowAsync). Roblox says the game is **Ineligible** (Monetization > Ads > Eligibility). Done: ID verified 13+, 2-Step Verification, Public. Missing:
  - [ ] Owner says the questionnaire is done (10:35); the Ads Eligibility page still showed "Continue" - recheck later.
  - [ ] **2,000 monthly active users** - comes with players (ads campaign running).

## Discord - Anime Awakening (owner OK needed)
- [x] ~~aa-info / aa-updates / aa-codes + merge discussion~~ done 2026-10-04 (owner yes).
- [ ] Optional, owner: give the Nest Bot role "Pin Messages" (Server Settings > Roles) so Claude can pin posts.
- [ ] Post new AA codes in 🎟️┃aa-codes and patch notes in 📢┃aa-updates with every Anime Awakening update.
- [ ] Graphify: run --update for the 10:50-11:05 notes once the Catch a Crab chat isn't running its own update (they share graphify-out/).

## Build a Nest - after the analytics check (2026-10-04)
- [ ] Recheck in 2-3 days: first-rebirth % (was 17%), ad CTR (0.9%), plays/CPP, D1 of the ad cohort.
- [x] ~~Thumbnails~~ - owner uploaded "1 in 2 Common vs 1 in 999,999 Secret" (2026-10-04). Note: the game has no grey pigeon or red cardinal bird, and Secret birds are ~1 in 226 (the 1-in-1M one is the Galactic Galaxy Bird) - see chat.
- [x] ~~Game page Discord invite expiring~~ - replaced 2026-10-04 with a never-expiring bot invite to #rules: https://discord.gg/sqrGdq7cTc
- [ ] Watch Creator Hub custom events "ExploitBan" / "ExploitFlood" after a few days; if a ban looks wrong, unban in Creator Hub (Moderation > Bans) or with Players:UnbanAsync.
- **Catch a Crab bans:** auto-bans are 7 days; see who and why in Creator Hub > Moderation > Bans (and DataStore CatchACrab_Bans_v1). Unban there if one ever looks wrong.

## Benchmark screenshot 2026-10-04 evening (NOT Build a Nest - owner corrected; another game)
- Playtime 4.9 min, D1 0.92%, D7 0%, payer 0.43%, ARPPU 4.5, play-through 0%. Owner: "That isnt build a nest stats".

- **Roll a Lumberjack:** step 9 admin panel + audit fixes saved + publish sent (2026-10-05; confirm the version on Creator Hub once the browser is logged in again). Next: 9 admin panel + auto-ban audit (reviewer agent), 10 game icon (-> loading logo) + thumbnails. Real axe chop sound. A real test purchase (6 R$) to see the thank-you card live.

## Build A Nest - next analytics check (2026-10-05)
- [ ] Recheck the Onboarding funnel for v173 cohorts (published Oct 5, ~7:10 AM PT; data lags ~5 h): "Put the Bird on a Ring" should be ~100% of "Placed a Ring". Then first rebirth (0 of 14 new bird buyers) is the next wall.
- [ ] Recheck Onboarding for v174 cohorts (published Oct 5 5:19 PM PT): "Placed 3 Rings" should be ~90% of "Put the Bird on a Ring". Next walls: Bought a Bird (54%), First Rebirth.
