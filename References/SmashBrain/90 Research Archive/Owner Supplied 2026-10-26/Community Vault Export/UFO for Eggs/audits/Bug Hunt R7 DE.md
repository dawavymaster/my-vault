> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 7
seat: hunter D+E (READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R7 - Areas D and E (plots, pets, hatch, events, rewards, shop, social)

Tree `.tools\UFOForEggs`, HEAD 5e62ed8 plus uncommitted UfoHelperUI.luau, UfoPlotTests.luau, UfoRun.luau. Read R1-R6 Verified first. Every verdict is a code trace (no Studio, no Lune). Read in full: UfoPlotServer, UfoFuseServer, UfoEventServer (to the selftests), UfoRewardsServer, UfoSocialServer (to the boards), UfoShopServer, UfoWheelServer, UfoFreeRewardsServer, UfoHelper, UfoPlot, UfoPetsPanel, UfoHatch (crack), plus the receipt and H.Robux code in UfoServer. UfoTradeServer is off (C.Features.Trade = false), skipped. StreamingEnabled is off (H.STREAMING false), so stream-out leaks do not apply.

## Re-checks requested

| commit | claim | result |
|---|---|---|
| 5e62ed8 | the empty-hatch early return must still push when something hatched | **VERIFIED by trace.** UfoPlotServer.luau:1440-1445: `if n == 0 and #autoSell == 0 then return 0 end` comes before `F.push` / `P.saveSoon`. `n += 1` runs for every egg that hatches, and `autoSell` only gets an id on that same path. So a hatch, an auto-sold hatch, or a mixed CLAIM ALL always reaches push + save. The cap `continue` path changes nothing except `P.fullAt` (a toast throttle). Studio selftest still unrun. |
| dbacbf5 | Shop key has the day index | **VERIFIED by trace.** UfoShop.luau:951-952 appends `"|D" .. floor(U.now() / 86400)`. `U.now()` is the server clock and the key is stored even while the Shop is closed, so the next open redraws. Only the Shop part of dbacbf5 is right: see R7-DE-1 for the Helper part of the same commit. |

## Findings

| id | area | sev | file:line | trigger | what goes wrong | confidence |
|---|---|---|---|---|---|---|
| R7-DE-1 | Helper window (R6-C1 fix) | **HIGH** (committed state; an uncommitted fix exists) | UfoHelperUI.luau:32 at HEAD | Any client joins. The plug-in runs `buildPanel()` at load and calls `U.window("Helper", "Helper", 560, 430, nil, {Horizontal = true})`. The signature is `U.window(name, title, w, h, iconImage, headCol, opts)` (UfoUIWindow.luau:29), so the table lands in `headCol`, not `opts`. | `hc = U.WINHEAD["Helper"] or headCol` is that table (UfoUIWindow.luau:53). `U.studBar(head, hc, ...)` calls `col:Lerp(...)` (UfoUI.luau:309) and errors. The plug-in dies (UfoClient.luau:37-38 only warns): no Helper window, no `U.refresh.Helper`, no `U.onState` hook. The saucer prompt (`U.open("Helper")`) opens nothing. The Helper upgrade and the Faster Helper pass button are unreachable (lost revenue). The R6-C1 layout bug is not fixed either. The working tree already has the correct call `nil, nil, {Horizontal = true}` but it is **uncommitted**. | High (signature and call read directly). Studio run not done. |
| R7-DE-2 | Helper window layout, residual | MED, only if the call is fixed as in the working tree | UfoHelperUI.luau:35-54 | 480x320 with `Horizontal = true`: should scale whole (ws about 0.55). | Not a bug once Horizontal applies: tightened rows end at y 328, inside the 366 body, so no overflow. Listed so the fixer knows R6-C1 verification depends on R7-DE-1 being committed. | Medium (arithmetic, not measured) |
| R7-DE-3 | playtime gift 120 min | LOW | UfoRewardsServer.luau:170-181; UfoPlotServer.luau:2085-2090 | Storage holds 10 pending eggs, session reaches 120 min, tap Claim. | `F.eggWontFit` looks only at `r.Egg`. The gift is `{Animal = "Beamling", Fallback = {IncomeMin = 30}}`. `addPendingEgg` fails at the cap, the fallback pays cash, `taken[i]` stays true, no toast. The exclusive pet is not offered again this session (gifts reset on join, so it returns next session). Fix: treat `r.Animal` like `r.Egg` in `eggWontFit` and in the client `U.eggRefused`. | High |
| R7-DE-4 | pets panel perf | LOW | UfoPetsPanel.luau:331-343, 440-480 | 200 pets (C.ANIMALS.CAP), open Pets, tap Equip or hatch. | Any change to Active or the id list (panelKey) destroys and rebuilds every row, with a ViewportFrame plus a model clone each: a hitch of up to 200 clones per tap. No leak. Fix: cap or virtualize rows, or update the Active state in place. | Medium (not measured) |
| R7-DE-5 | analytics | LOW | UfoPlotServer.luau:1465-1468 | A limited egg (`limited-<week>`) or Helper egg (`helper-N`) is placed or hatched. | `P.isRunEgg` is true for those ids (only tutorial / test / reward / iap are excluded), so the "Run" funnel logs Placed and Hatched for non-run eggs, and they skip the pending cap. Helper and the limited claim check storage themselves, so there is no overflow today. Fix: exclude `limited-` and `helper-` in `isRunEgg`, or accept it. | High |

## Checked, nothing found
- Plot server: hatch (cap `continue`, auto-sell before cap, late egg drop, Active slot), place, sell, fuse, equip, upgrades, Robux kinds (stepGrantOk now refuses past the last band, as designed), offline credit, fill and view.
- Events: limited claim (leave/shutdown undo, shards, markers), event tokens, event egg refund path.
- Rewards and social: daily, gifts (the ClaimGifts product uses `iap-` ids so it skips the cap), codes, invite inbox, leaderboards.
- Shop: weekly skin ask, store, gacha (off), receipts and later-receipt retry.
- Client: UfoPlot (tags, pops, offline "Hey!" poll, signs), UfoHatch crack copy owner check, Index R6-C2 swap logic.

## Counts
HIGH 1 (R7-DE-1, fix uncommitted), MED 0 standing (R7-DE-2 depends on DE-1), LOW 3. Round 7 D+E is not clean until R7-DE-1 is committed and a Studio run opens the Helper window.
