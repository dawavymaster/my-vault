> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
date: 2026-10-22
area: pets, index, rebirth, pen/hatch loop after hour 1
tags: [ufo-for-eggs, tae-copy-audit]
---
# TAE Copy Audit 2026-10-22 - Pets + Index + Rebirth (read-only)

Sources: `Throw an Egg 1to1 Reference.md` (lines 151-167), `references/Throw-an-Egg-UI.md` (Rebirth, Index, Pets, Settings rows), frame `RTP_0450_hatch_feed_variants.jpg` (viewed: "You hatched a Toxic Kitsune! (x15 cash)"), DECISIONS.md, UfoConfig / UfoRebirth(+Server) / UfoPlot(+Server) / UfoPetsPanel / UfoFuse(+Server) / UfoIndex. No sims run (no `lune` on this machine), so every balance number is ASSUMED until `economy_sim` / `pacing_sim` run.
Labels: VERIFIED = frame or code read this session. ASSUMED = inference. UNKNOWN = not seen.

## 0. Verdict
Structure is already a close copy: Pets panel ("N/M Active", "+2 EQUIP [$X]", Equip Best, Unequip, Sell Pets), auto-sell that keeps mutated and Giant+ (UfoPlotServer.luau:1345), Index by mutation with "Collect 25 ... +25%" and CLAIM ALL, Rebirth window (Before/After boxes, progress bar, Skip R$), Fuse 0/3 window, Sell window with sort + Select All. The gaps are numbers and copy lines, mostly after hour 1.

## 1. Rulings respected (not rows)
- Our 90 species, not TAE's (2026-10-18). Golden = rare roll (2026-10-18). Thrust name kept. First rebirth at 7-10 min and Index 100% at about 50 h kept (2026-10-18).
- Skip Rebirth ladder R$129 to R$3999 is owner-approved (DECISIONS 2026-10-17, products batch 2), even though TAE's Skip is R$55-160 (UJI_0252, RTP_0540). Not a row.
- Rebirth keeps Pets, Pen, Index, UFOs and resets Cash + Thrust: same shape as TAE (keeps pets, resets money and strength).
- Index first-claim Thrust (our Index also pays Thrust) is a Steal An Egg idea, kept.

## 2. Ranked rows

| # | Reference does | We do | Fix | file:line | Fits? | Confidence + source |
|---|---|---|---|---|---|---|
| 1 DONE 8b63a18 | Mutations are big, clear jumps: Diamond x4, Ruby x8, Toxic x15 cash (1to1 line 151; RTP_0450 "(x15 cash)"). Chasing a mutation is the late-game hook. | Diamond x1.5, Golden x2, Rainbow x5, Toxic x3, Ruby x4, Cosmic x6. A Diamond is worth less than a Large size (x1.35 is close); a Toxic from the 3% event pays x3, one fifth of TAE. Index CASH_MULT copies these, so Index rewards are flat too. | Raise to roughly Golden 3, Diamond 4, Ruby 8, Toxic 15, Rainbow 10, Cosmic 25 (keep Golden below Diamond like TAE's gold < diamond order). Run `economy_sim` + `pacing_sim` and trim if first-rebirth / zone times move (they should not: early pets are Normal). | UfoConfig.luau:731-734 (INDEX_MUT.CASH_MULT follows at :1614) | Yes | TAE numbers VERIFIED (frame + vault). Our balance effect ASSUMED. Med-High |
| 2 DONE 8b63a18 | Hatch feed line names the mutation payoff: "You hatched a Toxic Kitsune! (x15 cash)". | Line is "You hatched a Toxic Kitsune!" and shows `/s` only for rank 5+ (Epic and up). A Diamond Common gives no hint why it is special. | Append " (xN cash)" when Mutation ~= Normal, N from `C.EGGS.Mutations`; keep the `/s` part for rank 5+. | UfoPlot.luau:208-210 | Yes | VERIFIED (RTP_0450 + code). High |
| 3 DONE 8b63a18 | Rebirth window says exactly what resets: "Rebirth resets your speed, money and Weights!" (1to1 line 103, UI ref). | Note says "Resets Cash + Thrust", but `doRebirth` also zeroes FlightSpeed and the Thrust + Flight trainer levels (Speed too). A kid who loses Speed after reading "Cash + Thrust" feels cheated. | Change note to "Resets Cash, Thrust + Speed" (keep it one short line). The "You keep:" line stays. | UfoRebirth.luau:101 (data: UfoRebirthServer.luau:66-77) | Yes | VERIFIED (code read). High |
| 4 DONE 8b63a18 | Pen-full line names the pet and where it went: "Pen full! Gorilla was sent to your inventory." (1to1 line 153). | "Pen full! Upgrade it." (toast) and the hatch line says nothing about where the pet is. The new pet is stored not Active (shows "Zzz" in Pets). A player with a new Legendary sleeping in the inventory has no hint to open Pets or press Equip Best. | "Pen full! <Name> is resting in Pets." Same server toast; optional: when the new pet out-earns the weakest Active pet, add "Tap Equip Best!". | UfoPlotServer.luau:1329 | Yes | VERIFIED (frame text from vault + code). High |
| 5 DONE 8b63a18 | Active-slot and pen costs keep climbing into the billions: 1/5 [$1k], 8/8 [$200k], 10/10 [$2.5M], 15/15 [$5B] (1to1 lines 153, 161). | Last slot buy is $250M, last pen step $35M. R25 Thrust costs run to 1e15 and the Thrust ladder is the only cash sink after the pens are full; pets and pen are bought out early and cash has nothing pet-related to chase. | Cheap fix, no structure change: ACTIVE.COSTS last two {12M, 250M} -> {200M, 5B} (matches TAE's 15/15 $5B); PenCapacity last {35M} -> {2B}. `pacing_sim` must show the same zone times; income grows with slots, so check Index and rebirth times did not shorten. Robux slots (SkipActive) unchanged. | UfoConfig.luau:1041 (ACTIVE), :930 (PenCapacity) | Yes | TAE costs VERIFIED (frames). Our need ASSUMED (no sim run). Med |
| 6 DONE 8b63a18 | Rebirth leaderboard "Top Rebirths" and x5.5 -> x6.5 late windows imply an open-ended grind (1to1 line 161; cap UNKNOWN beyond R11). | Hard stop at 25 (C.REBIRTH.MAX) at about 15 h (DECISIONS 2026-10-19 sim), "You did every Rebirth! Amazing!" and nothing after; Index takes about 40-50 h. Hours 15-50 have Index only. | Decision needed, not a blind edit. Options: (a) MAX 25 -> 35 with NEED_GROWTH eased and 2-3 more Thrust cards (L19-21) so Thrust supply (the ceiling, DECISIONS 2026-10-19) keeps up; (b) keep 25 and add a "Star" counter shown on the Top Rebirths board past max. Skip Rebirth bands (cap 24) and the selftest need extending if MAX changes. | UfoConfig.luau:1268 (REBIRTH), UfoRebirth.luau (max line), local sims | Maybe | TAE cap UNKNOWN. Our 15 h VERIFIED by earlier sim (DECISIONS). Low-Med |
| 7 | Fuse Machine takes 3 pets -> 1 (TAE result rule UNKNOWN; window layout only). | 3 same species + mutation -> 1 pet one size tier up (10% chance of better). With free pen slots it is an income loss (3 x 1.0 -> 1 x 1.35), a gain only when Active slots are the limit. The tip card says "3 small ~ 1 big, OK!" | Show the result's `/s` on the preview before pressing FUSE so it is a clear choice. Do not change the rule until TAE's is seen. | UfoFuse.luau (preview), UfoFuseServer.luau:60-70 | Yes | UNKNOWN (TAE rule), code read. Low |

## 3. Matched, do not redo
Equip Best + Upgrade Pen + gate, "+N EQUIP [$X]" and Unequip rows, Sell stall options and window, auto-sell Settings with the mutated/Giant+ keep rule, Index tabs, per-tab goal bar and CLAIM ALL, rebirth toast with both multipliers, rebirth badge and tile pulse, Skip Rebirth button beside Rebirth, Welcome-back offline banner.

## 4. Fix table by file ownership (one coder per group)
| Owner / file | Rows | Do |
|---|---|---|
| CONFIG / ECONOMY: UfoConfig.luau (+ `local/run_tests.luau` if a selftest pins the numbers) | 1, 5 (6 only after decision) | Edit only EGGS.Mutations Mult, ACTIVE.COSTS last two, PenCapacity.Costs last; run economy_sim + pacing_sim + selftests, keep PASS |
| PLOT client: UfoPlot.luau | 2 | " (xN cash)" on the hatch feed line |
| PLOT server: UfoPlotServer.luau | 4 | pen-full toast names the pet |
| REBIRTH client: UfoRebirth.luau | 3 | note text "Resets Cash, Thrust + Speed" |
| FUSE client: UfoFuse.luau | 7 | show result `/s` on the preview |
| Lead decision | 6 | pick option (a) or (b) before any coder starts |

Do rows 2, 3, 4 first (text only, no risk). Row 1 and 5 need a sim before commit.

## 5. Done 2026-10-22 (economy seat, commit 8b63a18)
Rows 1-6 DONE. Row 6 ruling (Claude, TAE first + Index fit): option (a) without new Thrust cards: MAX 40, need step x2.0 to R20 then eases to x1.15 over 4 rebirths; kid last rebirth 40.5 h vs kid Index 43.8 h (pacing_sim). Row 3: keep list "Pets, Pen, Index, UFOs" checked true against UfoRebirthServer.doRebirth (resets only Cash, Thrust, Speed + their trainer levels). Numbers: TUNING 7.47. Studio selftest UNVERIFIED.
