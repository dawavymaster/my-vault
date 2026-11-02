> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 5
seat: integrator (Opus, Studio)
updated: 2026-10-23
---
# Bug Hunt R5 - Integration (+ R3 open items)

Installed 22a7322 + 97606ba (67 files, HttpEnabled off after). check.ps1 CHECK PASS.
**Selftest: first run 795/796.** The one FAIL was the new R5 DE-1 test ("hatched egg lingers 1 s"): the selftest profile's eggs are never drawn (`P.quiet`, UfoPlotServer.luau:881/898), so `m` was always nil. The test now stands in an egg model with a prompt (integrator commit **86e7dd4**, UfoPlotTests only). After that: **PASS 796/796**. At the final HEAD c255bf3 (R6 + R7) it is **PASS 798/798**. The fix code itself was right.

## R5 rows

| row | verdict | how |
|---|---|---|
| R5-DE-1 hatch crack copy | VERIFIED (live) | A client spy on `workspace.ChildAdded` saw one `UfoHatchEgg` (55 parts) per hatch, 4 of 4, each gone after 1.0 s. It was frozen at 0.05 / 0.35 / 0.65 / 0.9 s: the tilt changes (wobble), the part count grows 57 -> 59 (crack pieces), then the copy pops and the pet shows. No `Hatched` egg is left over. Screenshot **V98_hatch_crack.jpg** (4 frozen frames, golden egg). |
| R5-B1 Robux pen vs Cash | VERIFIED (selftest) | The SkipPen / StatStep R5 B1 blocks pass in 796/796 and 798/798. |
| R5-DE-2 auto-sold hatch at the cap | VERIFIED (live) | The live pet cap was set to the current count (5) through a temporary Script in the game VM. With AutoSellCommon on, a Golden egg was placed first and a Normal egg second. The Normal one hatched and was sold (count stayed 5, Cash went up). The Golden one stayed Growing and ready. CLAIM ALL did not stop at the refused egg. With the cap back at 200, the auto-hatch tick hatched the Golden one. The probe Script and attributes were removed. |
| R5-C2 used code clears the box | VERIFIED (live) | Real tap on the Rewards hub box, typed WELCOME + Enter. CODE REDEEMED!, the box went empty, `Codes.WELCOME = true`. Two more Redeem taps sent **0** Redeem acts (server spy: 1 act in total), so there is no fake CodeFailed. |

## R3 open items

| item | verdict | how |
|---|---|---|
| Gamepad first focus never on a Robux button | VERIFIED (code path, live) / pad input UNVERIFIED | MCP can't emulate a gamepad: DPad key input leaves `GetLastInputType` = Keyboard. So a LocalScript in the client VM called the game's own `U.open` + `U.firstButton` for all 24 windows. **0 of 24** first-focus buttons are paid. These windows have paid buttons: Shop 20, ThrustUpgrades 4, SpeedUpgrades 2, Wheel 2, Gifts 1, Helper 1, Offline 1, Rebirth 1. |
| Playtime gift claim | VERIFIED (live) | Real tap on gift 1: `ClaimGift:1` act, card "Claimed", Cash +$3.4K. Gift 4 (an egg) with 10 eggs pending and AutoPlace off: the tap sent no act, the toast said "Egg storage full! Place an egg first." and the card stayed Claim. After `pendclear`, the tap sent `ClaimGift:4` and the egg arrived (HaystackGolem, Uncommon). |
| Own-egg hatch, 2 clients | VERIFIED (simulated) / 2-client Local Server UNVERIFIED | MCP can only start solo Play. On the server I cloned my growing egg as `OwnerUserId = 1` (a neighbour), then did what `dropModel(late)` does (prompts off, `Hatched = true`). My client dropped the neighbour egg at once (the server still had it), my own egg stayed intact, and 0 `UfoHatchEgg` copies appeared. |

## Fresh Play + UI

- Fresh Play (UfoFreshTest TRUE, no harness, 25 s): 0 errors, 0 warnings of ours. The only line is the third-party Atmos plugin's "Requiring asset". VERIFIED. Rechecked at c255bf3: still clean.
- UI scan at c255bf3, lobby, all windows: **480x320** 0 HIGH / 38 MED / 76 LOW. **iPhone 14** 1 HIGH / 21 MED / 76 LOW; the HIGH is the Index goal at 14.0 px, the same floor-rounding row as R2/R3. Screenshot V98_iphone14_hud.jpg (3D black in the capture, HUD correct).
- 480x320 **during an escape** (new, run HUD): 2 HIGH. The ZoneBar "SUGARPOP" label is 7 px and the touch help pill text is 11 px. 2 MED: the GO button overlaps Wheel (-22 px) and Pets (-24 px). See leftovers.

## Leftovers (for the next hunt)
1. 480x320 run HUD: GO overlaps the Wheel / Pets tiles, the "SUGARPOP" zone label is 7 px, and the help pill is 11 px (pk 0.30 at 480 wide).
2. Helper status line "Faster Helper owned: trips are twice as fast!" is cut off at 480x320 (TextFits false, 14 px floor).
3. No ProximityPrompt showed in the MCP Play sessions (PromptShown never fired, no `Prompt` billboard, also at the Hatch Spot), so a real saucer tap could not be replayed. Likely the unfocused Studio window. The owner should tap the saucer once.
4. A gamepad and a 2-client Local Server still need a human.

Saved (SaveStudio "Ufo For Eggs"), not published. Device simulator off, temp R5Scan module / probe Scripts / attributes removed, UfoFreshTest TRUE, lock released.
