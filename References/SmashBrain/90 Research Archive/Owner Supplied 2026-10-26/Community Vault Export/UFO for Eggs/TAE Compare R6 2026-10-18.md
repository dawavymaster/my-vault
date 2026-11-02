> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: COMPARER (R6)
updated: 2026-10-18
tags: [ufo-for-eggs, audit, tae-compare, hud, menus, hatch, map]
---
# TAE Compare R6 2026-10-18 (UFO for Eggs vs Throw an Egg)

Read-only compare. No code edited, no Studio used (studio.lock is held by "playtester R5", fresh 07:10 today). Areas: HUD, top stack, shop, wheel, Thrust / Speed menus, Index, hatch, map.

Tags: **VERIFIED** = seen in an image (file named). **ASSUMED** = read from code or notes, or an inferred number. **UNVERIFIED** = not visible in any frame I opened, or needs a live check.

Severity: H = a first-session player feels it, or money / broken; M = a kid notices; L = polish. Owner rulings in DECISIONS.md and OWNER_OVERHAUL_2026-10-17.md win over TAE (section 5).

## 0. Evidence used
- Ours: `Screenshots\V15_*` (16 frames opened: hatch_event, index_claim_per_animal, wheel_menu_fixed, shop_bundles, stand_speed, thrust_stand_cards, stand_ufos, stand_sell, stand_free_rewards, meter_transparent, map_hub, map_stalls_showcase, pen_pets, training_no_stop_button, join_daily_popup_banner_hidden, update_log) and `V16_top_stack*.jpg` (all 4).
- Zooms made in the scratchpad (not in the project): V16_top_stack_iphone14 (phone hatch title), title bars of V15_index / V15_stand_speed / V15_shop_bundles.
- TAE: `Reference Images\UFO for Eggs\owner\overhaul_2026-10-17\OVH_01, 02, 03, 11, 12, 22, 23`; `Reference Images\UFO for Eggs\video\TAEMOD_16_*`, `TAEUI_12_spin_wheel`, `TAEUI_16_throw_meter`. TAE sound is not captured (UNVERIFIED everywhere).
- Code read (grep, read-only): UfoHatch.luau (bigText, TEXT_PX / TEXT_HOLD), UfoUI.luau (U.topStack, U.announce, top bar), UfoHud.luau (slot tiles, stats, top row), UfoConfig.luau (prices), UfoRun.luau (meter), UfoClient.luau (captions), UfoStands.luau (Thrust / Upgrades), UfoIndex.luau, UfoUIWindow.luau (studBar). graphify was not run; I grepped the files directly.

## 1. Bottom line
- Matches TAE well: offline banner wording, gold event tile, right column (egg / paw / spin), left 2x2 grid, Index footer ("Collect 25 ... +25% Money Boost!", n/25 bar, CLAIM ALL), Free Reward window, the top stack at 1920 wide (VERIFIED: V16_top_stack, V16_top_stack_banner_feed).
- Top gaps: (1) the open phone hatch-title bug, still visible in the newest phone frame; (2) shop / wheel / Speed prices differ from the config; (3) hub is sparse; (4) no pen hatch beat seen; (5) Roblox's top bar is not in our frames.
- **Correction:** STATUS.md's 2026-10-18 HUD line says V16_top_stack_iphone14.jpg shows "no overlap". It does not. The title covers the Index "!" badge, the X2 CASH offer and reaches the egg tile (section 2). Fix the STATUS line.

## 2. Open bug: phone hatch title runs over the side tiles (about 2 s)

**What the frame shows.** V16_top_stack_iphone14.jpg (844 x 390). "Golden Pumpkin Drake" spans about x 200 to 645 px, covers the X2 CASH offer and the Index "!" badge, and runs up to the egg tile's "2" badge. The "Gold Rush" bar and the offline line sit under it. VERIFIED.

**How long.** About 2 s: TEXT_HOLD 1.3 s x SLOW_K + 0.35 s scale-in + 0.3 s fade (UfoHatch.luau lines 125, 188-210). ASSUMED from code.

**Root cause (from code).**
1. UfoHatch.luau `bigText`: the holder is `UDim2.new(0.92, 0, 0, px*1.75)` at `Position fromScale(0.5, 0.3)`, with px = TEXT_PX[rank] x HudScale (88 for Mythic / Secret). The title may take 92 % of the screen width, so nothing keeps it off the side columns. VERIFIED (code), overlap VERIFIED (frame).
2. Height: 88 x 1.75 = 154 design px, about 40 % of a 390 px phone. The stack starts near 0.2 H, so the block reaches down into the tile band that starts near 0.3 H. ASSUMED (sizes from frame, not measured).
3. UfoUI.luau `U.topStack` gives the title prio 100 in a full-width (0.96) box with no notion of the side columns.

**Proposed fix (not applied; for owner approval).**
1. UfoHatch.luau `bigText`: when the viewport is short or narrow (ViewportSize.Y < 500 or X < 900), use a centre band 0.60 of the screen wide, centred, with ClipsDescendants on the holder.
2. Same function, phones: cap the title height so it ends above about 0.3 H: px = min(px x hs, 0.13 x ViewportSize.Y / hs), holder height = px x 1.75.
3. UfoUI.luau `TS.add`: accept an optional `band = {x0, x1}` so the stack sets the item's X scale. The hatch passes the centre band; banner and feed keep full width.
4. Keep TEXT_HOLD 1.3 s. A title that no longer covers tiles can stay about 2 s.
5. Acceptance: re-shoot at 844 x 390, 750 x 390, 1920 x 1080, and 480 x 320 (the owner's small phone). The title's AbsolutePosition and Size must not intersect the Index tile, the X2 offer, or the egg / paw tiles. Run roblox-ui-checker. Name the shot V17_hatch_title_iphone14.jpg.

**Same frame, lower severity (L):** the "You make $41.5M Offline" banner sits over the world sign "FREE REWARDS" ("FREE REW" is hidden). A world sign, not the stack. Accept or move the sign.

## 3. Gap table

Columns: # | Area | TAE does (frame) | We do (frame) | Fix (file / module) | Sev | Tag

### HUD and top bar
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| H1 | Roblox top bar | Roblox logo, menu, chat with badge, mic, then backpack, gear, calendar, UPD pill (OVH_01/02/12) | Only gear, calendar, book, UPD icon, gift in V15/V16. No Roblox logo, menu or chat. Code uses TopbarSafeInsets (UfoUI.luau ~794, UfoHud.luau ~753); grep found no SetCoreGuiEnabled | Live phone check. If the core bar is hidden in the build, unhide it: phone players need the Roblox menu to leave or reset | H | UNVERIFIED |
| H2 | Rebirth tile label | "Rebirth" word under the icon, red "!" when ready (OVH_02, OVH_03) | Tile shows only "4%" (V16_top_stack, V15_stand_speed). No word | UfoHud.luau ~162 (slot "Rebirth"): add the label | M | VERIFIED |
| H3 | Wheel countdown | "23h 30m" / "23h 59m 59s" under the wheel icon (OVH_01, TAEUI_12) | "Spin (2)" label and "!" only (V15_wheel_menu_fixed, V16_top_stack) | UfoHud.luau ~301 (wheel slot): add next-free-spin timer; source in UfoWheel.luau (existence ASSUMED) | M | VERIFIED gap |
| H4 | Stats line 4 | "Friend Boost +0%" (OVH_01/02) | "Money Boost +0%" (UfoHud.luau ~539, MONEY_WORD) | Keep: we have no friend mechanic. Owner call | L | VERIFIED |
| H5 | Live player panel | Top-right "People / Money / Rebirths / Power" list (OVH_11, OVH_12) | None in any V15 / V16 frame | Optional; owner call (it is a score list, see DECISIONS 2026-10-17 "no dedicated scores"). Data: UfoSocialServer.luau | M | VERIFIED absent |
| H6 | World board at screen edge | Boards sit in view (OVH_23) | "Weekly Top Spenders" cut at left edge ("EEKLY TOP SPENDERS", V16_top_stack). Top icon row sits on the world "TIME PLAYED" sign (V16_top_stack_iphone14) | UfoWorldBuilder.luau board position | L | VERIFIED |
| H7 | Feed toast on world sign | Toasts are clear of world labels | "NEW! Pumpkin Drake added to your Index!" lies over world sign "Upgrade Thrust Trainer" (V16_top_stack) | Accept, or move the sign | L | VERIFIED |
| H8 | Event bar | Slanted "Gold Event In" bar (OVH_23) | Straight bar | Keep: owner override (OWNER_FEEDBACK item 9) | - | VERIFIED |

### Top stack and toasts
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| T1 | Stack order at 1920 | Title / bar / banner stack | Title, Gold Rush bar, banner and toasts stack with no overlap (V16_top_stack, V16_top_stack_banner_feed) | none (done) | - | VERIFIED |
| T2 | Stack at phone | n/a | Title overlaps side tiles (section 2) | section 2 | H | VERIFIED |

### Shop
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| S1 | Shop prices | PRO PACK 5X VALUE, R$90 tile (OVH_25) | Shop shows PRO Pack **90** (V15_shop_bundles). Config ProPack Price = **99** (UfoConfig.luau ~1366, DECISIONS: Pro Pack 99). Wheel shows "+3 Spins 18" and "MEGA DEAL 81" (V15_wheel_menu_fixed); config Spins3 = **19** (~1101), Spins9 = **89** (~1102). Speed and Thrust step buttons show **17** (V15_stand_speed, V15_thrust_stand_cards); config SpeedStep1 / ThrustStep1 = **18** (~1377, ~1381) | Owner: check the Creator Hub product prices against config. If UfoShop / UfoStands hard-code numbers, fix them there. The cause is UNVERIFIED | H | VERIFIED (frames vs config), cause ASSUMED |
| S2 | Shop title studs | Yellow studded title with clear stud tiles (OVH_22, OVH_02) | studBar present but stud contrast very low (title-bar crop of V15_shop_bundles, V15_index). Reads as flat gradient at phone size | UfoUIWindow.luau ~37-45: raise the stud contrast and the Light / Dark values of U.studBar. Owner order: studded title on every menu | M | VERIFIED |
| S3 | Bundle layout | Cards fit the frame (OVH_25) | "PRO Pack" heading clipped under the first card; "5X VALUE!!!" banner covers a card corner; third card cut (V15_shop_bundles) | UfoShop.luau bundle layout: header width, card width or scroll inset | M | VERIFIED |
| S4 | Odds strip | None | "Each spin can win:" odds row under PRO pack | Keep: DECISIONS 2026-10-16 (paid random shows odds) | - | VERIFIED |

### Wheel
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| W1 | Wheel window | Wheel + two spin packs under it + timer (TAEUI_12) | Wheel + "+3 Spins 18" + "MEGA DEAL 81" + "Spin! (2)" (V15_wheel_menu_fixed) | Price fix (S1), timer (H3) | M | VERIFIED |

### Thrust and Speed menus
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| M1 | Thrust card renders | Each tier has its own bigger render: "Small Normal" to "Big Normal" (OVH_22) | "Tiny Thruster" and "Puff Jet" use the same grey engine body with a yellow nozzle (V15_thrust_stand_cards) | UfoStands.luau engine render per tier (ViewportFrame builder, ladder near ~167). The owner's Thrust layout is still coming, so only render scaling is proposed | M | VERIFIED |
| M2 | Thrust window edges | Scroller inside the frame, X inside the title bar (OVH_22) | Third card ("Small E...") cut at the right edge; X straddles the bar edge (V15_thrust_stand_cards) | UfoStands.luau window width and close-button anchor (U.window opts, UfoUIWindow.luau) | M | VERIFIED |
| M3 | Tutorial arrow | None | The down arrow sits over "+3 Thrust/s" on the Puff Jet card (V15_thrust_stand_cards) | UfoStands.luau arrow position, or hide on cards | L | VERIFIED |
| M4 | Speed "Upgrades" window | One row, empty lower band (OVH_12) | One row, lower 40 % empty (V15_stand_speed). TAE's lower band is smaller (about 30 %) | Size the window to row count: UfoStands.luau via U.window height. This is smaller than R5 row 14 said | L | VERIFIED |
| M5 | R$ button | Rainbow R$ button on the next card (OVH_22) | Yellow button with green R$ icon | Keep for now; rainbow style only on owner approval | L | VERIFIED |
| M6 | Window titles | Studded (OVH_12 blue, OVH_22 yellow) | Speed / Index / Daily / Update log blue, Thrust / UFOs / Shop gold, Free Reward purple, Sell red. Studs faint (S2) | S2 | M | VERIFIED |

### Index
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| I1 | Mutation tab column | Plain coloured text tabs, all visible, 8 tabs (OVH_02) | Filled coloured boxes with red dots. Last tab (Cosmic) cut at the window's bottom edge (V15_index_claim_per_animal) | UfoIndex.luau: tab column height or scroll inside the window | M | VERIFIED |
| I2 | Card art and price | Large render with "$" pill over it, claim via CLAIM ALL (OVH_02) | Small render, text under it, per-card "CLAIM $50" button (V15_index_claim_per_animal) | UfoIndex.luau card layout: render about 60 % of card, "$/s" pill. Per-card claim is extra: owner call | M | VERIFIED |
| I3 | Footer and CLAIM ALL | "Collect 25 Normal Animals For +25% Money Boost!" + bar + CLAIM ALL (OVH_02) | Same wording, "3/25 Collected", "CLAIM ALL: $300K" (V15_index_claim_per_animal) | none (parity) | - | VERIFIED |

### Hatch
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| Hx1 | Phone title overlap | n/a | Section 2 | UfoHatch.luau bigText + UfoUI.luau TS band | H | VERIFIED frame, ASSUMED cause |
| Hx2 | Pen hatch beat | Big egg in the pen, "E Hatch" prompt, timer, burst with pets (TAEMOD_14, TAEMOD_16) | No pen egg, prompt or growth in any V15 / V16 frame. Result only: "You hatched a Golden Pumpkin Drake! ($4.8K/s)" + title (V15_hatch_event) | Capture a pen egg first. If missing: UfoPlot.luau (egg prompt, growth) and UfoHatch.luau | H | UNVERIFIED |
| Hx3 | Hatch layering at 1578 px | Stack | "SECRET!" over the "NEW! ... Index" toast and feed line (V15_hatch_event, before the topStack fix) | Done at 1920 (V16). Re-check on phone (Hx1) | - | VERIFIED |

### Map
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| P1 | Hub density | Trees, stone boards, pens, stalls, Fuse machine, plinth in one view (OVH_23) | Five pens on a flat lime slab, large empty yellow strip, few props (V15_map_hub). Stall group sparse (V15_map_stalls_showcase) | UfoWorldBuilder.luau: hub depth, prop clusters (trees, pond, rock stack), a plinth on the axis. UfoPlot.luau for pens | H | VERIFIED |
| P2 | Stall rings | Thick coloured ring per stall (OVH_11, OVH_23) | Sell ring thick red and UFOs ring purple (V15_map_stalls_showcase). Speed ring not in any V15 frame | Check the Speed ring in a live frame | L | VERIFIED (Sell, UFOs) / UNVERIFIED (Speed) |
| P3 | Plot billboard | Avatar render + name above the plot (OVH_06) | Name and @handle above the pen (V15_pen_pets). A round disc sits above the name; whether it is the headshot is UNVERIFIED | UfoPlot.luau billboard: confirm the headshot loads, fallback silhouette | M | UNVERIFIED (headshot) |
| P4 | Navy sign slab (R5 row 20) | Small blue sign on a post (OVH_08) | Small navy pen-gate signs (V15_map_hub). No slab in any V15 frame | Close R5 row 20 as not reproduced in V15 | L | UNVERIFIED (gone) |

### Other menus (not in the asked list, found while comparing)
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| O1 | Sell window readability | n/a in our TAE set | "Golden Pumpkin Drake" grey text on navy card, almost unreadable (V15_stand_sell) | Sell card name colour: UfoStands or the Sell module | M | VERIFIED |
| O2 | Daily window | Day cards in a horizontal scroller, cut at edge (OVH_21) | Day 4 card cut at right edge; blue flat title (V15_join_daily_popup_banner_hidden). Window shown on join: owner ruled no auto-open, so whether this was player-opened is UNVERIFIED | Daily module: clip / scroll inset; confirm no auto-open | L | VERIFIED (cut) / UNVERIFIED (auto-open) |
| O3 | Meter captions | One label "Tap to Throw!" (TAEUI_16) | Two captions: "Tap on the green!" (centre) and "Click to Launch!" under the bar (V15_meter_transparent) | UfoClient.luau and UfoRun.luau: keep one caption | M | VERIFIED |
| O4 | Meter fill | Bar fills white / green (TAEUI_16) | Amber fill at 0 % (V15_meter_transparent). Red-to-green shading in UfoRun.luau ~12 not seen in any mid-fill frame | Capture a mid-fill frame first | L | UNVERIFIED |

## 4. Top 10 fixes (ranked; appended to FIX_ROUND_2026-10-17.md)
1. **Phone hatch title over side tiles** (Hx1, section 2). UfoHatch.luau bigText, UfoUI.luau TS band option. H. VERIFIED frame, ASSUMED cause.
2. **Prices differ from config** (S1). Creator Hub check first; UfoShop.luau / UfoStands.luau if hard-coded. H. VERIFIED frames.
3. **Roblox top bar on phone** (H1). Live check; UfoUI.luau ~794, UfoHud.luau ~753. H. UNVERIFIED.
4. **Pen hatch beat missing** (Hx2). Capture first; UfoPlot.luau, UfoHatch.luau. H. UNVERIFIED.
5. **Hub too sparse** (P1). UfoWorldBuilder.luau, UfoPlot.luau. H. VERIFIED.
6. **Rebirth tile has no label** (H2). UfoHud.luau ~162. M. VERIFIED.
7. **Wheel has no countdown** (H3). UfoHud.luau ~301, UfoWheel.luau. M. VERIFIED.
8. **Thrust cards: same render, clipped, X outside bar** (M1, M2). UfoStands.luau. M. VERIFIED.
9. **Title studs too faint on every menu** (S2 / M6, owner order). UfoUIWindow.luau U.studBar. M. VERIFIED.
10. **Two meter captions** (O3). UfoClient.luau, UfoRun.luau. M. VERIFIED.

Next five (not in the top 10): Shop bundle layout (S3); Index tab column clipped (I1); Index card art (I2); Sell window readability (O1); Hub stall ring check (P2).

## 5. Owner rulings that beat TAE (not gaps)
- Straight event bar, not slanted (OWNER_FEEDBACK item 9).
- No hotbar; UFOs opens from a hub stand, no HUD tile (OWNER_FEEDBACK items 5, 7).
- No claim popups; Daily does not auto-open (OWNER_FEEDBACK item 6).
- Paid random shows odds (DECISIONS 2026-10-16).
- No dedicated scores (DECISIONS 2026-10-17): H5 is an owner call.
- Thrust menu contents are still owed by the owner (OWNER_OVERHAUL): only render and clipping fixes are proposed (M1, M2).
- Robux steps sold for Thrust / Speed (OWNER 2026-10-17): keep the R$ button; rainbow style only on approval (M5).
- Money Boost naming kept (H4) until the owner asks otherwise.

## 6. Corrections to earlier audits
- R5 HUD row 1 (UPD pill): done. V16 shows the icon only (VERIFIED).
- R5 HUD row 9 (layering): fixed at 1920 (VERIFIED). Still broken for the hatch title on phone (section 2).
- R5 Whole Game row 4 (Rebirth label): still open (H2, VERIFIED).
- R5 Whole Game row 15 (Gift "(soon)"): not visible in V15_shop_bundles. UNVERIFIED that it is gone.
- R5 Whole Game row 16 (Welcome back on phone): no V15 / V16 frame. UNVERIFIED.
- R5 Whole Game row 20 (navy slab): not reproduced in V15 (P4).
- R5 HUD row 14 (Upgrades empty half): real, but smaller than R5 said (M4).
- STATUS.md 2026-10-18 HUD line: see section 1 correction.

## 7. Still to capture (UNVERIFIED list)
- Roblox top bar on a phone (H1).
- Pen egg with "E Hatch" prompt and growth (Hx2).
- Hatch at t=0 / 1 / 2 s on a phone (section 2 acceptance).
- Landing beat (light column, counter freeze) (R5 row 35).
- Welcome back on iPhone (R5 row 16).
- Speed stall ring (P2); plot headshot (P3); mid-fill meter (O4).
- TAE sound (all rows).
