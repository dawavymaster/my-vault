> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 2
seat: integrator (Opus, Studio)
updated: 2026-10-23
---
# Bug Hunt R2 - Integration

HEAD installed: 4aa1534 (with 424bd8e). Install.luau OK, HttpEnabled off after; installed sources byte-match the repo. check.ps1 CHECK PASS.
**Selftest: PASS 763/763** (was 755). Stale tests: none. The server warnings are the intended negative-path checks.
Integrator commit: **d62659d** (UfoIndex, see C2-1).

## Fixed rows replayed

| row | verdict | how |
|---|---|---|
| R2-E1 bundle (server) | VERIFIED (selftest) | "bundle: offered with none owned (R2-E1)" + rest-price checks PASS |
| R2-E1 bundle card (client) | VERIFIED (live, 1080p) | Forced `PassBundle.Id = 1` in the installed config, with `F.passOff` so the Studio account's real passes didn't count. With none owned, the card shows "Pass Bundle, ~~447 R$~~, 349, BUNDLE DEAL". After the test verb `pass:Coins2x`, the card is gone and Coins2x shows OWNED. With the account's real passes (all owned), the card is hidden too. Reverted by reinstall (Id 0 confirmed). |
| R2-B1 passes at join | VERIFIED (selftest) | 3 "R2-B1" checks PASS (late pass re-equips, after the 60 s fallback, hand-unequipped pet stays off) |
| R2-D4 paid egg pre-prompt | VERIFIED (selftest) | "D4: a full egg storage does not block the paid Starter egg prompt" + "Event Egg still refused" PASS |
| R2-E4 removed claims | VERIFIED (selftest) | "rewards: R2-E4 ClaimQuest/ClaimQuestBonus refused" + "Social: R2-E4 ClaimOnline/ClaimMail refused" PASS |
| R2-D1 outer-lane soft wall | VERIFIED (live) | Plot 1 (lane x -70), real Launch tap + Space (PERFECT) + held W. `landX -70` (no inward clamp). The UFO held x -70.0 for the whole flight home (8 samples, z -419 to -86). Escaped and the egg was placed. |
| R2-E6 weekly text | VERIFIED (live) | Forced `WeeklySkin.Id = 1`. The card reads "Ends in 2d 0h / Back every 6 weeks" (V99_1080_shop_weekly_money). Reverted. |
| R2-E2 notify cap | VERIFIED (code) / live UNVERIFIED | The loop is capped at 5 fails with backoff and no NotifyShown. An ENS error can't be forced in Studio. |
| C2-4 Daily taps | VERIFIED (live) | Daily open, 4 State pushes (`coins`): 34/34 buttons and 33/33 cards are the same instances. The first push after opening rebuilds once, by design (the signature resets on open). Gifts not replayed. |
| C2-5 Money + tag | VERIFIED (live, 3 devices) | "Money: $X" kept, the "+$N/s" tag sits under it. PC 1186 / 480x320 / iPhone 14 / 1080p (V99_money_tag_pc, V99_480x320_hud, V99_iphone14_hud). |
| C2-1 Index goal line | **FAILED -> FIXED d62659d -> VERIFIED** | At 480x320 the wrapped line fit only line 1: the 14 px floor made the text bigger than its 21 px box, so "+25% Cash Boost!" was clipped (V99_480x320_index_before). Fix: while CLAIM ALL shows, the goal line uses the short form "Collect 25 Normal: +25% Cash!" (short forms for "Claim +X% Cash Boost!" and "+X% Cash Boost active!" too). The rule depends on game state, not the device, so every device gets the same layout. Measured: 480x320 goal 124-336 vs CLAIM 342 (fits), iPhone 14 246-481 vs 489, 1080p 712-1166 vs 1179 (V99_480x320_index_after, V99_iphone14_index_after). |

## UI check (one layout, scaled only)

| device | HIGH | notes |
|---|---|---|
| iPhone SE 480x320 (vp 480x300) | 0 | 48 MED. Stats box [12-188] vs the idle stick ring [203-277]: clear by 15 px. |
| iPhone 14 (vp 750x390) | 0 real | 4 flagged: 3 are 14.0 px float rounding (Feedback 0/200, UpdateLog dates, Index goal 16 x 0.875). The tutorial objective at "10 px" was mid-tween; it measures 14 px settled. Stats box [12-188] vs the ring [211-285]: clear by 23 px. |
| 1080p | 0 | 3 MED |

Thumbstick note: the visible stick clears the stats box on every phone. The invisible move area (DynamicThumbstickFrame, set by UfoClient fitStick) still overlaps the stats labels: [74-154] at 480x320, [82-289] at iPhone 14. Those are labels, not buttons, so a touch there just starts the stick. Leftover row, in case the owner reads "clear" as the touch area too.

## Fresh Play (console)
UfoFreshTest TRUE, fresh profile, no device emulation. Walked to Pad1, real Launch click, Space (PERFECT), held W home on the outer lane, walked to Hatch Spot, Place Egg click, then Place Here click (egg claimed). Client: 0 errors, 0 warnings. Server: 0 errors, 1 warning `[Analytics] throttled` (by design, as in R1). VERIFIED.

## Leftovers
- MED: at 480x320 the tutorial objective bubble ("Upgrade your Thrust!") covers the Thrust/Money rows (scan: Text overlaps text). It goes away after the tutorial.
- The stick move area overlaps the stats labels (above).
- E2 can't be replayed live; Gifts redraw (C2-4) not replayed.
- Studio kept going back to minimized during the turn (screenshots black until restored with ShowWindow 4). Emulated-device shots render the world black (known from R1).

Saved (SaveStudio "Ufo For Eggs"), not published. Test patches reverted by reinstall (PassBundle/WeeklySkin Id 0, Vis verbs gone, scan module removed). Lock released.
