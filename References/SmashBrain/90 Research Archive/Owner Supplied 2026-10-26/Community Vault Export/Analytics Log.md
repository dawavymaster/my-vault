> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Analytics Log

Written by the daily check (see [[How Claude Works]]). Newest at the bottom.


## 2026-09-30 (baseline, checked manually)
- Visits 20, funnel users 8, engaged players 0/250 (reach Ages 16+).
- Onboarding: 8 -> tutorial done 7 -> first rebirth 3 (biggest drop, 57%).
- Stages: Stage 1-2 8/8, Stage 3 (first boss) only 3/8 (62.5% churn), then 1 reached Stage 10.
- Errors: WorldsClient:179 syntax error live in V485 (fixed in Studio, needs republish); Mood face animations (ignore); 1 old sound error (V434, gone).
- Fixes already made in Studio before this log: enemy HP x1.6 instead of x4, Stages 3/4/5 need 200/1K/5K power, Basic Egg 5 wins, damage numbers + knockback, boss escapes when arena empty, win pad area widened, WorldsClient fixed. Verified: Stage 3 boss at 200 power dies in 7 s.
- User must republish for these to go live.

## 2026-10-01 (manual check, user asked)
- Visits 105 (was 20), funnel users 63. Reach still 16+ (engaged 0/250 as of last check).
- Onboarding: 63 joined -> 48 finished tutorial (76%) -> 16 first rebirth (33% of finishers; biggest drop).
- Stages: S1 45 -> S2 84% -> S3 63% (37% churn, still biggest stage drop, was 62%) -> S10 16%.
- Rebirths: once players rebirth they continue (9/15 reach rebirth 10). Store: 9 opened, 2 clicked an item. Purchases: 24 prompted, 1 bought.
- Errors: WorldsClient error stayed at 2 (republish fixed it); avatar Mood animations 208 (ignore).
- Fix: new StarterPlayerScripts.NextGoalClient - "Next Goal" bar after tutorial (rebirth ready > buy next fighter > beat/train for next stage > World 2), tap opens menu. Tests 340/340 + 29/29, console clean. Needs republish.
- Later 10-01: user republished (V500+). Also shipped: Next Goal hides after rebirth 1, rebirth menu 1x->2x, win pad client check + lobby streaming, lag throttles, mobile tapConnect for menu buttons, SKIP/calendar overlap, button juice, count-up numbers.

## 2026-10-01 afternoon (data to 2 PM)
- Visits 256, funnel users 173. Revenue: 5 Robux (developer products), first sale.
- Stages (128 users): S1->S2 76%, S2->S3 74% (Stage 3 churn 26%, was 37% -> 62%), S3->S4 69%, S4->S5 78%, S5->S6 49% = biggest drop (51% churn), S6..S9 ~94% each, S10 75%.
- New error: "Failed to load object. PBR textures may not be visible" x12 (V500) - only PBR in place = Zoro Enma Katana SurfaceAppearance + MaterialService Studs/Inlet/Universal/Weld variants; likely load hiccups, watch it. 2 teleport HTTP failures (Roblox side).
- Fix: Stage 6 RecommendedPower 30K -> 20K (4x step from Stage 5 instead of 6x), sign updated. Needs republish. Tests could not run (Studio MCP capability error after restart).
- Next check: Stage 6 churn after republish; Onboarding first-rebirth %.

## 2026-10-01 evening (data to 4 PM)
- Stages 136 users, Stage 6 still biggest drop. Rebirths (31 users): rebirth 1->2 only 14/31 (55% quit), after rebirth 2 almost nobody quits (13 reach rebirth 10).
- Cause: rebirth 2 needed level 25 (8.5K power, 28x rebirth 1) and rebirth 3 level 40 (28x again), then only 2x per rebirth. Same wall as Stage 6.
- Fix: RebirthLevel 1/2/3 = 10/20/32 (was 10/25/40); 4+ unchanged. Steps now 9x / 15x / 12x / 2x. Checked curve still rises 1..200. Needs republish. Also pending from today: mobile TouchGui fix, NextGoal in stages, Stage 6 20K.
- Next check (old): does first-rebirth % rise above 33% and Stage 3 churn drop after the Next Goal bar goes live?

## 2026-10-02 (full dashboard check, data to Oct 1 7 PM)
- Funnel users 217 (was 173). Live: 3 players in 1 server at check time (joining works again after the error-279 scare).
- Onboarding: 217 joined -> 155 finished tutorial (71%) -> 37 first rebirth = only 24% of finishers. Biggest drop. Rebirth 1 needs only Level 10 (~300 power), so players just don't notice/understand it (avg session 3.2 min).
- Stages (159): S2 77%, S3 74%, S4 70%, S5 80%, S6 51% (49% churn, still the biggest stage drop), S7+ 85-95%.
- Rebirths: rebirth 1 -> 2 48.6% (51% quit), then fine.
- Purchases: 70 prompts -> 3 bought (4.3%), 8 Robux total. Store: 22 opened -> 3 clicked an item.
- Retention / engagement / acquisition pages only have data to Sep 30 (before ads) - nothing useful yet.
- Ads Manager: "+1 Anime Awakening the real one" campaign: 34.2K impressions, 1,029 clicks (3% CTR), 5.95 ad credit spent; plays not reported yet (48 h delay).
- Performance: 0 crashes, memory 0.68 GB, P10 frame rate 29. Errors: nothing new (Mood animations, PBR hiccups, old WorldsClient).
- Reach: Ages 16+, engaged players 0/250 (updated 9/30). NEW: "Continuous Media Feed and Autoplay (Not Compliant)" shown under Experience reach. Game has no media feed; questionnaire itself says Minimal, no descriptors, no non-compliant regions -> owner should check/re-answer the questionnaire (Roblox Kids & Select rule, Aug 25 2026).
- NOTE: today's data is from BEFORE the 8:16 PM republish (Stage 6 20K, rebirth levels 10/20/32), so those fixes can't be judged yet.
- Fix: first-rebirth nudge - the first time a player can rebirth, the Rebirth menu opens once (after Daily Rewards/Offline pop-ups close, never in a stage). Tests 340 + 54 + 29 pass, console clean. Needs republish.
- Next check: first-rebirth % (goal > 35%), Stage 6 churn and rebirth 1->2 with the new numbers, ad plays.

## 2026-10-02 evening (data to Oct 2 4 PM, V529 live)
- Funnel users 395 (was 217). Overview 7-day averages are stale (to Oct 1; D1 0%, 5 DAU, playtime ~0.7 min) - dashboard lag, not trusted. Retention/engagement pages still end Sep 30.
- Onboarding: 395 -> 278 finished tutorial (70%) -> 63 first rebirth = 22.7% of finishers (still the biggest drop; goal >35%). Nudge/NextGoal data not separable yet.
- Stages (283): S2 77%, S3 67%, S4 71%, S5 76%, S6 45% (55% churn, biggest stage drop; sample 80->36), S7+ 86-94%.
- Rebirths (63): 1->2 63.5% (was 48.6%, improved after levels 10/20/32), 2->3 72.5%, then ~90-100%.
- Purchases: 152 prompts -> 5 bought (3.3%). Store 27 opened -> 3 clicked. Robux 87 hourly total (76 passes, 11 products) in last 3 days; daily-spent 5.
- Acquisition: 163 new users from Sponsored Ads, 8 Friends, 11 Other. Plays-to-D7 not available yet.
- Errors (1 day, 176): MeshContentProvider could-not-fetch 94 (old, V467), SolidModelContentProvider could-not-fetch 42 (new V529), Failed to load sound: Timedout 39 (new V529), PBR 1. All look like Roblox asset-fetch hiccups on client, no script errors. Watch the sound timeout (only music 70838895186871 / SFX).
- Reach: still 16+, engaged 0/250, Continuous Media Feed and Autoplay (Not Compliant) still shown -> owner should re-answer questionnaire.
- Fix: none. Stage 6 already 20K; the post-republish sample is too small to judge. Stage 6 is a boss with 50 wins - consider more data before easing again.
- Next check: Stage 6 churn with only V529 cohorts, first-rebirth %, sound timeouts.

## 2026-10-02 late - fixes shipped in Studio (need republish)
- First rebirth leak: no pay prompts before Rebirth 1, keep-list on Rebirth menu, "!" on Rebirth button, one arrow to 2x Power (4 R$) after Rebirth 1.
- Stage 6 leak: boss "needs X Power / you have Y" line + red outline.
- Notification opt-in prompt moved to after Rebirth 1 (was after the first free spin, which brand-new players hit in minute 1-2).
- V529 look-only: errors are asset fetch / sound timeouts on the client, no script errors, crash rate 0. Not rewritten (owner). Memory 0.68 -> 1.42 GB still to watch.
- Next check: first-rebirth % and Stage 6 survival for cohorts after the republish.

## 2026-10-02 night check (Chrome, all menus; dashboard data last updated Oct 2 5 PM - before today's fixes went live)
- **Biggest leak = reach, not gameplay:** Audience Reach is "Ages 16+ and trusted friends". Reason on the Reach page: "Continuous Media Feed and Autoplay (Not Compliant)" (questionnaire never submitted), refundable publishing fee not paid, highly engaged players 0/250. Content rating Minimal.
- Acquisition (56 days): 182 new players with plays - Sponsored Ads 163, Other 11, Friends 8. **Home Recommendations 0, Search 0.** Impressions: 462 new users.
- Engagement (28 days): only 26.2% of new players still playing after 5 minutes. Avg session 0.4 min (daily average incl. empty days). DAU ~7.
- Retention: D1/D7/D30 0% (cohorts of 1 player/day, too small to read).
- Onboarding funnel (399): Trained on Bag 87% -> Finished Tutorial 279 (70%) -> First Rebirth 63 (15.8%). Unchanged since the last check.
- Stages funnel (284): churn Stage 2 23%, Stage 3 33%, Stage 4 29%, Stage 5 24%, **Stage 6 55%**, then 6-14%.
- Rebirth 1 needs only 298 Power, but 105 players cleared Stage 4 (1K Power) and only 63 rebirthed - at least ~40 could rebirth and didn't. The Next Goal bar already says "Rebirth now"; today's fixes (Rebirth "!", what-you-keep line, no early pay pop-ups) target this.
- Decision: no new gameplay changes until today's fixes are live and there is fresh data (don't stack blind changes). Owner action: submit the questionnaire (Claude is blocked from submitting).

## 2026-10-03 (daily check; funnels data to Oct 3 7 AM, V531 live)
- Visits 834 (was ~400 funnel users yesterday). Funnel users 611. DAU avg 14 (28 d), new users 14/day, returning 1. Avg session ~0.65 min (dashboard daily average, still low). Overview 7-day snapshot and Stages table: "Request failed" (Roblox dashboard trouble, retried 3x).
- Onboarding (611): Trained on Bag 88% (biggest early leak, 12%), Finished Tutorial 448 (73%), First Rebirth 107 = 23.9% of finishers (was 22.7%). New since last check: 169 finished -> 44 rebirthed = 26%. Small rise; goal still >35%.
- Stages (453): biggest drop still Cleared Stage 6 (table did not load). Total 5.74% reach Stage 15.
- Money: 89 Robux in 3 days (76 passes, 13 products) - +2 since yesterday.
- Acquisition (56 d): Sponsored Ads 355, Friends 17, Other 12, Search 1, Home Recommendations 0. 1,157 new users saw it.
- Reach: Ages 16+, engaged 0/250. Content rating now **Mild (Violence Repeated/Mild)** and the "Media Feed Not Compliant" line is GONE - questionnaire was answered. Publishing fee still "Not submitted".
- **New errors (V531, server):** DataStore InternalServerError on GetAsync x72 (from 4:29 AM) and UpdateAsync x48 (from 4:35 AM), plus 1 player kicked "Your progress could not be loaded safely". Roblox status page says Data Store operational -> a short Roblox-side hiccup; the kick is our safety rule working (no empty save). Other errors are old asset-fetch / sound-timeout noise; 2 harmless locale-file errors (th-th, id-id).
- Fix: none - Studio had only Build a Nest open. To do when Anime Awakening is open: check the load retry count/backoff before the kick (5 tries with growing wait is the target) so a 1-2 minute DataStore blip doesn't kick players.
- Next check: DataStore errors gone?, first-rebirth % for V531 cohorts, Stage 6 churn.

## 2026-10-04 ~10:50 PT - Build a Nest funnels
- All 11 funnels receive data. Onboarding: 12 users, 16.67% total conversion (2 reach First Rebirth); biggest drop = 10. First Rebirth. Too few players to act on yet; recheck after the ad campaign (v154 first-rebirth Daily Deal card and v155 Rainbow Sunday now live).

## 2026-10-04 check (data to Oct 4 7 AM, live v534)
- Onboarding: 951 players. Trained 840 (88%), Finished Tutorial 711 (74.8%), First Rebirth 168 (23.6% of finishers, was 22.6%). Each tutorial step keeps 95-99%; the drop is right after the tutorial ends.
- Stages (table failed to load, cohort chart): Stage 5 cleared ~26-31% per day; kept at Stage 6 = ~42% (Oct 2), ~44% (Oct 3), ~74% (Oct 4 partial) after the boss line/outline + STAGE6 code. 35 of 706 cleared Stage 15 (4.96%).
- Rebirths (170): R1->R2 39% churn, R2->R3 33%, R3->R4 22%, then under 10%.
- Purchases: prompt -> purchased 1.72%. Store: 18.97% click an item.
- Fix shipped in Studio (v535): tutorial steps 7-8 guide the first rebirth. Next check: First Rebirth % for v535 cohorts; then R1->R2 churn.

## 2026-10-04 ~1:45 PT - Build a Nest full check
- 33 visits total, 2 favourites. Overview 7-day averages still empty (too few players).
- Ads Manager campaign (Plays, new players, $5/day): Learning; 684 impressions, 6 clicks, **CTR 0.9%** (vault: 1-2% good, 3% great), $0.03 spent, plays not reported yet (48 h lag).
- **Game page has NO thumbnails or video** (games/v2 media = empty) - likely hurting CTR. Owner declined uploading for now.
- Onboarding funnel: biggest drop First Rebirth (2 of 5 who bought a bird). Action: first rebirth $150K (v160). Recheck first-rebirth % and the ad cohort D1 in 2-3 days.

## 2026-10-04 ~2:30 PT - Build a Nest: ad players arriving
- Live: 298 visits (was 33 at 1:45), 20 playing in 6 servers (4/4/3/3/2/1), 3 likes / 0 dislikes, 7 favourites.
- Funnels still show data to 9 AM (12 users) - Roblox funnels lag ~5 h, so the ad wave isn't in them yet.
- Error report (near real time): no script errors; only network ones (sound ConnectFail/Timedout, mesh fetch, animation load) + 1 DataStore queue warning. Nothing to fix.
- Discord: no player messages yet.

## 2026-10-04 ~4:45 PT - Build a Nest
- 355 visits, 9 favourites, 3 likes / 0 dislikes; 0 playing at 4:45 (the ad wave earlier peaked at 20 playing).
- Funnels still only to 11 AM (12 users). Error report: network/asset errors only.
- Pace bot: first rebirth 7.9 min with $150K.

## 2026-10-04 evening - Build a Nest ad results (owner screenshot)
- Ads Manager: **11,305 impressions, CTR 4.5%, 510 clicks** (first day). Great CTR (vault: 1-2% good, 3%+ great) - the 0.9% at 1:45 PM was the learning phase (684 impressions).
- 510 clicks vs 355 total visits: some clickers never pressed Play (or plays not counted yet) - the game PAGE is the leak to watch (Ads Manager "Plays" fills in within 48 h). Thumbnails would help that step, not the ad click.
![[Reference Images/BN ads 2026-10-04 CTR 4.5.png]]

## 2026-10-04 ~7:30 PT - Build a Nest onboarding funnel (data to 3 PM, 305 users)
Joined 305 / Collected 260 / Lever 240 / Bought ring 215 / Placed ring 121 (44% churn - biggest) / Bird on ring 110 / 3 rings 105 / Rolled bird 105 / Bought bird 49 (53% churn) / First rebirth 7. Total 2.3%. Fixes in v167. Recheck in 1-2 days: Placed ring should be ~90%+ of Bought ring; Bought bird should rise.

## 2026-10-04 ~8 PM PT - Build a Nest recurring funnels (data to 4 PM)
Roll: pulled 393 > bought 272 > placed 59. Bird: pulled 170 > bought 70 > perched 13. Shop: opened 25 > tapped buy 12. Starter: opened 24 > tapped 1. Boost: tapped 34. Rebirth: opened 51 > rebirthed 8. Gift: opened 3 > picked a pass 1. -> v168 auto-places every purchase. Recheck: placed/perched should be ~100% of bought; watch Shop/Starter "Bought".
Tip: funnel tabs open directly with ?tab=Shop (Roll, Bird, Rebirth, Chest, Shop, Boost, Codes, Starter, OfflineX3, Gift).

## 2026-10-04 ~10:30 PM PT - Build a Nest (data to 7 PM)
Onboarding 307 > 261 > 241 > 216 > placed 122 > 111 > 106 > 106 > bought bird 50 > rebirth 7. Chest 33 > 12 > 2. Codes 28 > 2. OfflineX3 12 > 1. Shop 25 > 12. Rebirth 51 > 8. Fixes v167/v168 (placement) + v171 (chest join prompt, code hint) not in this data yet - recheck tomorrow.

## 2026-10-05 morning - Build a Nest public stats
- 450 visits (355 last evening, so +95 overnight), 0 playing, 12 favourites (2.7% of visits), 3 likes / 0 dislikes. Last update 05:46 UTC.
- The built-in browser is signed out of Roblox, so the Creator Hub funnels were not read yet. Waiting for the owner to sign in.

## 2026-10-05 ~14:00 UTC - Catch a Crab (first real data, 28 days)
- 47 visits, 40% like ratio, avg playtime 3.7 min, D1 0%, revenue 0. Reach still Ages 16+.
- Onboarding (37 users): Joined 37 -> FirstGrab 35 -> FirstSale 33 -> FirstZone 27 -> Bucket 23 -> FirstSkill 22 -> TutorialDone 22 (59%). Tutorial is fine.
- Progress (28): Rock Pools 28 -> **Seaweed 11 (61% churn)** -> Shipwreck 5 (55%) -> King's Rock 3 -> Coral Reef 3. The wall was right after the tutorial ($150 -> $7.5K, ~6-7 min of waiting). Fixed in v70.
- Shop: opened 13, purchase prompt 8, bought 0. Daily Day 1 claimed 20.
- Next check (~Oct 8): Seaweed conversion after v70 (goal > 60%), D1 after the v66 return hooks, first purchase.

## 2026-10-05 check (data to Oct 5 morning; v536 live since Oct 4 12:39 PM)
- Onboarding: 1,311 players; Finished Tutorial 982 (74.9%); First Rebirth 240 (24.4% of finishers). New since Oct 4: +271 finishers, +72 first rebirths = ~26.6% (only part of the day had v536).
- Rebirths: 245 reached R1 (was 170). R1->R2 churn 43.7% (biggest drop now), R2->R3 34%, R3->R4 20%, then under 10%.
- Engagement (28d): DAU ~42, returning users ~1/day, 26% still playing after 5 min, avg session ~1 min. Retention: D1 1.14%, D7 0%.
- Acquisition (56d): 1,137 new players - Sponsored Ads 1,062; Friends conversion 29.7%; Search 1%; Home Recommendations 0.
- Monetization: ~154 Robux in the period; payer conversion 0.12%.
- Errors (1 day, 160): asset/sound fetch on clients (Roblox side); 8 teleport HTTP failures; 1 "Saving is temporarily unavailable" kick (lock-lost case, protects data); 1 MemoryStore SpinReminders error. No script errors.
- Fix (v537): Next Goal bar shown until Rebirth 4 (was until Rebirth 1). Next: check R1->R2 churn; then returning players (D1 ~1%).

## 2026-10-05 ~7 AM PT - Build a Nest funnels (data to Oct 5 5 AM) - before/after v167/v168/v171
- Onboarding 378: Collected 315 > Lever 292 > Bought ring 258 > Placed 164 > Bird on ring 136 > 3 rings 129 > Rolled bird 129 > Bought bird 64 > First rebirth 7 (1.85%).
- New since the last check (71 players): placed ring 42 of 42 bought (**100%, v168 works**); bird on ring 25 of 42 (**new biggest early drop**, fixed in v173); bought bird 14 of 23 rolled (61%, was 47% - Robin price + hint helped); first rebirth 0 of 14.
- Rebirth tab: opened 62 > rebirthed 8. Chest claimed 7.9% (was 6%). Codes 32 > 3 (9.4%, was 7%). Shop 29 > 14 tapped buy.
- Engagement: DAU 11, avg session numbers are diluted by empty days. Retention cohorts still N/A (too new).
- Next: check Bird-on-ring for v173 cohorts (should be ~100% of placed ring), then first rebirth (the next wall; pace bot says lower cost barely changes the time).

## 2026-10-05 5:30 PM PT - Build A Nest daily check (funnels data to Oct 5 3 PM, V173 live)
- Live: 683 visits (+233 since morning), 1 playing, 13 favourites, 3 likes / 1 dislike.
- Onboarding 645: Collected 541 > Lever 486 > Bought ring 435 > Placed 341 > Bird on ring 310 > 3 rings 233 > Rolled bird 232 > Bought bird 125 > First rebirth 10 (1.55%).
- New since 7 AM check (267 players): collected 85%, lever 86%, bought ring 91%, placed 177/177 (100%), **bird on ring 174/177 (98%, v173 works - was 60%)**, 3 rings 104/174 (60% = new biggest early drop), bought bird 61/103 (59%), first rebirth 3/61 (5%).
- Roll tab: pulled 771 > bought 540 > placed 327 (since Oct 4 4 PM: 268 bought, 268 placed = 100%). Rebirth tab 132 opened, 8.33% rebirthed. Shop 56 opened, 53.6% tapped buy. Bird tab total 25.4%.
- Engagement/retention/money pages lag 2 days (DAU 11, D1 N/A, Robux 0 shown).
- Errors (1 day, 23): asset/PBR/sound fetch only (new on V173: sound HTTP 429 x5, DnsResolve x4 - Roblox CDN). No script errors.
- Ads: "Build A Nest" Plays/New players, Active: $6.95 spent, 26,345 impressions, CTR 3.9%, 1,032 clicks, plays not reported yet.

## 2026-10-05 5:30 PM PT - +1 Anime Awakening daily check (data to Oct 5 3 PM, V537 live)
- Live: 1,966 visits, 1 playing, 15 favourites, 12 likes / 5 dislikes.
- Onboarding 1,598: Trained 1,415 > 10 Power 1,380 > Stage 1 1,337 > Defeated 1,321 > Win 1,258 > Fighter 1,231 > Egg 1,181 > Finished Tutorial 1,176 > First Rebirth 277 (23.6% of finishers).
- New since the morning check: +287 joined, +194 finished, +37 first rebirths = **19% (was 26.6%) - down**.
- Rebirths 283: R2 162 (57%), R3 104, R4 84, then 93-96%. New since morning: 38 R1 -> 24 R2 = 63% kept (churn 37%, was 43.7%; v537 helping, small sample).
- Stages + Purchases tables did not load.
- Money (28 d): 154 Robux (78 products, 76 passes); last 3 days 67 R$ all products.
- Errors (1 day, 148): asset/sound fetch noise; 1 "Saving temporarily unavailable" kick (V536), 1 WaitForChild infinite-yield warning (new V537), 1 tr-tr locale. No DataStore errors.
- Ads (all AA campaigns, 28 d): $8.74 + 29.02 ad credit, 154.2K impressions, 852 plays, 81.6 h playtime. "the real one" Active; per-row numbers did not show.

## 2026-10-05 5:30 PM PT - Catch A Crab daily check (data to Oct 5 3 PM)
- Live: 92 visits, 0 playing, 1 favourite, 3 likes / 5 dislikes (38%).
- Onboarding 85: Grab 81 > Stocked 76 > Sale 75 > FirstZone 57 (76%, biggest tutorial drop) > Crab 55 > Bucket 51 > Skill 48 > TutorialDone 48 > FirstRebirth 6.
- Progress 58: Rock Pools 58 > Seaweed 29 > Shipwreck 17 > Kings Rock 12 > Coral 9. **New since 14:00 UTC: 30 -> 18 Seaweed (60%, was 39%) - v70 works.**
- Shop: opened 24 > prompted 14 (no buy step data).
- Errors: mesh fetch x14, stepName x5 (fixed v74), PBR x5, DataStore queue warning x2.
- Ads: "Catch A Crab" Plays/New players, Learning: $3.76, 25,569 impressions, CTR 1.9%, **491 clicks but only ~45 new visits today** - clicks are not turning into plays.

## 2026-10-05 5:30 PM PT - Roll A Lumberjack daily check
- 0 visits - not launched yet.

## 2026-10-05 ~5 PM PT - Build a Nest funnels (data to Oct 5 3 PM)
- Onboarding 645: Collected 541 > Lever 486 > Bought ring 435 > Placed 341 > Bird on ring 310 > 3 rings 233 > Rolled bird 232 > Bought bird 125 > First rebirth 10 (1.55%).
- New since the 5 AM data: placed 177 > bird on ring 174 (98%, v173 works) > 3 rings 104 (60%, **biggest drop**) > bought bird 61 > rebirth 3.
- Ads: CTR 3.9%, 1,032 clicks; 683 visits.
- Fix v174 (guide to 3 rings, $500 start, no Robux offer before 3 rings). Next: 3 rings should be ~90% of bird-on-ring for v174 cohorts; then bought bird (54%) and first rebirth.

## 2026-10-06 ~00:00 UTC - Catch a Crab (data to Oct 5 3 PM, owner paste + Claude check)
- Onboarding 85 users. Progress after v70: Seaweed reached by 60% of new players (was 39%) - the price cut worked.
- Votes 3 up / 6 down (38%). Favorites 1, visits 97.
- Ads: 491 clicks, CTR 1.9%, only ~45 new visits that day.
- Why clicks don't become plays: the game page says "Ages 16+" (audience reach "Ages 16+ and trusted friends", 0/250 highly engaged players). Most ad clickers are younger and can't press Play. Owner options (owner's money/choice, not done): (1) a new campaign with the ENGAGEMENT goal (age-checked highly engaged players - the 250 that unlock all ages, Ads Manager) or an age filter 16+ on a Plays campaign; goal/audience can't be changed on a live campaign; (2) the refundable publishing fee on Audience reach (NOT the 50,000 R$ expedited review - owner rule: never).
- Low likes, likely reasons (all fixed now): the Seaweed wall (v70), "Have fun!" + confetti on every join (v75), only 1 thumbnail. Added a favorite prompt (v77). Recheck votes in a few days.

## 2026-10-05 evening - why first rebirth fell (data to Oct 5 3 PM)
- Owner numbers: 1,598 onboarding, 1,176 finished tutorial, 277 first rebirth. New today: 37 of 194 finishers rebirthed (19%, was 26.6%). R1->R2 kept 63% (was 56%) after v537.
- Split by platform (28 days):
  - Computer: 234 players, Finished Tutorial 161 (68.8%), First Rebirth 94 = **58.4%** of finishers. Stages: 89 cleared Stage 4.
  - Phone (59% of players): 942 players, Finished Tutorial 695 (73.8%), First Rebirth 114 = **16.4%**. Stages: **243 cleared Stage 4** (needs ~1K Power; Rebirth 1 needs 298) -> 129+ phone players had enough Power and never rebirthed. Phone cohort first-rebirth by day ~12-16%, dipped to 12.5% on Oct 5.
- So the drop is phone players (more of the ad traffic, and the phone rate dipped), not the v536/v537 changes. Performance is fine on phones (crash 0.41%, no out-of-memory exits, P10 FPS 43, memory 22%).
- Cause (best evidence, could not emulate a phone in Studio from code): the only way to rebirth was a small button in a window scaled to ~38% on phones (~37 px button).
- Fix v538: one-tap rebirth from the tutorial box (step 8) and the Next Goal "Rebirth now" bar; Rebirth window not shrunk on short screens.
- Check next: phone First Rebirth % (was 16.4%) and phone "Cleared Stage 4 vs First Rebirth" gap on v538 cohorts.

## 2026-10-06 3:25 PM PT - Build A Nest daily check (funnels to Oct 6 1 PM, V174 live)
- Live: 1,075 visits (+392 since Oct 5 5:30 PM), 2 playing, 15 favourites (+2), 3 likes / 1 dislike.
- Onboarding 1,016: Collected 861 > Lever 781 > Bought ring 697 > Placed 602 > Bird on ring 571 > 3 rings 404 > Rolled bird 384 > Bought bird 229 > First rebirth 14 (1.38%).
- New since the Oct 5 3 PM data (371 players, mostly v174): collected 86%, lever 92%, bought ring 89%, placed 261/262, bird on ring 261/261 (100%), **3 rings 171/261 = 65.5% (was 60%; v174 goal ~90% not reached - still the biggest early drop)**, rolled bird 89%, bought bird 104/152 = 68% (was 59%), first rebirth 4/104 (4%).
- Engagement (28d avg, diluted): DAU 22, new 22/day, returning ~0, avg session 0.14 min, 7.6% still playing after 5 min.
- Money: 0 Robux (28 d).
- Errors (1 day, 49): **NEW on V174: "AnimationTrack limit of 64 tracks exceeded" x23 (client warning, first 11:21 AM Oct 6)** - an animation leak (tracks loaded but never destroyed). Rest = PBR/sound/DNS fetch + locale noise.
- Ads: Ads Manager page did not load for Build A Nest (blank after 3 tries).

## 2026-10-06 3:25 PM PT - +1 Anime Awakening daily check (funnels to Oct 6 1 PM, V538 live)
- Live: 2,082 visits (+116), 0 playing, 15 favourites, 12 likes / 5 dislikes.
- Onboarding 1,695: Trained 1,504 > 10 Power 1,469 > Stage 1 1,425 > Defeated 1,409 > Win 1,345 > Fighter 1,317 > Egg 1,256 > Finished Tutorial 1,250 > First Rebirth 304.
- New since Oct 5 3 PM (97 joined, mostly v538): 74 finished tutorial, **27 first rebirths = 36.5% of finishers (was 19%) - v538 one-tap rebirth worked** (no phone split read this time).
- Rebirths 308: R2 173 (56%). New: 25 R1 -> 11 R2 = 44% kept (was 63%, tiny sample).
- Money: 154 R$ (28 d); last 3 days 65 R$ (all developer products).
- Errors (1 day, 4): mesh fetch x2, "Character cannot be changed as Player is being removed" x2 (new V538, harmless leave race). Nothing to fix.
- Ads: Ads Manager did not load for this game.

## 2026-10-06 3:25 PM PT - Catch A Crab daily check (funnels to Oct 6 1 PM)
- Live: 168 visits (+76), 2 playing, 2 favourites (+1), 5 likes / 6 dislikes (45%, was 33%).
- Onboarding 151: Grab 140 > Stocked 131 > Sale 130 > FirstZone 105 > Crab 97 > Bucket 88 > Skill 84 > TutorialDone 84 > FirstRebirth 10.
- New since Oct 5 3 PM (66): grab 59, sale 55, FirstZone 48 (87%, was 76%), TutorialDone 36 (55%), first rebirth 4.
- Progress 110: Seaweed 54 > Shipwreck 34 > Kings Rock 19 > Coral 18. New: 52 Rock Pools -> 25 Seaweed = 48% (was 60%).
- **Errors (1 day, 306): NEW on V77 "AnalyticsService: You have sent too many events" x291 (server, since Oct 5 8:29 PM)** - funnel events are being dropped, so the new-player numbers above are probably undercounted. Rest = sound/PBR/mesh fetch + 1 DataStore queue warning.
- Money: **first sale - 12 R$ (developer product, last 3 days).**
- Ads: "Catch A Crab" Plays/New players, Active: $8.36 spent, 51,994 impressions, CTR 1.9%, 992 clicks, plays not reported, CPP n/a. 992 clicks vs 168 visits total.

## 2026-10-06 3:25 PM PT - Roll A Lumberjack daily check
- 0 visits - not launched yet.
