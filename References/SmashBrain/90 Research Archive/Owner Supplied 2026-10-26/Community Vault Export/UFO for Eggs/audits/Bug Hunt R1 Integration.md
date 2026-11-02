> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 1
seat: integrator (Opus, Studio)
updated: 2026-10-23
---
# Bug Hunt R1 - Integration

HEAD installed: e2b1894 (G3 follow-up) + integrator commits f238072, 05ab431. Install.luau 67 files, HttpEnabled off after. check.ps1 CHECK PASS (now includes removed_windows_lint).
**Selftest: PASS 755/755** (Studio Play). Before the integrator fix: 1 FAILED of 755. The cause was the stale D1 fill check in UfoPlotTests:272. It still expected token/taken-slot growing eggs to go back to pending, but D1 keeps them growing. The check now follows the D1 contract.

## Fixed rows replayed (fresh Play, fresh test profile `_StudioFresh`, tutdone)

| row | verdict | how |
|---|---|---|
| A1 cabin avatar run 2 | VERIFIED | 2 runs in a row (tp:pad + board + escape); `CabinAvatar` present in Launching / Extracting / Escaping on run 2 |
| A2 timing early on raw elapsed | VERIFIED (selftest) | Studio selftest "StopTiming 0.16 s + max ping comp = ok, not early" PASS; ping can't be forced live |
| A3 tutorial shield on Escapes 0 | VERIFIED (selftest) | "shield while Escapes 0 (Launches 2 keeps it...)" PASS |
| B1 same-server rejoin save | VERIFIED (Lune) | run_tests B1 control + fix checks PASS; live replay needs a DataStore error (not possible in Studio) |
| B2 paid eggs skip the cap | VERIFIED (selftest) | "B2: ..." + event egg refund-at-cap (e2b1894) PASS |
| C1 place click no Sell prompt | VERIFIED | real mouse: Place Egg button click -> ghost on; click 20 px from own pet -> egg placed (server record at that spot), no window open (no SellOne). Touch path not replayed |
| C2 Index CLAIM ALL inside | VERIFIED | UI scan 480x320 + iPhone 14: no Index off-screen / outside-safe finding |
| D1 token growing egg survives rejoin | VERIFIED (selftest) | "D1: ... stays growing after a rejoin", "D1: taken slot gets a fresh token" PASS |
| D2 Active not trimmed before pass checks | VERIFIED (selftest) | 2 D2 checks PASS |
| D3 client SizeX in income | VERIFIED (live + code) | Pets panel $/s = server M.income for 9 live pets; PetsPanel:20 / Fuse:95 pass SizeX (no sized pet live) |
| D4 ActiveCost / ActiveNext | VERIFIED (selftest) | "D4: view ActiveCost..." PASS; client reads U.S.ActiveNext (code) |
| D5 ThrustGainMult | VERIFIED (selftest) | "D5: view ThrustGainMult..." PASS; card reads it (code) |
| D6 offline credit after pass checks | VERIFIED (selftest) | 2 D6 checks PASS |
| E2 invite LaunchData friend check | VERIFIED (selftest) | "Social: LaunchData invite from a non-friend outside the server is ignored" PASS |
| E6 helper Seen moves | VERIFIED (selftest) | "helper: second offline credit pays 0" PASS |
| R1-S1 Wheel Spin real click | VERIFIED | user_mouse_input click at the Spin! (1) centre: InputBegan at (593,454), wheel Rotation 0 -> 2051 (spin played) |

FAILED: none.

## Integrator fixes
- f238072: UfoClient fitStick keeps the stick zone right of every visible Money "+" (GemsPlus and InvitePlus); check.ps1 runs `removed_windows_lint.luau`; D1 fill selftest updated.
- 05ab431: a fresh-Play console error, "Exponential deferred event growth ... ScrollBarThicknessChanged ... UfoClient.Index:187". UfoIndex forced ScrollBarThickness 0 while UfoUIWindow needScroll set it to 8, and each change resized the window, so they ping-ponged. Fix: the list attribute `NoScrollBar` is honoured by needScroll; the fight connection is gone.

## Console-clean fresh Play
After 05ab431: tutorial launch -> escape -> deliver, then Shop / Index x2 / Wheel / Rebirth / Settings / Daily / Social opened. Client 0 errors, 0 warnings. Server 0 errors, 1 warning `[Analytics] throttled ...` (the per-user analytics cap, hit by the harness's fast window opens; by design). VERIFIED.

## UI check (same layout, scaled only)
| device | HIGH | notes |
|---|---|---|
| iPhone SE 480x320 (viewport 480x300) | **0** | thumbstick zone [74,133 80x185] clear of InvitePlus / Main (was 1 HIGH). Smallest text 14.0 px (G6's U.MINPX floor: UITextSizeConstraint MinTextSize on TextScaled labels, TextSize / UIScale chain on plain ones, one layout). ~50 MED (14-18 px text, Daily/Thrust arrows overlap, Wheel odds overlap) |
| iPhone 14 (750x390) | 0 real | 2 flagged "14.0 px" (Feedback "0/200", UpdateLog dates) are float rounding: TextSize 20 x 0.7 = 13.9999, TextBounds 14.000. 34 MED |
Text >= 14 px at 480x320 was already met by G6 (fbbd9c9) with UITextSizeConstraint MinTextSize in the same layout; no new per-device code. Shots: `Screenshots\V98_480x320_hud.jpg`, `Screenshots\V98_iphone14_hud.jpg`.

## Leftovers
- C1 touch path (TouchTapInWorld) not replayed.
- B1 live replay is impossible without a DataStore failure (Lune only).
- MED backlog at 480x320 / iPhone 14: Daily/ThrustUpgrades arrows overlap list buttons, Rebirth stat labels overlap, Wheel odds overlap, Index tabs 42 px tall, SellPets rows 40 px.
- Studio screen_capture shows the 3D world black (HUD only); not investigated.

Saved (SaveStudio "Ufo For Eggs"), not published. UfoFreshTest TRUE. Lock released.
