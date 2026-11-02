> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 8
area: C (client UI after the owner's 2026-10-23 changes, plus the R5/R6 480x320 leftovers)
date: 2026-10-23
seat: bug hunter (read-only, no code edited, Studio not touched, no lock taken)
---
# Bug Hunt R8 - Area C: client UI

Code root `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs`, HEAD `2c40d34` (working tree: UfoShop, UfoRun, UfoConfig, UfoServer, UfoShopServer, UfoWorldBuilder WIP; none of the findings depend on it).
Read: `02 COMMON RULES`, `32 BUG HUNTER`, `03 BUG HUNT`, `Bug Hunt R7 C UI`, R5/R6 Integration + Verified.
**Label for every row: UNVERIFIED in Studio** (code trace plus arithmetic from the formulas in `UfoUI.luau`, `UfoHud.luau`, `UfoEscape.luau`, `UfoRun.luau`). Where a number was measured by an earlier integrator I say so.

## Result: 0 HIGH, 5 MED (new or still open), 5 LOW

Reviewed: 913be05 + 2c40d34 (tutorial, UfoClient.luau 225-853), 8bafba6 (HUD / menus / prompts), 95e88d8 (Shop tabs, wheel, UfoTrails), 369ccc3 (pen animal moves, UfoPetWalk P1 block).

## Findings

| # | Sev | File:line | Exact trigger | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R8-C1 FIXED b62c799 (UNVERIFIED in Studio) | **MED** | UfoTrails.luau:202-213 (with UfoUIWindow.luau:356-363) | Open the UFO Shop (hub UFO stall). Scroll right to a skin card, or any trail card left of the next-to-buy trail. Tap EQUIP (or Buy a trail). The State key changes (`TrailOn` / `SkinOn` / `TrailsOwned`), so `U.redraw("Trails")` runs. | `U.refresh.Trails` ends with a `task.defer` that scrolls to "the next trail to buy (or the equipped one)". It runs on EVERY redraw, not only on open. `U.redraw` restores `CanvasPosition`, then the deferred call overwrites it. After EQUIP SKIN the row jumps back to the trail cards (the skins sit after all trails), so the player loses the card they just used. The comment says "open on", the code does not check it. Fix: run the snap only from the first refresh after `U.open` (a `justOpened` flag cleared by the snap, set in an `U.openAt.Trails`-style hook or when `U.openName` flips to Trails). | HIGH (code quoted, no gate) |
| R8-C2 FIXED b62c799 (UNVERIFIED in Studio) | **MED** (leftover R5/R6) | UfoEscape.luau:142-143 (GO), UfoHud.luau:301-316 (`placeRight`), UfoRun.luau:32 (R.gui DisplayOrder 8 > HUD 5) | Touch device at 480x320, any escape (GO shows). | GO is `max(110, 150*kk)` = 110 px, bottom-right (x 356-466, y ~168-278 at vp 480x300). The right column (Wheel, Pets) sits x ~400-462, y ~50-251 (HUD scale 0.42 floor). `placeRight` only slides the column for Roblox's own JumpButton; it does not know GO. GO is in a higher-order ScreenGui, so it also **eats the taps** meant for Wheel / Pets under it (measured overlap -22 / -24 px by the R5/R6 integrator; arithmetic agrees). A smaller GO cannot fix it (the column leaves about 3 px). Fix: while `E.goBtn` exists, `placeRight` slides the column left of GO the same way it does for the jump button (offsets only, same layout; the HUD already hides nothing in a run), or hide the column during Escaping. | HIGH (geometry from formulas) |
| R8-C3 FIXED b62c799 + adb0e5f (UNVERIFIED in Studio) | **MED** (leftover R5/R6) | UfoRun.luau:739-746 (width), 761-775 (label) | 480x320, any run (the bar shows from launch). | 9 zones x weight 2 = 18 units. `SEG_MIN = 74` wants 666 px, but the width is capped at `0.8 * scrW` = 384 px, so each zone tile is 384 / 18 x 2 - 4 = about 39 px wide. "SUGARPOP" (8 letters) cannot fit 39 px at 14 px, so `TextScaled` shrinks it to 7 px (measured 7 px by the integrator). `narrow` only shortens multi-word names ("Zorb"); it does nothing for a long single word. The label also carries `U.minText`, whose floor is overridden by the width. Owner rule: text >= 14 px. Fix: on `narrow` bars, show a short form for a long name (first 5 letters, or the zone number), or let the bar use the full width. | HIGH (arithmetic + measured) |
| R8-C4 FIXED b62c799 (UNVERIFIED in Studio) | **MED** (new) | UfoClient.luau:508-540 (`placeLine`), UfoEscape.luau:142 | 480x320 touch, the first escape of a fresh profile (tutorial step 4). | The tutorial line "Hold GO to RUN!" sits at 0.76 H, centred, 34 px text. Width about 300 px (text 280 + 2 x 10 padding), so it spans x 90-390; GO starts at x 356. The line (drawn above GO, DisplayOrder 40) overlaps GO's top-left by about 30 px and its end ("N!") runs over the GO circle. `clearSpot` only dodges my UFO and the boxed HUD target, never GO. At 568 wide and above there is no overlap (line right edge 434 vs GO left 444). The sub line "Gate in 123 m" sits above it and is clear. Fix: in a run, clamp the line's right edge to `E.goBtn.AbsolutePosition.X - 8` (shift it left) or pass GO as a third box to `clearSpot`. | MEDIUM (width estimated; 4 px text-width error does not change it) |
| R8-C5 FIXED b62c799 (UNVERIFIED in Studio) | **MED** (leftover R5/R6, wider than reported) | UfoHelperUI.luau:39 and :73 | 480x320 (and about equal at iPhone 14), open the Helper window. | The window is `Horizontal`, so `ws` = 238 x 0.92 / 430 = 0.51 at 480x300. Note box is 520 design = 265 px wide, text floor 14 px. "Faster Helper owned: trips are twice as fast!" (45 chars, about 330 px at 14 px) is cut (measured by the integrator). The DEFAULT note "Your helper brings back 1 egg from your best zone." is LONGER (50 chars, about 365 px), so it is cut for every player, not just owners of the pass; the integrator's profile owned the pass, so only the short one was caught. Fix: shorter lines ("Brings back 1 egg" / "Trips twice as fast!") and/or two lines in a 56-high box (the window has 40 design px of slack: rows end at y 328 of 366). | MEDIUM (default line by length, the owned line measured) |

### LOW rows

| # | Sev | File:line | Trigger | What goes wrong |
|---|---|---|---|---|
| R8-C6 | LOW (R5/R6 leftover, narrowed) | UfoEscape.luau:278-286 | Touch at 480, pill text 11 px was measured on a profile with `Escapes == 0` and the tutorial already done. | `firstEscape` text "RUN! Hold GO, steer with the stick" (34 chars) in a 216 px pill (pk 0.30), 17 px tall. A real fresh player has the tutorial RUN! line up in that moment and `oneHint` hides the pill (UfoClient.luau:703), so it is only seen with the tutorial off. Escapes 1-9 use "RUN! Hold GO to fly home!" (25 chars): about 185 px at 14 px, fits (`U.minText` lifts the 11 px cap to 14). Cheap fix if wanted: the touch first-escape line "RUN! Hold GO to fly!" and a pill height floor of 28 px. |
| R8-C7 | LOW | UfoWheel.luau:30-40, 66-70 | 480x320, open the wheel. | `fitR` clamps the radius at 120, which is more than fits (the formula gives 77). The wheel stays R 120, the window is shortened to 375 of 412 design px, and the "+3 Spins!" / "+9 Spins!" under-labels (added in 95e88d8, row height 100 -> 118) end about 0-7 px from the bottom edge (model checked against the R3 measurement: Spin button y 233 before). Not cut off by arithmetic, but no safe margin. Treat the Bare window like a `Horizontal` one (scale whole). |
| R8-C8 | LOW | UfoHud.luau:906-912 (Launch big style), UfoRun.luau:1949 | Pending eggs fill the cap, stand at the pad. | The "PLACE EGGS FIRST" label comes from the "Launch" action, so it gets the BIG 112 px Launch style (52 px cap, 270 px box): a 16-char label shrinks to about 30 px in a button that now looks like the main Launch call. Owner U1 asked only for the Launch word to be big. Use the big style only when the label is "Launch!". |
| R8-C9 | LOW | UfoClient.luau:386-387 (step 8) | Tutorial step 8 "Upgrade your Speed!" after the player spends the cash on Thrust / a pen item. | The step only moves forward, so the window path says "Tap the green $80!" while the card is not affordable. No softlock (cash comes back from launches), the tutorial just stays up. Same as the old Thrust step. |
| R8-C10 | LOW | Roblox default Backpack (not disabled; eggs are Tools since 0fe907b), UfoHud.luau:853 | 480x320 holding egg Tools while the Launch button is up. | The default hotbar (about 45-64 px tall at the bottom) overlaps the lower part of the 112 px Launch button (Main bottom at 0.88 H = y 264). UNVERIFIED (hotbar size on the emulator not read). |

## Re-check of the fixes the lead listed (all OK by trace)

| piece | verdict | trace |
|---|---|---|
| Tutorial T1-T5 (913be05) | OK | Step list = 8, `#STEPS + 3 == C.TutSteps` (11), launch-first order kept. Four shades (Interactable false) never block taps. Spotlight loop is disconnected when no target (`syncGuideConn`). `popDone` waits for no window and mode Lobby (600 s cap), `Fxs.TutorialDone` joins on `donePop` once, state reset on a lower `Tut` clears the flags. `tell` re-sends every 2 s. |
| Tutorial egg lines (2c40d34) | OK | `holdingEgg` reads Tool attribute `UfoEgg` set at UfoPlotServer:1019. `hatchLine` matches the default prompt. The ghost hides the line (UfoClient.luau:760). |
| 8bafba6 Launch size, banner fade | OK | `mainFit.key` includes `|big`, label box clamped to the 380 holder. Banner fade ends with `Visible = false`; `BN.want` follows window state; the pinned top-stack item follows Visible. |
| 8bafba6 Roblox default prompts | OK | `promptLook` is idempotent (guards `~= Default`). The Sell stand prompt is also destroyed by the server (UfoPlotServer:1865), so the client switch-off is only a backstop. Initial prompts get one `promptLook` and no signals; only prompts that exist at load, which the server already made default. |
| 8bafba6 Thrust opens at start, Settings rows, Rebirth, Index, Pets | OK | `U.open` zeroes `CanvasPosition` (UfoUIWindow:346); no leftover reference to the removed `pn` or Auto keys; Rebirth "Pets stay!" matches `KEEP[1]` = Pets. No removed owner item came back. |
| 95e88d8 Shop tabs | OK | Tab hit area gets a TapPad on touch (UfoUI.luau:226), so the 48 design px tab (33 px at ws 0.7) still has a 60 px target. `sectionY` / `syncTabs` read live positions, tabs hide with their section, `activeTab` reset on redraw. |
| 95e88d8 Trails window | OK except R8-C1 | `U.window` args in the right order (headCol 6th, opts 7th, passes the new lint), stand menu `UFOs` -> `Trails`, tweens cancelled on `Destroying`, no unguarded `FindFirstChild`. |
| 369ccc3 pen animals | OK | Every field `Pure.flavor` / `trick` / `flight` adds to (`bob roll pitch swing knee tail tailPh ear wing head headYaw`) is set by `AN.frame` each frame (UfoAnimate.luau:181-186), so no nil arithmetic; the walker step is pcall'd. Flight height capped at 18 studs, no per-frame allocation. |

## For the lead, in order

1. R8-C2 + R8-C4 together: one change in `placeRight` (column left of GO while `E.goBtn` exists) and one in `placeLine` (right edge left of GO). Then a 480x320 run scan.
2. R8-C3: short zone names on a `narrow` bar.
3. R8-C5: two shorter Helper note lines.
4. R8-C1: gate the Trails snap to the first refresh after open.
5. The LOWs when a seat is already in those files.

## Fixes (2026-10-23, UI seat, commit b62c799; CHECK PASS; Studio replay still to do, lock was held)
- C1: UfoTrails snaps the row only on the first draw after the window becomes visible (`snapNext`).
- C2: UfoHud `placeRight` also slides the right column left of `UfoRun.GoButton` when they overlap; re-placed on GO add / remove.
- C3 (adb0e5f, lead change): zone bar shows the first word of each real name on every device (PIP MOSSY SUNNY FROSTY STOMP SPLASHY TUMBLE SUGARPOP ZORB), bar cap 80 -> 96 % width, MinTextSize 14 for 5 letters or fewer, else 9 so the word is never cut. Estimate at 480x320 (UNVERIFIED): tile label about 43 px, so FROSTY / TUMBLE / SPLASHY land near 11-12 px and SUGARPOP near 9 px, under 14.
- C4: UfoClient `placeLine` slides the tutorial line left of GO, or above it when it can't fit beside it.
- C5: UfoHelperUI notes "Brings 1 egg from your best zone!" / "Faster Helper: trips 2x as fast!", 2-line box, 14 px floor, buttons moved down 20.
