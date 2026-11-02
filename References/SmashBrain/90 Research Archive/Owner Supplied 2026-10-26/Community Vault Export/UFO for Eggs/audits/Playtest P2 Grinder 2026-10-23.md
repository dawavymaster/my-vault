> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: P2 Grinder (12-year-old who has played TAE for weeks; edits no code)
date: 2026-10-23
screens: .tools\UFOForEggs\Screenshots\V100_P2_*.jpg
---
# Playtest P2 Grinder 2026-10-23

Read first: TAE Core Loop Balance, Genre Retention Research, Revenue Scan (all 2026-10 vault notes).
Setup: Studio Play, fresh profile (UfoFreshTest TRUE). Jumped to about hour-1 with UfoTest verbs `tutdone`, `money:20000`, `thrust:6000`, `reachzone:Desert`. Then played through the UI: Shop, Thrust and Speed stands, 3 launches, rebirth, wheel, Index, Trails, Daily, Playtime, Online, Social, Settings. Console clean (only my own typo errors). Saved, not published, lock released.

Labels: VERIFIED = read live in this session (UI text dump or profile read). UNVERIFIED = suspected.

Caveats (so the numbers are honest):
- Studio shows every pass as OWNED. My income (+$5.7K/s, then +$8.6K/s) includes 2x Cash, VIP x1.5, a 15 min x2 Cash chip and Ruby Night, so a free player earns about 1/3 or less. Walls below are best case.
- `thrust:6000` sets Thrust directly, so the stand still said "Next $15". That is a harness artifact, not a bug.
- 3 launches by keyboard W: 1 egg home (Common Wobblechick, Desert), 2 caught. Too few to judge catch rate. UNVERIFIED as a design issue.
- I fired Act "Rebirth" and "Spin" directly (same remote the buttons use); mouse clicks by screen coordinate did not land.

## Dislikes, ranked

| # | Dislike | Evidence | Sev | Likely file |
|---|---|---|---|---|
| 1 | **Price wall after Thrust L7.** L7 is $1.5M (about 3 min), L8 $67M, L9 $800M, L10 $9B. At my best-case $8.7K/s L8 is 2.1 h, free-player about 6 h. Speed L4 $2.5M, L5 $100M, L6 $3B. The shop's own "Cash Crate $62.5M, 120 min of Cash" shows the wall is sized to sell cash packs. A grinder sees "pay or wait half a day". | Config Costs ladder; Cash tab text; $8.6K/s HUD | HIGH | UfoConfig.luau (UPGRADES Costs) |
| 2 | **Low rarities are worthless mid-game.** Pets panel: Acorn Squeak (Common) $2/s, Beamling (Rare) $8/s, Aurora Owl (Legendary) $1.9K/s. A Common egg is 0.1% of my income and a Desert run gives Common 52% / Uncommon 33%. So most runs feel like nothing. Legendary egg hatches in 15 min, Mythic 30, Secret 60. | VERIFIED (Sell Pets list, C.HATCH.SECONDS); Desert egg Common (V100_P2_08) | HIGH | UfoConfig.luau (animal income, zone odds) |
| 3 | **Rebirth feels cheap and small.** Gate is Thrust 1360 and I had 40,200, so it was available at once. Reward: Cash x1.5, Thrust x1.25. After it I re-bought the L1-L6 ladder in about 20 s and Thrust was 42,750 (was 40,200). No "wow", no new thing unlocked, and the Skip R$117 button shows even when the rebirth is free. | VERIFIED (V100_P2_09; profile before and after) | MED | UfoRebirth.luau, UfoConfig REBIRTH |
| 4 | **Cash prizes on the wheel read as millions.** Slices say "$ 5m / $ 15m / $ 30m". A kid reads $5 million; it is 5 minutes of cash (I got $2.6M). 26% of spins are the smallest slice, 2% UFO. One free spin per 24 h. +3 Spins R$18, MEGA +9 Spins R$81 sit on top of the Launch button. | VERIFIED (V100_P2_11, _12) | MED | UfoWheel.luau |
| 5 | **Nothing to chase besides the Index.** Index is all "???" silhouettes, no hint where each animal comes from, and read 0/25 although my profile had 3 Index entries (UNVERIFIED, may be test animals). Trails are only "+5% to +40% Walk Speed" bought with cash up to $500M, no looks to want. No rotating shop item. The limited Glacier Mammoth (Eggs 1/20) is the only chase and it is hidden in the Social window. | VERIFIED (Index, Trails, Social dumps) | MED | UfoIndex.luau, UfoTrails.luau, UfoSocial.luau |
| 6 | **Chores TAE does not have, sold back as passes.** Eggs never hatch on their own: hold E 1.5 s per egg, tap the pen to place each one. Auto Place (R$99) and Fast Hatch (R$199) exist to remove it. Pen capacity last step is $2B for slots 12 to 14. | Config C.HATCH, PenCapacity Costs, Passes list | MED | UfoPlotServer.luau, UfoConfig |
| 7 | **No "one more run" hook after a catch.** I lost 2 of 3 runs (Fails 2) and nothing showed what I lost or how close I was; the egg count badge and Launch button just reset. TAE's chase moments (luck rings, x9 luck) are missing: here Luck is a flat "x2.0" label all flight. | V100_P2_16, V100_P2_15 | MED | UfoRunPhases.luau, UfoHud.luau |
| 8 | **Windows cover Launch and the HUD.** Rebirth window and Wheel buy buttons sit on the Launch! button; Index window overlaps it too. A grinder who spams Launch mis-taps. Offer chips (Starter Pack R$45, Pro Pack) swap constantly on the right and one covers the Ruby Night timer. | V100_P2_09, _11, _14, _02 | LOW | UfoUIWindow.luau, UfoHud.luau |

Smaller notes:
- Shop first tab is Server Luck R$33 (x2 for 15 min, "Rarer eggs for all!"), the first paid thing a grinder meets, before any chase item. Cash Pack "FIRST BUY +50%" tag is honest and good.
- Good: Online and playtime gifts scale with income, Daily is 31 days with a UFO skin on day 7, Index set bonus (+25% cash for 25), Limited Mammoth is free.
- Not tested: Trade, Helper trips over time, offline banner, Gift tab, a 2nd rebirth, events other than Ruby Night.

## Screenshots (Screenshots\V100_P2_*.jpg)
01 start state, 02 Shop Exclusives, 03 Thrust stand, 04 UFO and Launch, 05 meter, 06 flight in Desert, 07 stuck-looking flight (no W), 08 home with Common egg, 09 Rebirth window, 11 Wheel, 12 spin result, 14 Index, 15 Frozen flight, 16 back at pad.
