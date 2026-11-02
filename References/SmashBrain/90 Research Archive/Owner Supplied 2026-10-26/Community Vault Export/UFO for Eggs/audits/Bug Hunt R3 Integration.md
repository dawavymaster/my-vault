> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 3
seat: integrator (Opus, Studio)
updated: 2026-10-23
---
# Bug Hunt R3 - Integration (+ R4 client groups 3 and 4)

HEAD installed: 1865442 / 07a1373 / adcdb10, then again with **0b82da5** (R4 server). Install.luau OK (67 files), HttpEnabled off after. check.ps1 CHECK PASS.
**Selftest: PASS 787/787** on R3 HEAD, **PASS 792/792** with 0b82da5 (+5 R4 tests). R4 tests were not reverted to watch them fail: the fix and its tests are one commit in server-seat files (UNVERIFIED fail-before).
Integrator commit: **ed2ada5** (UfoHud, UfoPlot, UfoSocial, UfoUI, UfoUIWindow).

## R3 rows replayed

| row | verdict | how |
|---|---|---|
| R3-D1 hatch feed (kept rare pet) | VERIFIED (live) | AutoSellCommon on. Golden Wobblechick: "You hatched a Golden Wobblechick! (x3 cash)", kept in pen. Normal one: "... Auto-sold!" + "Sold 1 pet for $24!". |
| R3-D2 hatch copy only own egg | VERIFIED (code) / live UNVERIFIED | UfoHatch:490 matches `OwnerUserId`. A decoy model (same egg id, OwnerUserId 1, listed first) did not get copied, but no `UfoHatchEgg` copy appeared for a normal hatch either (only `UfoHatchBurst`), so the live test proves nothing. See leftover 1. |
| C3-1 window re-fit after PC resize | VERIFIED (live) | Shop open at 1186x642 Fit 0.81 -> window shrunk to 586x342 Fit 0.70 -> back to 1186x642 Fit 0.81 (same as a fresh fit). Studio window resized with MoveWindow, then restored. |
| C3-2 Wheel re-fit | VERIFIED (live) | Wheel open at 1186x642, resized to 480x320: wheel + Spin row (y226-270) fully on screen, same place as a fresh 480x320 open (y233). V3_wheel_480x320_after_resize.jpg |
| C3-3 gamepad focus not on Robux | VERIFIED (attrs) / pad focus UNVERIFIED | Playtime "Skip All" now has `Paid` (fixed here, UfoHud). Offline Robux button carries the Robux icon (`isPaid` icon check). A gamepad can't be emulated through MCP. |
| C3-8 Offline window not lost | FAILED -> FIXED ed2ada5 -> VERIFIED | Open Shop over "Hey!", close it: Hey! did not come back in 23 s (closing pushes no State). Added a 1 s poll in UfoPlot. After: back in 0.7 s. |
| C3-9 Wheel only in Lobby | VERIFIED (live) | During a run (Extracting), server fired Fx "Wheel": window stayed closed. |
| R3-A1 chase cam near wall | VERIFIED (partial, live) | Outer-lane escape (x -70), 98 camera samples: no wall part between camera and focus. Orbit-outward not replayed (scripted cam). |
| R3-A-pad pad UFO collision | VERIFIED (live) | While Flying: `Runtime.UFOs.UFO_<id>` 8 parts, CanCollide/CanQuery/CanTouch all 0. |

## R4 client rows (groups 3 and 4, lead order)

| row | verdict | how |
|---|---|---|
| R4-DE-1 Hey! stale reopen | FIXED ed2ada5 -> VERIFIED (live, iPhone 14) | Real tap on Claim: Hey! stayed closed for 30/30 samples over 3 s. `collectOffline` zeroes `U.S.OfflineCash` locally. |
| R4-C1 dim tap closes Hey! | FIXED ed2ada5 -> VERIFIED (partial) | Decision: a tap outside never closes a no-X window (same as B/Back). Dim handler returns for `U.NOCLOSE`. Live tap on a HUD spot: Hey! open 40/40 samples (the dim was not drawn for Offline in that state). |
| R4-DE-2 Daily/Gift claim at full storage | FIXED ed2ada5 -> VERIFIED (Daily, live 1080p) | 10 pending, AutoPlace off, real tap on Daily day 1 Claim: one toast "Egg storage full! Place an egg first.", no "CLAIMED!", card still Claim, server Daily.Day 0. Gift path uses the same `U.eggRefused` (code; 10-min gift not reached). |
| R4-DE-3 code text kept | FIXED ed2ada5 -> VERIFIED (live) | 10 pending, typed RELEASE + Enter: toast, box still "RELEASE", Codes.RELEASE nil. Cleared storage, Enter again: Codes.RELEASE true. |

## UI check (one layout, scaled only)

| device | HIGH | MED | LOW | notes |
|---|---|---|---|---|
| 480x320 (vp 480x300) | 0 | 53 | 85 | V3_480x320_hud.jpg |
| iPhone 14 (vp 750x390) | 1* | 35 | 80 | *Index goal 14.0 px = the floor (float rounding, same as R2). V3_iphone14_hud.jpg |
| 1080p | 0 | 2 | 57 | V3_1080p_hud.jpg |
Same HUD layout on all three, only scaled.

## Fresh Play (console)
UfoFreshTest TRUE, no harness, no emulation, 20 s: 0 errors, 0 warnings of ours (only the third-party Atmos plugin "Requiring asset" line). VERIFIED.

## Leftovers
1. **New (PLAUSIBLE, for the next hunt):** no hatch crack copy (`UfoHatchEgg`) appeared on any hatch in Studio; only the burst. Likely the server's `P.dropModel` (right after the Hatch Fx) removes the egg model before the client handler runs `makeCopy`. Not fixed (UfoPlotServer is the server seat's file).
2. Gamepad first focus and the 2-player hatch check need a real pad / 2 clients.
3. The Studio account owns Auto Place: harness egg fills drain ~1 per 1.5 s unless Settings AutoPlace = false.

Saved (SaveStudio "Ufo For Eggs"), not published. Temp scan LocalScript and attributes removed, device simulator stopped, lock released.
