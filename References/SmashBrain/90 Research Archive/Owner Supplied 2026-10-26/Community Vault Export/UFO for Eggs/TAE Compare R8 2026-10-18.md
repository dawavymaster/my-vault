> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: COMPARER (R8)
updated: 2026-10-18
tags: [ufo-for-eggs, audit, tae-compare, animals, weight, gender, map, menus, player-list, wheel, juice]
---
# TAE Compare R8 2026-10-18 (UFO for Eggs vs Throw an Egg)

Read-only. No Studio, no code edits, no lock. Scope: whole game as it is now, focused on what changed since R7: the 90 animals restyled, weight and gender tags, map cleanup, menus with studs, player list, daily wheel and juice.

Tags: **VERIFIED** = read in a file, a commit, or a shot viewed today (named). **ASSUMED** = inferred from code or notes. **UNVERIFIED** = needs a Studio or phone look, or TAE has no evidence. Severity: H = a first-session player or the owner feels it, or an owner ruling is not met; M = a kid notices; L = polish.

Owner rulings win over TAE (DECISIONS.md 2026-10-18 block).

## 0. Evidence used
- Shots viewed: `Screenshots\V22_side_by_side_6heroes_TAE_r16.jpg` (left FB_52 lineup, middle FB_54 tags, right our heroes), `Screenshots\V23_batch4_s1.jpg` (our batch 4 species, Studio Edit, 3/4 view), `Owner Images\FB_56_TAE_ingame.png` (TAE "71.1 t" tag on a bevelled purple animal).
- Animal docs: `Animal Restyle 2026-10-18.md` (batches 1-4, heroes v1-v5), `DECISIONS.md` (2026-10-18 block), `OWNER_FEEDBACK_2026-10-18.md` (items 53-57).
- TAE weight research: `research\TAE Weight Size Gender 2026-10-18.md`.
- Map: `Map Pass R6 2026-10-18.md`. UI: `UI Polish R1 2026-10-18.md`. Juice: `Juice Sound R1 2026-10-18.md`. Prior: `TAE Compare R7 2026-10-18.md`.
- Code (git log in `.tools\UFOForEggs`, grep today): UfoModelBuilder.luau 23, 3429-3453; UfoPlot.luau 23, 523-610; UfoMath.luau 348-383; UfoHud.luau 350-394; UfoConfig.luau 1079-1118; UfoWorldBuilder.luau 1340-1350.
- Commits read: 74a9fe0 (map r4), 1e3853c and 768c232 (weight text), d8f7941 and d4de60f (weight and gender), b1e0aef (gold reverted), d8f48e6 (bevel flag, default OFF), 51d0a15 (player list, staggered reveal), df6e07b (daily wheel).

## 1. Corrections to earlier audits
1. **R6 M2 / R7 O1-type "map decor" is partly superseded.** Map r4 (74a9fe0) removed the hub lamp posts and reverted the round hills. The R6 "kept 4 hub lamps" line is therefore stale. VERIFIED (commit message + grep: no `LAMP_AT` / `H.lamp` left in UfoWorldBuilder.luau).
2. **Weight text selftest FAIL (R6 and UI R1 notes) is fixed.** `UfoMath.weightText` rounds first, so 999.6 gives "1.0 t" and 51 gives "51 kg" (1e3853c, 768c232). VERIFIED in code. The selftest pass in Studio is UNVERIFIED since then.
3. **Animal "restyle done" status is overstated in the Animal Restyle doc.** Only the 6 heroes are bevelled meshes (v5, uploaded). The other 84 species are still Luau part models with brows, claw wedges and muted colours. See A1.

## 2. What we now do better than TAE (VERIFIED unless marked)
- Weight, gender and income are split: weight and gender are rolled once on the server at hatch and saved with the animal (d8f7941, UfoPlotServer 1091, 1995 migration), income unchanged. TAE's rule is UNKNOWN, so this is a clean, testable choice.
- Paid random blocked for restricted players, with odds shown (UfoServer F.packReward, R7 MO1; DECISIONS 2026-10-16).
- No claim popups, no podium, no auto-open of the Daily window on join (owner items 6, 24; UfoConfig 1079 wheel is not a popup). TAE has the Daily countdown on the icon, we match that now.
- Staggered reveal after the tutorial (51d0a15: grid, then wheel +0.15 s, then Money Boost +0.3 s). TAE shows buttons one at a time. Parity-plus.
- Sound pool with voice caps, priorities and ducking (UfoUISound.luau, Juice R1 section 2). TAE's sound is UNKNOWN in our research, so this is a judgement, not a copy.
- Wheel paid spins at R$19 / R$89 match the TAE price points (C.Products Spins3/Spins9, UfoConfig 1103-1104).

## 3. Gap tables

Columns: # | Area | TAE does | We do | Fix (file / module) | Sev | Tag

### 3a. Animals (the 90 species, FB_52 / FB_54 / FB_56 / FB_58 as the bar)
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| A1 | Bevelled block look on all species | Every block is bevelled, chunky, with a soft top edge (FB_56 purple animal, FB_52 lineup) | Only the 6 heroes are bevelled meshes (v5, ids in `assets/animals/ids.json`, wired by 1580421). The other 84 species are Luau part blocks. The per-block bevel pass exists (UfoModelBuilder 3443-3453, bevel cube assets s/m/l) but **`BEVEL_ON = false`** (3451), so nothing is bevelled in the live game. Commit d8f48e6 says "default OFF until VERIFIED in Studio" | Studio Edit: set BEVEL_ON true in UfoModelBuilder.luau, rebuild in Edit, lineup shot (`local/lineup.luau`), compare to FB_56. If it passes, keep on. If not, bevel the 6 heroes and the next 10 species only | H | VERIFIED (code, flag); look UNVERIFIED |
| A2 | Stud texture | Clean square studs on a bevelled face, even grid (FB_56, FB_52) | `BRICK = "AnimalStud"` MaterialVariant on animal bodies (UfoModelBuilder 23, 3429-3437). In V23_batch4_s1.jpg the studs read as small dashes at lineup distance, uneven on tall parts. Owner asked for a smoother stud texture (OWNER_FEEDBACK 10-18 last line) | Replace the AnimalStud texture with the owner-approved clean texture (the panel stud from `img/animalstud/make_panel_stud.py` is the same family). Check on V23_batch4 framing. Owner judges | M | VERIFIED (shot read); fix UNVERIFIED |
| A3 | Gold + sparkles for rarity | Gold look and sparkles on top rarity (owner FB, OVH/FB frames) | Owner ruling 2026-10-18: "Rarity look: GOLD + sparkles." Build (4590647, tier-based gold) was reverted in b1e0aef. Now gold is ONLY the Golden mutation (UfoPlot 434-521, PET_LOOK.GOLD + sparkles on any species). Legendary and above get no gold | Owner ruling is not met. Either (a) owner accepts "mutation = gold" in writing, or (b) re-add a tier gold for rank 5+ in UfoModelBuilder (`goldBody` was the r15 code, commit 4590647) and keep the mutation too. Ask the owner first | H | VERIFIED (code + DECISIONS); owner answer needed |
| A4 | Animal size from the egg | Owner says size follows the egg "as in TAE". TAE rule NOT found (research: UNKNOWN). TAE evidence: 51 kg at 39x and 209 t at 18x, so weight is not a clean function of egg size | Model scale = clamp(cbrt(kg / species base), 0.8, 2.0) (UfoMath 370-375, UfoPlotServer 163-172). kg = base x SizeX x U(0.88, 1.12) (UfoMath 354-363). So size follows the egg only through the 0.8-2.0 clamp; a 58x Colossal caps at 2.0 | Owner call: keep cbrt with the clamp, or make the model scale follow SizeX directly with a higher clamp (C.PET_WEIGHT.SCALE_MAX). Re-run pacing_sim / economy_sim if kg changes income (it should not) | M | ASSUMED (formula); TAE rule UNKNOWN |
| A5 | Species look vs TAE species | TAE animals: chunky, wedge silhouettes, big square eyes, bold colours | Our heroes match the eyes, bricks and bevel on the mesh path (Animal Restyle, v5 self-critique). GlacierMammoth stays slate blue (owner choice, DECISIONS 10-18); mammoth tusks read short and tucked at lineup distance (Animal Restyle r14c). Rex still reads as upright blocks at r16 | Mammoth and Rex close-up pass in Studio, once A1 is settled. Owner keeps blue | M | VERIFIED (self-critique); look UNVERIFIED |
| A6 | Batches 1-4 review | n/a | Each batch got lineup shots (V23_batch1..4), 3 species per shot. Their own notes say PricklyGecko, PearlNarwhal, SnorkelOtter, MittensWalrus, PebblePenguin read as blobs or are hard to read. Teeth and brows are small | Close-up review of those five with 1-2 species per frame, then fix or accept. No new silhouettes needed | M | VERIFIED (own notes) |
| A7 | Gold sparkle emitter | TAE sparkle / glow on top animals (frames) | GoldSparkle emitter built (r15) but reverted with the tier gold (b1e0aef). Golden mutation sparkle is live (UfoPlot 514-518) | Part of A3 | - | VERIFIED (code) |

### 3b. Weight and gender tags
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| W1 | Weight text format | Integer kg below 1 t, one decimal in t under 100 t, integer above (FB_54 "151 kg", FB_56 "71.1 t", RTP_0459 "209 t") | `UfoMath.weightText`: whole kg below 1000 (51 kg), t with one decimal (1.1 t, 71.1 t, 209.0 t). Note: TAE shows "209 t", ours "209.0 t". Owner ruled on whole kg and one decimal (OWNER_FEEDBACK 10-18) | Owner ruling wins. Keep "209.0 t". Mention only | L | VERIFIED (code + owner ruling) |
| W2 | Gender symbol | Pink ♀ beside the weight (FB_54, RTP_0459). Male ♂ NOT seen in TAE (research UNKNOWN) | Pink ♀ FF5FA8 and blue ♂ 3FA9F5 as their own label beside the kg text, dark outline (UfoPlot 607-610, d4de60f). Owner ruling: males blue, females pink | None. Owner ruling. Check the same row height in a Play shot (UNVERIFIED) | - | VERIFIED (code); look UNVERIFIED |
| W3 | Tag layout | Line 1 = weight + ♀; line 2 = name; line 3 = green $/s (FB_54, FB_58) | Line 1 = weight + gender; then [mutation]; then NAME; then green $/s (UfoPlot 585-590) | None. Parity | - | VERIFIED (code) |
| W4 | Stale comment | n/a | UfoPlot.luau 23 still says "no gender data" in the tag header comment (old) | Edit the comment only (L) | L | VERIFIED (grep) |
| W5 | Weight formula | Unknown (research: not tied to species alone or to egg size) | kg = species base (rarity x zone) x SizeX x U(0.88, 1.12), rolled once (UfoMath 348-363). Income is NOT weight-based (kept) | None for now. A4 covers scale | - | ASSUMED (formula); income choice VERIFIED |

### 3c. Map cleanup (owner: decor off the plots and hub; decor outside the map edges)
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| M1 | Hub decor | Clean hub, stalls, few props (OVH_23, 1to1 frames) | Fountain, garden, crates, windmill removed (9dc1863). Lamp posts removed (74a9fe0). Hub is now stalls, pens, trainers, signs | None. Parity | - | VERIFIED (commit messages) |
| M2 | Lighthouse neon "lamp" | Not in TAE frames | UfoWorldBuilder 1340-1350: red and white lighthouse on the left wall top with a neon lamp (Lamp part). Owner rule "remove all light poles / lamp posts" (DECISIONS 10-18). It is a lighthouse, not a pole, so this is a grey area | Owner call. If he means all lamps: remove the Lamp part in the lighthouse (UfoWorldBuilder 1350) and keep the tower | L | VERIFIED (code); owner intent UNVERIFIED |
| M3 | Outside hills | Owner 10-18 line 1: "rolling hills plus trees (simple, like TAE)". Owner 10-18 line 2: "remove the round hill mounds with trees on top outside the wall". Both are in DECISIONS | Current = pre-round-2 backdrop pines, no hills (74a9fe0). That follows line 2, not line 1. So the owner's "rolling hills" request is not met | Owner decides. If hills wanted: low, flat, no tree on top, under 40 parts total, check the 14,000 budget (13,852 now, 148 headroom) | M | VERIFIED (commits); ruling conflict |
| M4 | Part budget | n/a | 13,852 parts (74a9fe0), under 14,000 | Keep headroom for A1 (bevel adds parts only on animals, not the map) | - | VERIFIED |
| M5 | Grass colour | Green from TAE frames (FB_57-60, median about AAE927) | Set to AAE927 with a two-tone partner (9dc1863). Brightness cap C.BRIGHT SURFACE_MAX_V 0.88 lowers it slightly | Owner decision on exempting grass from the cap (Map R6 open item) | L | VERIFIED (code); pixel match UNVERIFIED |

### 3d. Menus with studs (owner: polish menus and top bars with the clean stud texture, follow TAE)
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| U1 | Panel stud texture on menu bodies | Clear stud grid on the bodies and studded title bars (OVH_02, 1to1 frames) | Panel stud `U.PANEL_STUD` at body transparency 0.82 (UI Polish R1 cont.2, de9cf60). Described as "very faint" and "subtle" in the seat's own shots | Raise the body stud contrast or drop transparency to about 0.7 in UfoUI.luau (U.studs). Check in Settings, Shop and Index at 1600 wide | M | VERIFIED (commit + seat shots); TAE match UNVERIFIED |
| U2 | Title bars | Studded title bars, bold (OVH_02) | U.studBar uses the owner stud image (UI_TITLE StudT 0.4 / Light 0.14 / Dark 0.22, C.BRIGHT). Seat said "faint" in 10-18 round 1 | Same fix as U1 for the title-bar alpha, in UfoUI.luau | M | VERIFIED (config); look UNVERIFIED |
| U3 | Top bar chips | TAE top bar: icon chips with labels (OVH_01) | Only placement changed (UI R1 section 7 item 3). Chip styling not reviewed | Review the chip styling against OVH_01 in UfoHud.luau | L | VERIFIED (seat note) |
| U4 | Narrow phone layout | Clean on phone (1to1) | Icon row moved to top-right below 700 px (de9cf60). Phone 390x844 and 844x390 NOT shot (Studio window minimum 656 px) | Phone check when a device or emulator is free | M | UNVERIFIED |

### 3e. Player list (owner: "live player list like TAE wherever it looks good")
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| PL1 | Top-right list content | People / Money / Rebirths / Power list (OVH_11, OVH_12) | PLAYERS panel, top 5 + me, Money and Rebirths (UfoHud 350-394, 51d0a15). No Power column. Hidden in the tutorial and outside the Lobby | Add Power (or cut the word) only if the owner wants it. Owner call | M | VERIFIED (code) |
| PL2 | Overlap with the world sign | n/a | UI R1 cont.2: the PLAYERS list sits under the icon row and the world arch sign still overlaps behind it (seat note, world seat) | Move the list down or the sign up, UfoHud 357-374 | M | VERIFIED (seat note); fix UNVERIFIED |
| PL3 | Phone/tablet check | Fits | 1080p and phone check PENDING (51d0a15 note) | Studio shot at 390x844 | M | UNVERIFIED |

### 3f. Daily wheel (owner 10-18: 1 free spin per DAY like TAE, countdown on the HUD icon)
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| WH1 | Cadence | 1 free spin per day, 23 h 30 m countdown on the icon (OVH_01, TAEUI_12) | 1 free spin per 86,400 s, banked up to 5, live countdown on the wheel icon (df6e07b, UfoConfig 1079-1083). Parity | None | - | VERIFIED (config) |
| WH2 | Countdown visible | Countdown always shown | Countdown shown when no spins are banked (verify queue). The R7 seat asked for a Play check | Studio look: no spins, countdown text on the icon | M | VERIFIED (code); look UNVERIFIED |
| WH3 | Paid spins | TAE R$19 +3, R$89 +9 (research) | Spins3 19, Spins9 89 (UfoConfig 1103-1104). Blocked for restricted players | None | - | VERIFIED |
| WH4 | Bank size | UNKNOWN in TAE | MAX_BANK 5 (ours) | None; not a TAE gap | - | ASSUMED |

### 3g. Juice and sound
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| J1 | Sound overlap | UNKNOWN in TAE | Pool, 2 voices per key, 10 one-shots, priority and ducking in UfoUISound.luau (Juice R1 section 2). Owner FB 32 asked for no overlaps | None in code. Listen test in Studio | M | VERIFIED (code); audible UNVERIFIED |
| J2 | Lunge flash rate | Photosensitivity-safe | R7 J4 said 3.5 Hz; Juice R1 and the coder note say capped at 2 Hz (UfoEscape 515-516) | Re-check the line in Studio or by grep before closing | L | ASSUMED (coder note) |
| J3 | Pops and count-ups | TAE has number pops and count-ups on claim and buy (frames) | U.pop / U.numPop / claimFx added but not seen in a shot (verify queue) | Shot after a claim and a buy | M | UNVERIFIED |
| J4 | Hub music | Music plays in TAE hub | C.Music = HubMusic id, group Music at 1.0 (fb39777). Playback not heard | Studio playtest, listen once | M | UNVERIFIED |

## 4. Top 10 fixes (ranked; appended to FIX_ROUND_2026-10-17.md)
1. **[H] Bevel is OFF for all 84 non-hero species** (A1). `BEVEL_ON = false` in UfoModelBuilder.luau 3451. Studio Edit rebuild with the flag on, lineup shot vs FB_56, keep or revert. VERIFIED code.
2. **[H] Owner ruling "Rarity look: GOLD + sparkles" is not met** (A3). Gold is mutation-only since b1e0aef. Owner to confirm (a) or (b); then UfoModelBuilder `goldBody` if (b).
3. **[H] Owner call needed on the outside hills** (M3). Owner asked for "rolling hills plus trees" and also "remove the round hill mounds"; current build has no hills. Ask once, then act.
4. **[M] Stud texture on animal bodies and menus is too faint** (A2, U1, U2). AnimalStud (UfoModelBuilder 23) and the panel stud alpha (UfoUI.luau U.studs / U.studBar). Raise contrast, look at V23_batch4_s1 and Settings at 1600 wide.
5. **[M] Animal size vs egg** (A4). Clamp 0.8-2.0 caps the Colossal egg at 2.0x; confirm owner intent. UfoMath 370-375 and C.PET_WEIGHT.SCALE_MAX.
6. **[M] Close-up review of five weak species** (A6): PricklyGecko, PearlNarwhal, PebblePenguin, SnorkelOtter, MittensWalrus. Framing 1-2 per shot, then fix or accept.
7. **[M] Player list: Power column and overlap with the world sign** (PL1, PL2). UfoHud 350-394; owner call on Power.
8. **[M] Menu bodies and title bars look flat against TAE** (U1, U2). Raise stud alpha in UfoUI.luau; check Shop, Index, Settings at 1600 wide and a 390x844 shot (U4).
9. **[M] Daily wheel countdown on the icon not seen with no spins** (WH2). UfoHud wheel icon; Studio look.
10. **[M] Juice pops and hub music not heard or seen** (J3, J4). Studio playtest, one claim and one buy shot, listen to the hub track once.

Next five (not in the top 10): W4 stale "no gender data" comment (UfoPlot 23); M2 lighthouse lamp (owner intent); A5 mammoth tusks and Rex upright; U3 top-bar chip styling; J2 lunge flash rate re-check.

## 5. Owner rulings that beat TAE (not gaps)
- Our 90 species, not TAE's; GlacierMammoth stays slate blue (DECISIONS 10-18).
- Weight: whole kg below 1 t, one decimal in t (OWNER_FEEDBACK 10-18). TAE "209 t" vs our "209.0 t" is the owner's choice.
- Males blue ♂, females pink ♀ (DECISIONS 10-18).
- Wheel: 1 free spin per day with countdown (DECISIONS 10-18), not play-time spins.
- No claim popups, no podium, no hotbar, no floor chevrons (FB items 6, 20, 24, 7).
- Clean hub, no fountain or windmill (owner FB 2026-10-18 item 56 brightness, decor rules).

## 6. Still to check in Studio (UNVERIFIED list)
- BEVEL_ON true: a lineup of 6 heroes and 6 batch species against FB_56 (A1).
- Stud look on V23_batch4 species at lineup distance (A2).
- Gender and weight tags in a Play shot with no event (W2).
- Wheel countdown with no spins (WH2).
- Phone 390x844 and 844x390 for the hatch, HUD, PLAYERS list and menus (U4, PL3).
- Hub music and a claim pop (J3, J4).
- Selftest PASS after 1e3853c (weight text); last recorded result was 1 FAIL before that fix.
