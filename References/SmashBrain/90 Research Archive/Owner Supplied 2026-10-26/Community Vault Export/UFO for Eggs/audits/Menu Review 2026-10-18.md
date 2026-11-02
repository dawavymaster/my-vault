> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Menu Review 2026-10-18 (menu seat, partial session)

Window: 1600x900 only. Narrow-window pass NOT done. Studio title "Ufo For Eggs", Play run, captures via local/pwcap.ps1 (PrintWindow, Studio left on screen).
Only 3 menus captured this session; the rest are NOT CAPTURED and need the next session.
Comparison basis: DECISIONS.md (no black frames on tiles/boxes, dark TEXT outlines fine, stud texture, whole numbers), TAE UI images (TAEUI_*, OVH_*, FB_*).

| Menu | Shot | Verdict | Gaps vs TAE / rulings | Fix |
|---|---|---|---|---|
| Shop, Bundles tab | Screenshots\V25_menu_shop.jpg | NEEDS WORK | "PRO Pack" title runs under the Rainbow card; "Cash" card title hidden by the "5X VALUE!!!" badge; "x2 Cash" clipped at the row's right edge. Boosters/Cash tabs not captured. | Give bundle title its own width or shrink the title text; move the 5X badge off the card title; widen the bundle row or set a clear scroll hint. Not edited (UfoShop.luau not owned this session). |
| Index, Normal tab | Screenshots\V25_menu_index.jpg | NEEDS WORK (minor) | Rarity tab column runs off the bottom edge (Cosmic tab cut). Rest reads clean. | Shorten tab spacing or scroll the tab column. Not edited. |
| Wheel | Screenshots\V25_menu_wheel.jpg | NEEDS WORK | Segment labels (x2 Cash, +2 Spins, $30m) cross slice edges and collide with the % rim numbers; "+3 Spins" label is tight above the Spin button. | Move labels inward or shrink them per slice; put % into a fixed row. Not edited (UfoWheel/UfoHud wheel layout). |
| Index, other tabs, Shop Boosters/Cash, Wheel rest | not captured | NOT CAPTURED | - | Next session. |
| HUD tiles + top bar, Thrust, Speed, Fuse, Free Rewards, Daily, Playtime, Growing Eggs, Pets, Update Log, Settings, Rebirth, player list, event bar, offers, tags, hatch, tutorial | not captured | NOT CAPTURED | - | Next session. |

File-side fixes (black frames on boxes/tiles -> warm brown U.STROKE #5C421E; text strokes left alone):
- UfoPetsPanel.luau lines 140, 146, 257, 335: box, head edge, row and track strokes/fills.
- UfoSocial.luau line 97; UfoTrade.luau line 30; UfoIndex.luau lines 189, 231.
- UfoHud.luau lines 356 and 1158 already showed U.STROKE in HEAD; no edit needed there.
- Status: VERIFIED by local/check.ps1 (CHECK PASS) and the Studio install (ok=true). NOT visually verified on those panels (not captured).

## Round 2 (2026-10-18, after coordinator review)
| Menu | Shot | Verdict | Gaps left | Fix done |
|---|---|---|---|---|
| Shop, Bundles (PRO Pack) | Screenshots\V25b_menu_shop_bundles.jpg | NEEDS WORK (improved) | "x2 Cash" still scrolls out of the row (scroll bar visible, no arrows); empty band under the single card (~110 px) | Ribbon moved clear of item titles and rewards; rewards row starts below the ribbon; scrollbar thicker and gold. Empty band not filled. |
| Wheel | Screenshots\V25b_menu_wheel.jpg | FIXED (labels upright); NEEDS WORK (crowding) | "+2 Spins", "x2 Cash" and % sit close to slice edges | Bottom-half labels flipped 180 so $30m, Egg, x2 Cash read upright. |
| Index, Normal | Screenshots\V25b_menu_index.jpg | FIXED | - | Tab tiles 44 px, gap 6: Cosmic tab fully visible. |
| Rebirth | Screenshots\V25b_menu_rebirth.jpg | GOOD | - | none |
| Narrow window pass | - | NOT DONE | Studio window size not changed | Next session. |
| Shop Boosters/Cash, Fuse, Free Rewards, Daily, Playtime, Growing Eggs, Pets, Update Log, Settings, player list, event bar, offers, tags, hatch, tutorial | - | NOT CAPTURED | - | Next session. |
| HUD (captured in the default view) | Screenshots\V25b_menu_*.jpg | GOOD for tiles and bottom-left stats; top bar readable | Not checked against TAE for each tile | Next session. |
Commits: b055e9d (box/tile strokes), 451ee83 (wheel, shop, index).
Local check: FAIL in math / zone_guardian_sim tests caused by another seat's uncommitted UfoConfig.luau edit, not by these UI files.

## Round 3 (2026-10-18, lock seat menu-review-3)
| Menu | Shot | Verdict | Gaps left | Fix |
|---|---|---|---|---|
| Shop, Bundles | Screenshots\V25c_menu_shop_bundles.jpg | FIXED (row fits) / NEEDS WORK (empty band) | Empty band under the single card is still there: the Shop window height is fixed in UfoUIWindow, not per content | Rewards now a 2x2 grid, 150x100 cells, nothing scrolls out. Commit 3400d62. |
| Fuse | Screenshots\V25c_menu_fuse.jpg | GOOD (minor) | Middle slot connector stub touches the slot box | none |
| Free Rewards | - | NOT CAPTURED | Window name "Free Rewards" is not registered (open names: Gifts, Quests, Settings, Daily, UpdateLog, Wheel, Rebirth, Index, Shop, Gift, Social, Online, Mails, Codes, Trade, Inventory, Profile, SpeedUpgrades, ThrustUpgrades, Offline, Landing) | Next session: open "Gifts". |
| Daily | Screenshots\V25c_menu_daily.jpg | NEEDS WORK | Day cards run past the window's right edge; only ~3.5 days visible, horizontal scroll with no arrows | Next session: fit or add arrows. |
| Quests (Playtime is inside this) | Screenshots\V25c_menu_playtime_quests.jpg | GOOD | - | none |
| Settings | Screenshots\V25c_menu_settings.jpg | NEEDS WORK | "Music" label is much bigger than "Sound Effects" and the other rows; list scrolls | Next session: one label size for all sliders. |
| Growing Eggs panel | Screenshots\V25c_menu_growing_eggs_panel.jpg | NEEDS WORK | Header is a plain beige strip with no studded title bar; body is flat grey, no stud texture; the ">" tab sits on the panel edge | Next session. |
| Pets panel | Screenshots\V25c_menu_pets_panel.jpg | NEEDS WORK | "0/5 Active" header crowds the "+1 EQUIP [$1K]" chip against the right edge; body flat grey | Next session. |
| Shop Boosters / Cash | - | NOT CAPTURED | Tabs need a click; the harness only opens windows | Next session (add a tab-select command). |
| Update Log | - | NOT CAPTURED | Name "UpdateLog" registered | Next session. |
| HUD (default view) | Screenshots\V25c_*.jpg | GOOD for tiles and bottom-left stats | Top-left topbar icons cover the in-world "TIME PLAYED" and "LY SPEED" signs at the top | Next session. |
| Player list, event bar, offers, tags, hatch, tutorial | - | NOT CAPTURED | - | Next session. |
| Narrow window pass | - | NOT DONE | Studio window not resized | Next session. |
Local check: FAIL in math / zone_guardian_sim, from the gameplay seat's UfoConfig.luau edit (their fix is in progress).

## Menu review 4 (menu seat, handoff 2026-10-18 10:50)
Commit 1ab8bff (mine): Settings "Music" label fixed size 24 (was TextScaled, filled the row); Studio menu harness:
`ServerStorage.UfoTest:Invoke("menu", "Gifts" | "Shop:Boosters" | "Shop:Cash" | "Daily" | "Close")` sets player attribute UfoMenu, UfoClient opens it (Studio only, UNVERIFIED in Studio yet).
Local check: sfx_lint FAIL from another seat's UfoRun.luau (ZonePass not in C.SFX); not mine.
Studio lock was held by other seats (coder-hud-tutdone 10:48) at handoff; no capture done this session.

| Item | Status |
|---|---|
| 1 Daily day cards past right edge | NOT FIXED: needs capture (V26_menu_daily) before a change |
| 2 Settings Music label | FIXED (1ab8bff), UNVERIFIED in Studio |
| 3 Growing Eggs / Pets headers (plain, crowded "N/M Active") | NOT STARTED: UfoPetsPanel.luau head (PHEAD 62, KHAKI, headL 0.5 width shares with +1 EQUIP). Plan: "N/M Active" moved to a sub-row; header = title + icon + X like windows |
| 4 Shop Bundles empty band under single card | NOT FIXED: Shop window fixed 720x780 (UfoShop.luau line 67). Option: window opt FitContent in UfoUIWindow or stretch card on single-card tab |
| 5 Harness tabs + Gifts | DONE in code (1ab8bff), needs Studio install + one run |
| Captures: Free Rewards, Boosters/Cash, Update Log, player list, event bar, offers, tags, hatch, tutorial, narrow window | NOT CAPTURED |

Next session: take studio.lock (wait for it, do not stop), Install.luau (EDIT), Play, selftest, `UfoTest:Invoke("menu", ...)` per row, `local\pwcap.ps1 -Out "Screenshots\V26_menu_<name>.jpg"`, compare with TAEUI_*/OVH_*, fix items 1,3,4, then rows GOOD/FIXED/NEEDS WORK.

## Menu review 4 - Studio pass (10:49-10:51, lock taken and released, Play stopped, place saved)
Selftest PASS 531 (fresh Play). Harness `UfoTest:Invoke("menu", ...)` VERIFIED: Gifts, Daily, Settings, Shop Boosters, Shop Cash all opened.
| Menu | Shot | Verdict | Notes |
|---|---|---|---|
| Free Rewards (Gifts / Playtime) | Screenshots\V26_menu_gifts.jpg | GOOD | Chunky studded header, icon on red disc, cards fit, row scrolls sideways (4th card cut = scroll hint). |
| Daily | Screenshots\V26_menu_daily.jpg | NEEDS WORK | Cards stay inside the body (no card past the edge in this shot); 4th card cut at the body edge with a tiny scroll thumb. Item 1 not reproduced as "past edge" but the scroll hint is weak; add arrows or a visible bar. |
| Settings | Screenshots\V26_menu_settings.jpg | FIXED | "Music" now the same size as "Sound Effects" (commit 1ab8bff). |
| Shop, Boosters | Screenshots\V26_menu_shop_boosters.jpg | GOOD | Four studded cards, whole-number prices, no black frames. |
| Shop, Cash | Screenshots\V26_menu_shop_cash.jpg | NEEDS WORK | Only "More coming soon!" in a tall empty body (item 4 empty band, Cash tab). Fill or fit height. |
| Growing Eggs / Pets | - | NOT CAPTURED | Item 3 NOT STARTED (UfoPetsPanel.luau head). Needs its own menu call; no harness entry yet for side panels (add "Pets" to menu cmd if U.open covers it). |
| Shop, Bundles band | - | NOT FIXED | Item 4, see handoff. |
| Update Log, player list, event bar, offers, tags, hatch, tutorial, narrow window | - | NOT CAPTURED | Next session. |
Local check: sfx_lint FAIL from another seat (UfoRun.luau ZonePass); not mine.

## Menu review 4 - second pass (10:57-10:59, lock taken and released, saved)
Commits: 217d6d1 (mine): Pets/Growing Eggs header = title only + "N/M Active" / "N growing" row under it (+1 EQUIP moved to that row); Shop Bundles single card stretches to the window bottom (item 4); sideways lists (Daily, Playtime) get gold < > arrows that show only when cut off (item 1).
Harness: "Pets" / "Eggs" added (U.showPetsPanel), uncommitted at the time of the pass.
Studio: selftest PASS 531 (fresh Play).
BLOCKER (not mine): client plug-in Plot fails in Play: "Attempted to call require with invalid argument(s)". Cause: UfoPetWalk.luau (uncommitted, other seat) requires ReplicatedStorage.UfoAnimate, which Install.luau SHARED does not install (UfoAnimate.luau exists in the folder). So the Pets panel and Plot did not build. Pets shot Screenshots\V26_menu_pets.jpg shows no panel (NOT VERIFIED). Owner/coordinator: add UfoAnimate to Install SHARED or revert the require.
Other rows still NOT CAPTURED: Update Log, player list, event bar, offers, tags, hatch, tutorial, narrow window. Shop Cash left for the owner (cash products).
Local check: content suite FAIL "lunge Candy" (another seat's zone work); sfx_lint FAIL earlier (UfoRun ZonePass). Not mine.
