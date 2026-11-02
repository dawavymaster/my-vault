> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: COMPARER (R9)
updated: 2026-10-18
tags: [ufo-for-eggs, audit, tae-compare, animals, walk, hud, menus, cash-packs, wheel, trainer]
---
# TAE Compare R9 2026-10-18 (UFO for Eggs vs Throw an Egg)

Read-only. No Studio, no code edits, no lock. Scope: what changed since R8 (`TAE Compare R8 2026-10-18.md`): animal walk (V31-V34), HUD (V28), menus (V25/V26), gameplay review, cash packs, daily wheel and the trainer buy gain.

Tags: **VERIFIED** = read in a file, a commit, or a shot viewed today (named). **ASSUMED** = inferred from a commit message, a sim number or a doc. **UNVERIFIED** = needs a Studio or phone look, or TAE has no evidence. Severity: H = a first-session player or the owner feels it, or an owner ruling is not met; M = a kid notices; L = polish.

Owner rulings win over TAE (DECISIONS.md 2026-10-18 block, lines 131-156).

## 0. Evidence used
- Shots viewed today: `Screenshots\V31_anim_sheet.jpg` (9 archetypes, 6 frames each), `Screenshots\V34_dino_still_vs_FB54.png` (TAE FB_54 dino next to our dino stills), `Screenshots\V28_hud_tiles_after2.jpg` (HUD 1600x900), `Screenshots\V26_menu_shop_cash.jpg` (10:51), `Screenshots\V25_menu_wheel.jpg`, `Screenshots\V25c_menu_daily.jpg`, `Screenshots\V25_menu_index.jpg`.
- TAE references viewed: `Reference Images\...\video\TAEUI_01_hud_full_16x9.jpg` (HUD, boost chip top-right), `TAEUI_05_daily_31day.jpg`, `TAEUI_11_weights_shop.jpg`, `TAEUI_12_spin_wheel.jpg` (19 / 89 R$, countdown in window), `TAEUI_14_upgrades_speed.jpg` ("+1 Speed Upgrades!" toast), `owner\feedback_2026-10-17b\FB_54_TAE_ingame.png` (151 kg dino).
- Docs: `Animal Animation 2026-10-18.md` (rounds 1-4b), `STATUS.md` 10-18 lines, `audits\Gameplay Review 2026-10-18.md` (sessions 1-14b), `FIX_ROUND_2026-10-18.md`, `Product IDs.md` (batch 3), `OWNER_FEEDBACK_2026-10-18.md`, `DECISIONS.md` 10-18.
- Code (`.tools\UFOForEggs`, grep today): UfoModelBuilder.luau 23 (BRICK = AnimalStud), 3463 (`BEVEL_ON = true`); UfoConfig.luau 879 (`SCALE_MAX = 2.5`), 761 (`BUY_SECONDS = 5`), 210-213 (Cash1-4), 1097-1104 (wheel), 1317 (31-day Daily); UfoShop.luau 554 (cash pack list), 598 ("More coming soon!" fallback); UfoWheel.luau 247 (spin row + timer); UfoHud.luau 300 (wheel timer under the icon); UfoAnimate.luau 171-172 (LEG_LIFT / LEG_STEP).
- Commits: 6f999b1 (trainer buy gain, SellAnimals queue), 883f4f9 (HUD Lv), 65a9797 (cash pack ids, 10:59), 019f41d (rebirth gate 1.36K), d8ed76c and 3534d68 / e2c0240 (leg lift, dino pass).

## 1. What changed since R8 (closed or moved)
| R8 item | Now | Tag |
|---|---|---|
| A1 bevel OFF | `BEVEL_ON = true` (UfoModelBuilder 3463); owner: frame-bevel edges "Good" (DECISIONS 149) | VERIFIED (code, owner line) |
| A3 gold tier not met | Owner corrected it: gold + sparkles = a RARE ROLL (Golden mutation) on any animal (DECISIONS 149). Our build matches the corrected ruling | VERIFIED (code + owner line) |
| A4 size follows egg | `SCALE_MAX` 2.0 -> 2.5 (UfoConfig 879, DECISIONS 152). Biggest eggs now read big | VERIFIED (code); look UNVERIFIED |
| M2 lighthouse lamp, M3 outside hills | Owner-decided: lighthouse stays, outside back to before (DECISIONS 152) | ASSUMED (decision logged, look not shot) |
| PL1 Power column, PL2 overlap | Custom player list removed; default Roblox leaderboard in use (DECISIONS 155) | VERIFIED (decision; leaderboard enabled in session 14 probe) |
| Gameplay r1: ~40 sound ids unauthorised | 0 game sounds blocked; 23 blocked ids only in `ServerStorage.OwnerReference` (Sound Access audit). Publish step: exclude that folder (owner ask at publish) | VERIFIED (audit) |
| Gameplay: Index 0/25 | Harness artefact. Real hatch + ClaimEgg gave "Acorn Squeak added to your Index!" and 1/25 | VERIFIED (session 14b) |
| Gameplay: sell lost on double fire | SellAnimals queued, not dropped (6f999b1) | VERIFIED (code); Studio UNVERIFIED |
| Gameplay: Speed / Thrust stay 0 after buy | Lv N shown (883f4f9, Studio VERIFIED); buy gives 5 s of training at the new level (6f999b1) | VERIFIED (Lv in Studio); gain UNVERIFIED in Studio |
| Trainer gain vs owner rebirth 7-10 min | Coder note said 6.6 min at the old 800 gate. Commit 019f41d raised rebirth 1 to 1.36K Thrust: Good bot 7.2 min | ASSUMED (commit text, sim not re-run) |
| Cash packs not created | Created and wired: Cash1 9 R$, Cash2 29, Cash3 89, Cash4 199 (Product IDs batch 3; UfoConfig 210-213; 65a9797). The last shot of the Cash tab (10:51) was BEFORE the wiring | VERIFIED (ids); tab look UNVERIFIED |
| Daily wheel: no spin timer | Row under the wheel shows "Spin! / timer" (UfoWheel 247); HUD icon shows the day timer (UfoHud 300) | VERIFIED (code); look UNVERIFIED |

## 2. What we now do better than TAE (VERIFIED unless marked)
- **Trainer level on the HUD**: "Lv N" on Thrust and Speed, pulses on a change (883f4f9, Studio VERIFIED). TAE shows only the stat number.
- **Weight, gender and income split**: weight and gender rolled once at hatch and saved; income not weight-based (d8f7941). TAE rule UNKNOWN.
- **Real odds and no paid-random for restricted players** (kept, DECISIONS 10-16).
- **Walk variety in code**: 9 gait archetypes, a per-species row for all 90 species, and a signature motion per species; leg lift and step travel (d8ed76c); 3221 pure-math checks (petwalk_tests PASS). Its visible payoff is ASSUMED: AN1 shows the legs still do not read at play distance.
- **Default Roblox leaderboard** is live with Money / Rebirths / Thrust, no custom UI to maintain (session 14 probe VERIFIED).
- **Server safety**: unknown Act kinds dropped and logged, admin ids server-only, save-size gate and schema gate (security and save seats; Lune PASS, some Studio UNVERIFIED).
- **Daily is 31 days like TAE** (C.Daily, UfoConfig 1317); the menu shot shows the same 4-card strip with Ready / Locked / Claim (V25c). Parity.

## 3. Gap tables (remaining)

Columns: # | Area | TAE does | We do | Fix (file / module) | Sev | Tag

### 3a. Animal walk and look
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| AN1 | Walk legs readable at play distance | Walk cycle visible at normal camera (FB_54 / TAE frames show big legs under the body). TAE walk motion itself: no walk footage in the vault (TAE copy audit row 58 asks for 30-60 fps frames) | V31_anim_sheet: quad (ButtercupCalf), stomp (GlacierMammoth) and dino (RumbleRex) legs are still hard to see; waddle, hop, slither, fly, swim, scuttle read. V32 quad/stomp show steps better; V33 / V34 dino still weak (legs hidden under the body). Round 4 judged "not fixed" | (1) Capture 30 fps TAE walk clips for one quad, one stomp, one biped into `Reference Images`. (2) Judge our legs against those clips, not stills. (3) If still hidden: raise Quad / Stomp leg length or body clearance in UfoModelBuilder, then tune A.LEG_LIFT / LEG_STEP (UfoAnimate 171-172). Do not add more multipliers first | H | VERIFIED (sheet read); TAE motion UNVERIFIED |
| AN2 | Dino proportions | FB_54 dino (151 kg): tall thick legs, bevelled body, legs about 40 % of height | V34_dino_still_vs_FB54: our dino stills are low, wide and stubby, legs short, body sits on them. Owner said shapes OK (OWNER_FEEDBACK 148), so this is leg length, not a new silhouette | Biped leg parts in UfoModelBuilder +40 % length, or lift the torso; re-shoot V34 framing and place it next to FB_54 | M | VERIFIED (shot read); fix UNVERIFIED |
| AN3 | Stud texture | Smooth, even square-stud grid on bevelled bodies (FB_52, FB_56). Owner 10-18 (line 148): "a SMOOTHER stud texture like TAE" | Still `BRICK = "AnimalStud"` (UfoModelBuilder 23), the same v3 texture as R8. DECISIONS 135 named a "UfoBrick" MaterialVariant; the code does not use that name. No new lineup shot since R8 | Owner-approved smoother texture as the `UfoBrick` MaterialVariant (DECISIONS 135), swap the BRICK constant, one lineup of 6 heroes (V23 framing) vs FB_56 | M | VERIFIED (code name); look UNVERIFIED |
| AN4 | Per-animal uniqueness | Owner ask (10-18 animation): each animal unique. TAE: UNVERIFIED | 9 archetypes for 90 species; 26 quads share one gait and differ only by multipliers and one signature motion | Give the largest archetypes (Quad 26, Stomp 15) a second signature per family, or a per-species stride, after AN1 is judged | L | VERIFIED (archetype count, UfoAnimate table) |
| AN5 | Weak species carry-over | n/a | R8 A6 list (PricklyGecko, PearlNarwhal, SnorkelOtter, MittensWalrus, PebblePenguin) not re-shot since R8 | Close-up review with 1-2 species per frame, after AN1-AN3 | M | VERIFIED (R8 notes); look UNVERIFIED |

### 3b. Trainers and cash
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| TB1 | Buy feedback | Buy shows "+1 Speed Upgrades!" toast and the stat number moves (TAEUI_14; numbers 24 -> 30 across shots). Owner: purchases feel instant (DECISIONS 156) | Buy = 5 s of training at the new level (C.TRAINING.BUY_SECONDS, UfoConfig 761). At level 1 that is about +14 Thrust (coder note), shown in the toast and the Lv pulse. The number is small early | Keep 5 s (rebirth band holds per 019f41d). Add a "+N" pop on the stat row at the buy (U.pop, same as the Lv pulse) and show the gain in the toast with the new total. Owner may ask for a bigger first buy | M | VERIFIED (code 6f999b1); Studio UNVERIFIED |
| CP1 | Cash tab populated | Cash / gem packs in the shop (TAE shop tabs; TAEUI_11 shows the packs with prices) | Last Studio shot (V26_menu_shop_cash, 10:51) = empty "Cash Packs - More coming soon!". Cash1-4 now wired (65a9797, 10:59) and UfoShop 554 lists any CashPack with `U.ready`. Not re-shot | Studio: Play, Shop > Cash, one shot. If still empty: check the ids are non-zero in `U.ready` (UfoShop 554 / 598) and the Shop refresh. If shown: close | H | UNVERIFIED (tab look); VERIFIED (ids in code) |
| CP2 | Live price vs config | 19 R$ / 89 R$ (TAEUI_12) | Wheel row shows 18 / 81 (V25_menu_wheel) vs config 19 / 89 (UfoConfig 1103-1104). Managed Pricing is ON, so the live price wins (coordinator note, DECISIONS 2026-10-18 line 139) | None. Note only | L | VERIFIED (shot); ASSUMED (Managed Pricing source) |

### 3c. HUD
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| H1 | Boost chip dock | Boost chips ("X2 SPEED, 3 MINUTES") sit top-right, above the right stack of egg / pet / spin (TAEUI_01) | V28_hud_tiles_after2: "X2 CASH [15 MINUTES]" sits LEFT of the right column, not above it (the note in STATUS says the same). Owner ruling (DECISIONS 153): offer chips docked in a fixed column like TAE. Not met | UfoHud offer dock: anchor the chips above the Eggs tile at the column x, or move the column pad (the 24 pad, STATUS 10-18). Check at 1600x900 and 390x844 | M | VERIFIED (shot read); fix UNVERIFIED |
| H2 | Stat and board naming | "Speed / Power / Money" (TAE HUD, TAE board: Money / Rebirths / Power, OVH_12) | "Speed / Thrust / Money"; default board shows Money / Rebirths / Thrust (UfoConfig 362). Naming is ours by design | Owner call: rename the Thrust label to "Power" on HUD and leaderstats if he wants TAE words. Otherwise keep | L | VERIFIED (text in shots and config) |
| H3 | Top bar vs spawn boards | Top icons clear of world titles | Session 1 saw overlap at the spawn camera (low). V28 at 1600x900 is clear | Phone 390x844 and 844x390 shot (see section 5) | L | UNVERIFIED (phone) |

### 3d. Menus and flow
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| MN1 | Menu stud contrast | Studded bodies and bars (OVH_02). Carry-over of R8 U1 / U2 | Panel stud at body transparency 0.82, title bar alpha as R8. No new shot | Raise body stud contrast (alpha to about 0.7) in UfoUI U.studs / U.studBar; shoot Shop, Index, Settings at 1600 wide | M | VERIFIED (R8 config); look UNVERIFIED |
| MN2 | Tutorial how-to lines | Clear "tap here" steps (TAE onboarding) | Lines for Place Egg / Hatch / Claim added (8e52443); free-reward Like/Group gate in code (group only, like ignored). Neither shot in Studio | Reset the profile, walk steps 3, 3b, 3c and the free gift; one shot each | M | VERIFIED (code); Studio UNVERIFIED |
| MN3 | Fuse "OK!" popup | n/a in TAE research | The result tip (UfoFuse drawTip) stays over the Fuse window (session 14, V30_play_08) | Move the tip under the window or close it on the next tap (UfoFuse SideL 350) | L | VERIFIED (session 14 shot); fix UNVERIFIED |
| MN4 | Wheel countdown look | Countdown in the window footer and on the icon (TAEUI_12) | Code has both (UfoWheel 247, UfoHud 300). Session 14b saw no timer on the wheel itself | Studio: no spins banked, shot of the wheel footer and the HUD icon | L | VERIFIED (code); look UNVERIFIED |
| MN5 | Index | Tabs by rarity, "Collect 25 ... +25 % Money Boost" (TAE Index) | Same tabs and the same line (V25_menu_index) | None. Parity | - | VERIFIED (shot) |

### 3e. Closed in R8 and not counted again
Bevel (A1), gold rare roll (A3), size clamp (A4), outside and lighthouse (M2, M3), player list (PL1, PL2), sound ids, Index 0/25, sell double fire, trainer level display, daily count (31), wheel timer code.

## 4. Top 10 fixes (ranked; appended to FIX_ROUND_2026-10-18.md)
1. **[H] Cash tab may still be empty** (CP1). Studio Shop > Cash shot after 65a9797; if empty, check the `U.ready` ids in UfoShop 554. UNVERIFIED.
2. **[H] Walk legs unreadable at play distance** (AN1). Capture TAE walk clips first, then judge our legs against them; then leg length / clearance in UfoModelBuilder before more multipliers. VERIFIED (sheets).
3. **[M] Dino and quad leg length vs FB_54** (AN2). Biped / Quad leg parts +40 % or lift the torso; shot V34 next to FB_54.
4. **[M] Smoother stud texture not applied** (AN3). Owner ask 10-18 line 148; `UfoBrick` MaterialVariant per DECISIONS 135; swap BRICK in UfoModelBuilder 23.
5. **[M] Boost chip not docked above the right column** (H1). Anchor the X2 chips above the Eggs tile (UfoHud offer dock); shot at 1600x900.
6. **[M] Buy gain has no visible pop** (TB1). Stat-row "+N" pop and the new total in the toast (U.pop). Keep 5 s; owner may ask for more.
7. **[M] Menu stud contrast still faint** (MN1). Body alpha about 0.7 in UfoUI; shoot Shop, Index, Settings.
8. **[M] Tutorial how-to lines and Like/Group gate not seen in Studio** (MN2). Reset, walk steps 3, 3b, 3c and the free gift.
9. **[L] Thrust vs Power naming** (H2). Owner call; default keep.
10. **[L] Fuse "OK!" tip covers the Fuse window** (MN3). Move or auto-close the tip.

Next five (not in the top 10): AN4 second signature per family; AN5 weak species close-up (PricklyGecko, PearlNarwhal, SnorkelOtter, MittensWalrus, PebblePenguin); MN4 wheel footer and icon countdown shot; H3 phone top bar 390x844 / 844x390; CP2 Managed Pricing vs config price note (18 / 81 live).

## 5. Still to check in Studio (UNVERIFIED list)
- Cash tab (CP1), wheel footer countdown (MN4), boost chip dock (H1 after the fix).
- Buy pop and toast with a level-1 buy (TB1); the rebirth band at 7.2 min has no Studio check.
- Walk look: V31 / V32 / V33 / V34 framing next to TAE walk clips (AN1-AN2).
- Stud texture after the swap (AN3); menu stud contrast (MN1).
- Tutorial how-to lines and the free-reward Like/Group gate (MN2).
- Phone 390x844 and 844x390 for HUD, offers, Shop, Daily (H3, H1).
- Sell queue after a double fire (6f999b1 note; verify in Studio, low).

## 6. Owner calls (only blockers)
1. Thrust vs Power on the HUD and board (H2). Default: keep Thrust.
2. TB1 bigger first buy gain? Default: keep 5 s plus the pop.
