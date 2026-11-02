> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: COMPARER (R10)
updated: 2026-10-18
tags: [ufo-for-eggs, audit, tae-compare, full-game, front-page]
---
# TAE Compare R10 2026-10-18 (full game, UFO for Eggs vs Throw an Egg)

Read-only. No Studio, no code edits, no lock. Head at `a7d7637`. Scope: everything since R9 (`TAE Compare R9 2026-10-18.md`): animal sheets V40/V41, HUD and menu shots (V25-V39), Gameplay Review (sessions 1-14b), FIX_ROUND_2026-10-18 (incl. playtester R10/R10b/R10c and coder fixes), Code Review Full, Systems Review, Menu Review, Map Pass R6, Juice + Sound R1, Product IDs, Animal Animation 2026-10-18 (phases to V41), DECISIONS 10-18 block, OWNER_FEEDBACK_2026-10-18, plus the TAE baseline (TAE Copy Audit R5 Whole Game, Owner Images FB_52-60, TAEUI_*, OVH_*).

Tags: **VERIFIED** = read in a file, a commit, or a shot viewed today (named). **ASSUMED** = inferred from a commit message, a sim or a doc. **UNVERIFIED** = needs a Studio or phone look, or TAE has no evidence. Owner rulings win over TAE (DECISIONS 10-18 block).

## 0. Evidence used
- Shots viewed today: `Screenshots\V41\V41_anim_sheet.jpg` (quad ButtercupCalf, stomp GlacierMammoth, swim PearlNarwhal), `Screenshots\V40\V40_anim_sheet2.jpg` (quad FluffleLamb, stomp SpikySteggo, waddle Flamingle, hop BobberFrog, swim Krakenling, dino MeteorRex), `Owner Images\FB_56_TAE_ingame.png` (TAE stomp-scale animal, stud grid, bevelled bodies).
- Read in full: TAE Compare R9, FIX_ROUND_2026-10-18, Gameplay Review, Code Review Full, Systems Review, Menu Review, Map Pass R6, Juice Sound R1, Product IDs, TAE Copy Audit R5 Whole Game, OWNER_FEEDBACK_2026-10-18, STATUS tail, Animal Animation tail, Performance Review 2026-10-17 (summary), Security Review overhaul (summary), Onboarding Timing (head).
- Code grep (today): `UfoModelBuilder.luau` 23 (`BRICK = "AnimalStud"`), `UfoPlotServer.luau` 765-787 (Mystery eggs replicate shell attributes only), `UfoWorldBuilder.luau` 88-89 (`H.BAKE_ALL` gate on checker textures), git log (HEAD a7d7637, last commit = V41 polish).

## 1. What changed since R9 (closed / moved)
| R9 item | Now | Tag |
|---|---|---|
| R9-1 Cash tab empty | 4 packs live (Cash Pack / Bag / Crate / Vault, BEST VALUE on Vault), prompt opens and is cancelled, no purchase | VERIFIED (V35, V39_06, V39_08/09) |
| R9-5 X2 chip docked | "X2 CASH [15 MINUTES]" sits above the Eggs tile in the right column at 1600x900 | VERIFIED (V39_03/04); phone sizes UNVERIFIED |
| TB1 buy gain | Thrust 0 -> 14 at L1, -> 34 at L2 (5 s training at new level); toast "+14 Thrust" | VERIFIED (V39_03/04, V39_12). Floating "+N" pop: NOT seen, UNVERIFIED |
| HUD Lv N | "Thrust: 14 Lv 1", "Thrust: 34 Lv 2" on screen | VERIFIED (V39) |
| Sign off by one | Sign reads Level lv > lv+1, matches HUD | VERIFIED (Studio, coder R10c) |
| MN2 tutorial how-to | Steps 1, 2, 3 sub-lines seen on screen; step 4 big text only (by design); steps 6-9 in code, not walked | VERIFIED 1-3; UNVERIFIED 6-9 |
| MN2 Like/Group gate | Group ticked, Claim green, Like = reminder row | VERIFIED (V35_free_reward_gate) |
| MN1 menu studs | Settings readable (VERIFIED); Shop faint but visible; Index studs barely visible | VERIFIED (V39_05/10/11); owner judges |
| Wheel countdown | Spin button and Ruby tile count down 23:58:41 -> :38 | VERIFIED (V39_13-15) |
| Save-full warning | Lune save suite 31 PASS; no Studio verb | Lune VERIFIED; Studio UNVERIFIED |
| Escape + guardian | Server chase and harness escape:8 ran; outcome not seen | UNVERIFIED (Studio); earlier harness escape VERIFIED (V27) |
| Mystery egg leak (security #1) | Mystery eggs replicate only shell attributes (UfoPlotServer 770-774); client gets no species until hatch (787) | VERIFIED (code) |
| Code review High 1-2 (swept catch, instant universe ban) | Swept catch and 3-strike admin rule in HEAD (d460077) | VERIFIED (Lune secfix); Studio live UNVERIFIED |
| Animal size follows egg | `SCALE_MAX` 2.5 | VERIFIED (code); look UNVERIFIED |
| Animal leg rig | Motor6D rig replaced the heuristic groups (7cd9f2a); V41 shows legs still short at play distance | VERIFIED (sheet) |
| Default leaderboard | Money / Rebirths / Thrust live, PlayerList enabled | VERIFIED (probe) |
| Sound blocked ids | 0 game sounds blocked; 23 ids only in `ServerStorage.OwnerReference` (exclude at publish) | VERIFIED (Juice R1 grep) |
| Map budget | 14,094 parts, 94 over the 14,000 budget (Map Pass R6 round 2) | VERIFIED (builder output, R6); not re-counted |

## 2. Area scores (1-10 vs TAE, today)

| Area | Score | Why (VERIFIED unless marked) | Top remaining gap | Concrete fix |
|---|---|---|---|---|
| First 5 minutes | 6 | Launch on a real click, GOOD first timing, first run kept alive by the shield, Place / Hatch / Claim lines, buy gives visible Lv and Thrust, Cash tab works. Full tutorial walk to step 9 never done in Studio | Steps 6-9 (Hatch, Launch again, Upgrade, Train) not walked; no "you can lose this egg" warning on later runs | Reset a fresh profile, walk 6-9 with real clicks, shot each; add one line on the first WEAK/escape prompt: "Hold W or the egg is lost" |
| Core loop | 7 | Launch -> escape -> return -> place -> hatch -> claim -> Index -> wheel spin -> daily -> free gift -> rebirth -> event end all ran in Studio (Gameplay Review 9-14b) | Real W and E key paths never confirmed (MCP tool limit); landing beat has no frame | Film one real keyboard escape on a dev machine; log it as the escape proof |
| Animals (look) | 5 | 90 species, bevelled bodies, GOLD rare roll, weight and gender tags, size follows egg. Owner says shapes OK (OWNER_FEEDBACK 148). Dino and stomp still read stubby vs FB_56 | Smoother stud texture still not confirmed: `BRICK = "AnimalStud"` (UfoModelBuilder 23) is the v3 texture, DECISIONS 135 named `UfoBrick`. Owner approval of the swap: UNVERIFIED | Confirm the owner's v3 texture is the approved one, or swap to `UfoBrick` (DECISIONS 135); then one 6-hero lineup vs FB_56 |
| Animations | 4 | Hop, waddle, slither, fly, swim read as moving (V38/V40). Swim (PearlNarwhal) and waddle (Flamingle) read clearly in V41/V40 | Quad (ButtercupCalf) and stomp (GlacierMammoth) legs still hidden under the body at play distance in V41 frames. Dino (RumbleRex / MeteorRex) legs weak. Mammoth Nozzle cube and head nod were open at 13:55 | Leg length +40 % on quad and biped parts in UfoModelBuilder (not more multipliers, per R9 AN1); re-shoot V41 with FB_56 next to it; then the mammoth head pivot (Animal Animation V39 notes) |
| Map | 5 | Pen corner posts, flower bed and windmill gone from the hub (owner), grass matched to TAE green (FB_57-60), outside hills and strip decor in, lamps kept | Hub still full and flat (no open 4-stud spot in the walkway, Map Pass R6); part count 14,094 vs budget 14,000 (VERIFIED R6); navy pen sign not shot | Trim ~100 parts (back-row pines, one per hill), then a close-up pen shot; owner call on hub density (stall move) |
| HUD | 7 | Docked X2 chips, Lv N, wheel and daily countdowns, one event bar, default leaderboard, UPD icon with tip, bottom-left stats clean | Event tile and arch sign not re-shot since R5 (Gold Rush "Soon" label, tile id one event behind); phone 390x844 / 844x390 not shot | Shot the event state at 1600x900 and 390x844; assert tile.id == active.id in the selftest (R5 row 3) |
| Menus | 6 | Gifts, Settings, Shop Boosters and Cash, Index tabs, Fuse, Rebirth, Quests all GOOD or FIXED (V25c, V26, V35, V39) | Daily cards: scroll hint weak (V26); Pets and Growing Eggs headers plain, not re-shot after 217d6d1; Shop Bundles empty band under single card; wheel labels crowd the % rim | Shoot Pets, Growing Eggs, Daily, Bundles at 1600 and 390; fit or add scroll arrows; one label size per row |
| Monetization | 6 | 12 Robux products + 11 batch products + 4 Cash packs, all ids live (Product IDs), Managed Pricing on, Free Gift and Like/Group gate correct, Rebirth panel says it resets Money and Thrust (Code Review L19) | Offer order: first-session frame showed PRO PACK 5X R$90 (R5 row 6), not re-checked. No limited-time event egg tile (R5 row 7). Friend Boost missing (R5 row 8). Thrust steps flat per band: 18 R$ covers x133 cash spread (Systems Review FLAG) | Sequence offers: X2 Cash (R$9) -> Starter -> Pro only after first rebirth (R5 row 6); owner to set one product per Thrust level in Creator Hub |
| Retention | 5 | Daily 31 days, 1 free wheel spin per day with countdown (owner ruling), free gift timer, Index ~50 h, first rebirth 7.2 min, offline "Welcome back" | Event tokens have no purpose (R5 row 42); no friend or community goal (R5 rows 8, 28); Friend Boost not built | One event action: 10 tokens -> bonus egg (R5 row 42); Friend Boost row via SocialService invite (R5 row 8) |
| Events | 5 | Meteor, Ruby, Gold run, banner counts down, ends cleanly; Lighting moves off event values (VERIFIED session 14b). event:off banners = always-on shop boosts (VERIFIED code) | Event colour contrast not re-shot (R5 row 40, "too bright"); Meteor frame has no visible meteors (R5 row 41); event purpose missing | Tint event ground 55-65 %, keep sky a separate hue (R5 row 40); streak meteors every 4-8 s (R5 row 41) |
| Juice and sound | 4 | Juice R1 wires 114 sound keys (VERIFIED by grep); buy, launch, hatch, catch, claim, rebirth cues all wired. Cash/gift/daily/quest claims use own cues now | Hatch is "uneventful" (owner item 31, R5 row 38): no hatch beat, no landing beat (R5 row 35). Buy "+N" pop not seen (UNVERIFIED). Sound audibility never checked in Studio | Build the 1.5 s hatch beat (light column, pet scale-pop 0 -> 1.2 -> 1, rarity confetti; R5 Idea A); film a landing at 0 / 0.25 / 1.6 / 3.0 s |
| Performance | 4 | Network and server are fine (Performance Review, M6 push and L23 polls fixed in HEAD, Studio UNVERIFIED). Animation culling code present | Performance Review (ESTIMATE, not measured): low-end phones 25-35 FPS in hub. Checker = ~12.5K Textures; fix is `H.BAKE_ALL` (UfoWorldBuilder 89) which is not confirmed on. Animation cost NOT MEASURED (getconnections unavailable). 14,094 parts over budget | Measure FPS on a low-end preset in Studio (MicroProfiler, 14-animal pen); turn on `H.BAKE_ALL` if the checker cost shows; trim parts; cull walkers past 120 studs |
| Security | 7 | Unknown Act kinds dropped (no ban), admin ids server-only, two locks kept, swept catch fix, save size gate (60 % warn / 95 % refuse), schema gate, trade replay window, invite cap, mail prune, RichText escaped, Mystery egg leak closed (all VERIFIED in code or Lune) | Live admin check, live shutdown and Studio selftest for the new guards are UNVERIFIED. Speed tolerance (1.12) not tightened (owner skip). Admin reset still needs both locks (C.IsAdmin and the server list), by design | Run one Studio live-admin check and one BindToClose test before publish; keep SPEED_TOLERANCE until playtest rejection data exists |

Average of the 13 areas: 5.6 / 10 (no R9 score was set, so no movement is claimed). The biggest holds are animations and performance; the strongest areas are HUD and security.

## 3. Front-page readiness verdict (ranked blockers)
Verdict: **not ready to publish yet.** The loop works end to end in Studio and the economy is wired. What still blocks a front-page game, in order:

1. **Animation legs unreadable at play distance** (animals + animations, 4-5/10). V41 quad and stomp legs are hidden under the body; dino is weak. This is the first thing a TAE viewer compares. Fix: leg length in UfoModelBuilder, then V41 vs FB_56.
2. **Performance not measured on a low-end phone** (4/10). Estimate 25-35 FPS in the hub; 14,094 parts over budget; checker Textures not confirmed baked. Fix: Studio FPS measurement on a low preset, `H.BAKE_ALL`, trim ~100 parts.
3. **No hatch beat and no landing beat** (juice 4/10). The owner called hatch "uneventful" and the TAE landing is the biggest moment. Fix: R5 Idea A hatch beat, landing film and shockwave.
4. **Phone sizes never shot for the HUD, Shop, Daily or Welcome back** (HUD 7 and menus 6 are desktop-only). R5 row 16 showed a clipped Claim button on iPhone 14. Fix: roblox-ui-checker at 390x844, 844x390, iPad, 1080p.
5. **Menus still unshot or weak**: Pets and Growing Eggs headers, Daily scroll, Bundles empty band, Index stud contrast (owner judges). Fix: one capture pass, then fit or arrows.
6. **Offer order and first offer** (monetization 6/10). Pro Pack 5X on the first session frame, no limited event tile. Fix: order offers as in R5 row 6; limited event egg tile needs owner price.
7. **Events not re-shot**: colour too bright (owner item 56 "no area too bright"), arch sign and tile id, meteors invisible. Fix: tint, arch state from one event id.
8. **Live proof still missing**: real W and E keys (tool limit), save-full in Studio, guardian chase outcome, live admin check, buy "+N" pop. Fix: one dev-machine run with real input; add a save-size selftest.
9. **Animal texture not confirmed as the owner's** (`AnimalStud` vs `UfoBrick`). Fix: owner says yes/no in one line.
10. **Publish hygiene**: exclude `ServerStorage.OwnerReference` (23 blocked sound ids) and the UfoTest harness at publish (Code Review item 21 and pre-publish checks). Fix: a publish checklist step; the owner asked for the OwnerReference exclusion at publish.

## 4. Top 10 fixes (ranked; appended to FIX_ROUND_2026-10-18.md)
1. [H] Quad and stomp legs hidden at play distance (animations 4/10): +40 % leg length in UfoModelBuilder; V41 next to FB_56. VERIFIED (V41 sheet).
2. [H] Performance unmeasured on low-end phones (performance 4/10): Studio FPS on a low preset; `H.BAKE_ALL`; trim 94+ parts. ASSUMED (Performance Review estimate).
3. [H] No hatch beat and no landing beat (juice 4/10): R5 Idea A 1.5 s hatch; landing film at 0 / 0.25 / 1.6 / 3.0 s. VERIFIED (R5 row 35/38, owner item 31).
4. [H] Phone sizes never shot (HUD 7, menus 6): roblox-ui-checker at 390x844 and 844x390 for HUD, Shop, Daily, Welcome back. UNVERIFIED.
5. [M] Pets / Growing Eggs headers and Daily scroll (menus 6): shoot after 217d6d1; fit or arrows. VERIFIED (Menu Review 4).
6. [M] Offer order: X2 Cash first, Pro Pack after first rebirth (monetization 6): R5 row 6. UNVERIFIED on current build.
7. [M] Event tint and arch state (events 5): tint ground 55-65 %; one event id for arch and tile. VERIFIED (R5 rows 2, 3, 40).
8. [M] Animal texture: owner confirms `AnimalStud` vs `UfoBrick` (animals 5): DECISIONS 135. VERIFIED (code name).
9. [M] Events have no purpose (retention 5): 10 event tokens -> bonus egg. ASSUMED (R5 row 42).
10. [M] Publish hygiene (security): exclude `ServerStorage.OwnerReference` and UfoTest at publish; run one live-admin and BindToClose check. VERIFIED (Juice R1, Code Review 21).

Next five (not in the top 10): buy "+N" pop visual check (TB1); Thrust step price bands (Systems Review FLAG, owner product work); Golden weight 4.2 % vs Diamond 5 % (Systems Review FLAG, owner call); Speedrunner never reaches Forest in the pacing model (TODO(model)); mammoth Nozzle cube and head pivot (Animal Animation V39).

## 5. Still to check in Studio (UNVERIFIED list)
- Tutorial steps 6-9 (Hatch, Launch again, Upgrade your Thrust, Train).
- Floating buy "+N" pop over the Thrust sign.
- Real W escape and real E hatch (tool limit; harness proves the path only).
- Save-full warning and live admin reset.
- Phone 390x844 and 844x390 for HUD, offers, Shop, Daily, Welcome back.
- Event tint and arch at 1600x900; meteor visibility.
- Pets and Growing Eggs panels after 217d6d1.
- Animation: quad / stomp leg readability (V41 re-shoot next to FB_56).

## 6. Owner calls (only blockers)
1. Animal texture: keep `AnimalStud` (v3, code comment "owner-made") or swap to `UfoBrick` (DECISIONS 135). Default: keep the v3 texture until a lineup proves it short.
2. Hub density: move stalls to open the walkway (Map Pass R6), or keep the current layout. Default: keep, trim parts first.
3. Event offer price for a limited event egg tile (R5 row 7). Default: none until price is set.
