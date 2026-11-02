> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 7
seat: bug hunter A + B (Opus, READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R7 - A (run, guardians) + B (data, money, saves)

Scope: the run state machine, guardian, data, money and saves at HEAD `5e62ed8`. Read first: [[Bug Hunt R1 Verified]] to [[Bug Hunt R6 Verified]] and [[Bug Hunt R6 AB]]. Nothing from them is filed again (R5-B3 is still open and not repeated).
**Labels:** every row is a code trace (file:line). `local\check.ps1` = **CHECK PASS** (tests + selene 0 errors; the luau-lsp ANALYZE WARN lines were already there). No Studio run (I don't hold the lock), nothing edited.
**Tree:** uncommitted `UfoRun.luau` is whitespace only (`git diff -w` is empty). Uncommitted `UfoPlotTests.luau` adds a stand-in egg model to the R5 DE-1 selftest (test only, no game path).

**Result: 0 HIGH, 0 MED.** No new reachable bug was found in A or B. No LOW is filed: the only small things I saw are cosmetic or test-only, so they are left out.

## 5e62ed8 re-check (regressions)

| change | verdict | evidence |
|---|---|---|
| R6-B1 `P.stepGrantOk` + `C.stepProduct(id, k - 1) ~= nil` | **OK, no regression** | UfoPlotServer.luau:2131-2137. This is the same `lv = k - 1` that `P.stepOk` uses (:2118-2126) and the same Bands (UfoConfig.luau:1695-1702). Thrust: items 1-14 (lv 0-13) still grant from any band. Items 15-18 are refused, so `F.productRefused` refunds them (UfoServer.luau:1739-1741). Speed: lv 0-7 is covered by bands {0,1}..{6,7}, so all 8 items still grant. Thrust stands sell in any order (`P.itemPick`, :2254-2262), so a mask with a gap gives `nextOf` = the lowest gap. That gap is always at 14 or below while items 15+ can't be reached by Robux, so the grant stays inside the ladder. `canBuy.StatStep` keeps `P.stepOk`, so the pre-prompt hint is unchanged. |
| R6-DE-1 early return in `P.hatch` | **OK, no regression** | UfoPlotServer.luau:1442. Before :1442, only `P.fullAt[p]` and a toast change on a kept-at-cap egg (:1402-1405). Every real change (`d.Growing[id] = nil`, Animals, Active, Index) comes after `n += 1` (:1406-1425). `autoSell` is only filled after that too (:1438), so `n == 0` means "nothing changed". No caller needs the push: `H.ClaimEgg` (:1448-1451), `P.autoHatch` (:960-967), `F.skipHatch` (:1461 pushes by itself) and the selftests (:2726, :2750). |
| R6-C5 `R.liveLoops = {}` in `R.cleanup` | **OK** | UfoRun.luau:453. No local alias of the table exists (grep: only :71-78 and :453), so the reassignment can't split the list. |
| R6-C6 `E.helpScale` | **OK (area C, cosmetic)** | UfoEscape.luau:28-34, :280-288. With no GO button, `goW` is nil and `k` is used as before. It is floored at 0.2. |

## Hard checks done (no new bug)

- **A, run (UfoRunServer.luau, UfoRunPhases.luau, UfoRunCarry.luau):**
  - `F.transition` (:147-172) is still the only state writer.
  - Every `R.later` is gated by run + stamp (:239-251).
  - `R.board` has no yield between its checks and the transition (UfoRunPhases.luau:50-121).
  - `R.stopTiming` sets `submitted` before resolving (:176), and puts it back only on "early" (:180).
  - `R.succeed` sets `rewardClaimed` first (:453). Run eggs skip the pending cap. Every step after the claim is pcall'd, and the finish timers are always booked (:473-510).
  - The cleanup before the later timers is safe: `cabinHold` stops `R.restore`, and `R.finish` -> Idle cleans the janitor.
  - The leave path covers Delivering / Succeeded / Failed / other (:610-631). The parked UFO is re-checked against `p.Parent` in `R.park` (UfoRunCarry.luau:186), so the 0.5 s loop can't re-park someone who left.
  - Every player-keyed table in Run is cleared at :611 and :626-627.
- **A, guardian (UfoGuardianServer.luau):** `active[p]` is cleared on Caught / GaveUp / stop / step error / leave (:112, :140, :149, :156, :175, :544). `F.escapeSample` and `F.runEvent` both check `run.state == "Escaping"` (UfoRunPhases.luau:474-489).
- **B, money:**
  - UFO tier Buy / Equip: integer + range checks, in order, `F.spend` before the grant (UfoTrainServer.luau:44-96).
  - Rebirth: no yield, state check, the count is written first (UfoRebirthServer.luau:52-80).
  - Wheel: the spin is taken before the roll, and a refused egg gets the consolation (UfoWheelServer.luau:50-75).
  - Free gift: re-checked after the group web call, and nothing is marked when the egg is refused (UfoFreeRewardsServer.luau:56-87).
- **B, receipts (UfoServer.luau:1593-1807):**
  - `receiptBusy` gives one receipt at a time per UserId.
  - Leaving / closing returns NOT before any grant.
  - `Receipts[PurchaseId]` is set before the save.
  - "later" is queued, and the retry has a busy guard + backoff.
  - After-work runs once (marker + taken out before any yield).
  - No change since R6. R5-B3 is still open (not repeated).
