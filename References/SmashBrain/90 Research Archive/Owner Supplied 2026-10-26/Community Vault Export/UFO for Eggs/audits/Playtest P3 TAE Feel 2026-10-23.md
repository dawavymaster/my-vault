> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: P3 TAE Feel
date: 2026-10-23
---
# Playtest P3 - TAE feel (frame vs TAE)

Method: Studio Play, fresh profile (tutorial test mode), PrintWindow shots `Screenshots\V100_P3_*.jpg`. Compared to `Reference Images\UFO for Eggs\video\TAEUI_*`, `TAEMOD_*`, `TAECHASE_*`. No code edited.
Limits (UNVERIFIED items marked): Studio restarted twice during the turn (first at 21:06, lost session); lock was taken over at 00:13 so the turn ended early. Not played: guardian catch, return carry, Settings window, iPhone 14 size, sounds (shots only, no audio heard), pet walk animations.
Phone size: no device emulator reachable; used a resized Studio window (viewport 680x305, V100_P3_16..22). 480x320 and iPhone 14 not run.

## Dislikes, ranked
| # | Area | What feels off vs TAE | Evidence | Likely file |
|---|---|---|---|---|
| 1 | Launch/escape timing | After Space/click on meter, flight shows "Rare Egg 0.96x / 250 m", then the avatar is back at the pad 2-3 s later with the Launch button showing and no result/rating/"too slow" feedback. TAE runs 20-40 s with count-up 1x to 37x, gold ring, wave reveal. Escape/chase barely exists in play; tutorial run also finishes in about 3 s. | V100_P3_31..33, 05 | UfoRun*, UfoSim |
| 2 | Hatch | Hold E hatches fast and ends as text only: banner "COMMON! Wobblechick / You hatched a Wobblechick!" (name twice), then a second toast "NEW! added to Index". Egg vanishes, no burst, no pet pop in view, camera never frames the pen. TAE: big egg shake, burst, pets jump. | V100_P3_08, 14, 15 | UfoPlot client, UfoReveal |
| 3 | Camera | Low and close (4.8 up, 13 back, FOV 70). Fence rails fill the screen at the pen (egg half off-screen right), wall fills screen at the UFO pad. TAE camera is higher, shows the pen and lane. | V100_P3_01, 06, 12, 23 | camera script (UfoClient) |
| 4 | Text style "looks AI" | Rainbow gradient Launch! button (red-orange-yellow-green-cyan) is loud and reads AI. Mixed fonts: cartoon outline on stats, small default font on tutorial toast and hotbar tags. TAE buttons are flat, one colour, thick dark outline. | V100_P3_02, 28 | UfoHud / UfoUI |
| 5 | Overlaps / clipping | World billboard "Speed Upgrade" draws over the top-bar icons (gear, calendar) at the pad. "OUR UFO" label half hidden by the Speed Upgrade sign. "TUTORIAL TEST MODE" label overlaps the hotbar tag. Hotbar item is a tiny 40 px tag; TAE hotbar slots are about 60 px with icon. Distance "250 m" sits on the hotbar tag. | V100_P3_02, 03, 05, 27, 31 | UfoStands billboards, UfoHud hotbar |
| 6 | Tutorial text redundancy | "HOLD W" with arrow plus "Hold W to RUN!" plus "Gate in 190 m" stacked in the centre. Dim overlay makes the screen dark and muddy at launch. | V100_P3_02, 04 | UfoTutorial |
| 7 | Small phone-size menus | At 680x305: Shop cards overlap text ("Server Luck" over "Lasts 15 mins"), Index shows one row of cards and the tab column covers the window edge, Rebirth hides its buy button, Upgrades fills the screen and the list re-orders after buying (OWNED row jumps below). Hotbar tag and tutorial label sit over every window. | V100_P3_17..22 | UfoUIWindow, UfoShop, UfoIndex |
| 8 | Progress feel | One $80 buy jumps Speed 0 to 12 (TAE: +1 per tap with a "+1 Speed Upgraded!" pop). Next item "+44 Speed $3.5K" is a big jump. No floating pop text, no sound cue seen. Walk 22.4 (1.4x) feels fine on the flat hub; lane dashes slide fast, OK. | V100_P3_18 | UfoConfig tuning, UfoWalkServer |

## What matches TAE (keep)
- Left 2x2 Shop/Index/Rebirth/Claim and right Eggs/Pets/Spin column match TAE HUD (V100_P3_23 vs TAEUI_01).
- Right-side vertical meter with "Click to Launch!" matches TAE "Tap to Throw!" (V100_P3_23 vs TAEUI_16).
- Zone bar, "Luck x2.8", "Rare Egg 0.96x" count-up label match TAE chase (V100_P3_31).
- Rebirth Before/After window matches TAEUI_09 (V100_P3_21).
- Stats Speed/Thrust/Money with big outlined text read well.

## Not verified
- Guardian catch, "too slow" result, carry home, rebirth buy, Settings, daily window, sounds, pet animations, iPhone 14 and 480x320.
- Whether the quick return after launch is a failed timing (console showed LogProgressionFailEvent twice) or a bug. Needs a clean run with a green stop.

## Screenshots (V100_P3_*)
01 join, 02 pad + Launch, 03 meter, 04 teal lane, 05 hold W, 06 place egg, 07/08 first hatch, 10 chase, 11-15 hatch hold + burst, 16 small window HUD, 17 upgrades small, 18 after buy small, 19 shop small, 20 index small, 21 rebirth small, 22 hub small, 23 board meter full size, 24-29 tap/launch/back at pad, 30 meter start, 31-33 flight and early return, 34 second run flight.
