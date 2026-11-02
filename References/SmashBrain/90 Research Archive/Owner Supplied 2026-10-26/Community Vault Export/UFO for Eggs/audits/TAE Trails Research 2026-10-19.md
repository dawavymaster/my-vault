> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TAE Trails Research 2026-10-19

Read-only research for DECISIONS 2026-10-19 "speed + UFOs like trails" (owner: each owned UFO gives a small boost, boosts add up). Question: how do trails work in Throw an Egg (TAE)?

## Per trail (TAE, "[shark] Throw An Egg!", place 90796158856427)

All TAE trails give ONE stat: **+% Walk Speed** (the run-back speed). No cash, no power, no luck effect seen on any card.

| Trail | Boost | Price (cash) | Source | Conf |
|---|---|---|---|---|
| Blue | +5% Walk Speed | $2.5k | Throw an Egg 1to1 Reference.md (video frames) | med |
| Mint | +8% Walk Speed | $12k | TAEUI_13_trails_shop.jpg (MBT 4:04), seen on card | high |
| Sunset | +12% Walk Speed | $60k | 6BC_0352_window_trails.jpg card; price from 1to1 Reference | high (boost) / med (price) |
| Violet | +17% Walk Speed | $300k | UJI_0462_trails_violet.jpg card | high |
| Crimson | +23% Walk Speed | $1.5M | 1to1 Reference | med |
| Emerald | +30% Walk Speed (marked "?") | ~$7.5M (x5 rule) | 1to1 Reference | low |
| Gold | +40% Walk Speed | unknown | Throw an Egg References.md (6BC storyboard sheet 08) | med |

- Price ladder: ~x5 per step; boost ladder +5 / +8 / +12 / +17 / +23 / +30 / (+40).
- Robux price per trail: unknown (no R$ button seen on the trail cards in our frames).
- Formula seen in the 1to1 notes: walk speed ~= (24 + 2 x speed level) x (1 + trail %). Example 6BC_0352: Speed 98 with Sunset equipped. Conf med (fitted from frames).
- Web: no wiki, fandom (fandom API returned 402) or guide for TAE trails exists; searches only return Steal an Egg / Break and Steal an Egg pages. Conf for web data on TAE: unknown.

## Stacking

**Only the equipped trail counts, not all owned.** Conf **med-high**.
- Evidence: each card shows a single green "EQUIPPED" state (6BC_0352, UJI_0462); buying a trail auto-equips it and the toast says "Purchased Sunset Trail!" (UJI_0462). The trail is drawn on the character, one at a time. The formula above uses one trail %.
- Same pattern in the sister game Steal An Egg: "only one trail equipped", trail multiplies treadmill gain only (Steal An Egg Research.md [WIKI]; allthings.how trails guide: shop button flips to "Unequip"; guide never mentions stacking). Conf high for SAE.
- No frame shows two owned trails both with EQUIPPED, and no frame shows an "EQUIP" button on an owned-but-not-equipped trail, so "unequipped owned trails give nothing" is inferred, not seen.

## Related (Steal An Egg family, for contrast)

SAE trails are x multipliers on treadmill gain, one equipped: Gray x1.5 $100, Green x2 $5k, Blue x2.5 $75k, Purple x3 $1.5M, Golden x3.5 $30M, Red x4 $750M, Galaxy x5, Secret x7, Eternal x10, Divine x14 (allthings.how; also PROG_12 frame). That model is what our current UFO tiers copy (x1.5 .. x6 on Thrust + Flight gain, equipped tier only).

## Recommended model for UFO for Eggs (owner: stack, small)

The owner's rule differs from TAE on purpose: every OWNED UFO adds a small bonus, and the bonuses add up.

- **+5% per owned bought UFO, additive**, on walk speed / run-back (the TAE trail stat; owner also wants Speed to raise walk speed).
  - 1 UFO = **+5%**, 3 UFOs = **+15%**, 5 UFOs (all buyable today) = **+25%**.
  - Starter Tin/Alien Saucer gives 0 (it is free). With a future tier 7 the total would be +30%.
- Why 5%: TAE's single best mid-game trail is +23..+30%; with stacking, owning all 5 lands at +25%, the same feel as TAE's late trail, never more. Each buy is a visible step like TAE's first trail (+5%).
- Keep this SEPARATE from the existing tier Mult (x1.5 .. x6 on Thrust/Flight gain in C.UFO_TIERS / TUNING 7.9b) so economy_sim pacing does not move. If the owner wants the tier Mult itself to stack instead, that is a big economy change (sum of mults) and needs a re-tune; not recommended.
- Formula: walkSpeed = base(speed level) x (1 + 0.05 x ownedBoughtUfos). Show on each UFO card "+5% Walk Speed" and a total line "All UFOs: +15%".

## Sources
- Vault: Throw an Egg 1to1 Reference.md (lines 102, 163-164); Throw an Egg References.md (line 33); UFO for Eggs/references/Throw-an-Egg-UI.md (lines 28, 90, 145); references/Full-Game-Progression.md (1.5); Steal An Egg Research.md (line 47); DECISIONS.md 2026-10-19; TUNING.md 7.9b.
- Frames: Reference Images/Throw an Egg/hd/6BC_0352_window_trails.jpg, UJI_0462_trails_violet.jpg; Reference Images/UFO for Eggs/video/TAEUI_13_trails_shop.jpg.
- Web: https://allthings.how/steal-an-egg-trails-every-speed-multiplier-and-price/ (SAE only); searches for TAE trails found no TAE page.
