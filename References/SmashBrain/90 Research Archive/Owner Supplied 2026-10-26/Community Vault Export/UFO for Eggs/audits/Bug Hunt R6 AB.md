> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 6
seat: bug hunter A + B (Opus, READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R6 - A (run, guardians) + B (data, money, saves)

Scope: the run state machine, guardian, data, money and saves, at HEAD `22a7322`. Read first: [[Bug Hunt R1 Verified]] to [[Bug Hunt R5 Verified]]; nothing from them is filed again (R5-B3 is still open and not repeated).
**Labels:** every row is a code trace (file:line). No Studio run (I don't hold the lock), no Lune run, nothing edited. Uncommitted `UfoRun.luau` is whitespace only (`git diff -w` is empty).

**Result: 0 HIGH, 0 MED, 1 LOW (new: R6-B1, a side effect of 22a7322).**

## 22a7322 re-check (Robux step always grants the next level)

| question | verdict | evidence |
|---|---|---|
| SkipPen: can it go past the pen max? | **OK, no** | UfoPlotServer.luau:2087 still requires `P.safe(M.upgradeCost, "PenCapacity", lv)`. `M.upgradeCost` (UfoMath.luau:295-302) returns nil once `lv >= Max` (Max 3, UfoConfig.luau:934). At lv 2 it grants 3 (the max); at lv 3 it refuses, and the core refund (`F.productRefused`) runs. A corrupt lv > 3 is refused too. SkipPen4..8 (Level 4-8, UfoConfig.luau:193-197) can never be prompted, because `canBuy.SkipPen` (:2169-2173) keeps the Level test. |
| StatStep: can it go past the stand max? | **OK, no** | `P.stepGrantOk` (:2128-2132) uses `P.nextOf`, which is `M.nextItem(mask, Max)` (UfoMath.luau:349-352). That is nil once every item 1..Max is owned, so the grant refuses and the refund runs. Thrust Max 18 matches the 18 Costs (UfoConfig.luau:991). Speed Max 8 matches its 8 Costs (:1001). |
| Double grant of one purchase? | **OK, no** | Every grant goes through `receiptCore` (UfoServer.luau:1701-1759). It runs one receipt at a time per UserId (`receiptBusy`, :1765-1771). `d.Receipts[PurchaseId] = true` is set before the save yields (:1747), so a retry, a Roblox redelivery or a later-queue replay hits the "already in Receipts" branch (:1709-1712), which only saves. SkipPen and StatStep never return `"later"`, so they never enter `F.laterReceipts`. grep: nothing else calls `F.grantProduct` or `F.productKinds[...]`, apart from selftests and the Shop stub test. |
| Two separate purchases racing? | **OK (by design)** | Two receipts give two levels or items, each paid. This is the accepted "Robux is always honoured" cost that R5 Verified (B1) and the SkipActive precedent already cover. |
| R5-B2 retry guard / backoff | **OK, no regression** | UfoServer.luau:1780-1801. `retryBusy` is cleared after the `pcall` on every path. The leave path clears both tables (:2453). The backoff only delays; no receipt is dropped. |
| New selftests | OK (Studio-only side effects) | UfoPlotTests.luau SkipPen block: it restores `F.productRefused` and puts PenCapacity back to 0 (as the old row did). UfoServer "later receipt retry": it swaps `F.processReceipt` for about 3 s, but `MPS.ProcessReceipt` is bound to the original function (:1776), so real receipts are not affected. |

## Findings

| # | Sev | File:line | Trigger (step by step) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R6-B1 | LOW (paid, design) | UfoPlotServer.luau:2128-2135 (`P.stepGrantOk` drops the band test) with UfoConfig.luau:1695-1698 (Thrust bands stop at 13: ThrustStep4 Band {11, 13}) and :983-991 (Thrust Max 18; items 15-18 are the Cash-only rebirth-chain items, "Thrust ladder +4") | 1. The player owns Thrust items 1-13. The next item is 14, so `canBuy.StatStep` allows ThrustStep4 (R$149). 2. The player taps the Robux step, and the prompt opens. 3. While the prompt is open, they Cash-buy item 14 (the green button: path (a) from R5-B1). 4. They confirm the purchase. | `stepGrantOk` passes, because item 15 exists and has a cost. Item 15 (cost 1.5e14, gain 3.75e7 x BUY_SECONDS x mult) is granted for R$149. Before 22a7322, `P.stepOk` refused it (refund). Doing it again (Cash-buy 15, 16, 17 while a prompt is open) can reach item 18 (2.5e15). It needs the Cash for each item in between, so it is bounded, but Robux now buys items the Robux ladder was never meant to sell. Speed is not affected: its 4 bands cover all 8 items. SkipPen has no item beyond its ladder (Max 3). | High (code certain; not run) |

**Fix (suggested, owner of UfoPlotServer.luau):** in `P.stepGrantOk`, after `local k = P.nextOf(d, pr.Upgrade)`, require that the item is still inside the Robux ladder. Use `return k ~= nil and P.safe(M.itemCost, pr.Upgrade, k) ~= nil and C.stepProduct(pr.Upgrade, k - 1) ~= nil`. A stale key in ANY band still grants (B1 is kept). Past the last band, the core refund runs. **Test:** own Thrust items 1-14 (`setMask(2^14 - 1)`), grant `ThrustStep4`: it returns false and the mask is unchanged. Own 1-3, grant `ThrustStep2` (a stale band): it returns true and item 4 is owned.

## Hard checks done (no new bug)

- **A, run:**
  - `F.transition` is the only state writer.
  - Every `R.later` checks the run plus its stamp.
  - The watchdog covers every state: Timing 7 s < TIMEOUTS 8; Extracting gets `extractDur + 3`; the end states use END_STUCK 10 s.
  - Every end state goes through `R.cleanup` (idempotent) and then `R.finish` / `R.forceIdle`.
  - Unseat, death and respawn are handled: the janitor is LIFO, so the connections go before the unseat.
  - The leave path covers every state (UfoRunServer.luau:610-631).
  - Launch rule: server `>` PAD_MAX vs client `<=`, and the same LAUNCH_LINE_Z. `R.toPad` stands you at z -8 (pad z 8, LookVector -Z), on the pad side of the line (28.2).
- **A, guardian:**
  - It reads only `F.escapeSample`. It is dropped on a run change or a leave (UfoGuardianServer.luau:146-160, 175).
  - The Caught event is routed once (`active[p] == rec`).
  - A dead `guardianStart` falls back to the 180 s Escaping timeout.
  - The client's escape vmax comes from the Escaping payload (UfoEscape.luau:98), so a Speed receipt mid-escape can't push it past the server's `esc.vmax`.
- **B, saves:**
  - The claim and save transforms, `Session` / `Lock`, the same-server rejoin reuse, the leave save once per profile, and the autosave are all intact.
  - Concurrent `F.save` calls each clone the newest memory inside the transform.
  - `Act` drops any player with no profile.
- **B, money:**
  - `F.add` / `F.spend` refuse NaN / inf.
  - Cash upgrade: `P.saveBlocks` runs, then `F.spend`, then the grant (UfoPlotServer.luau:2260-2297).
  - UFO tier buys are in order, and the level is validated as an integer (UfoTrainServer.luau:46-95).
  - Rebirth clears `Owned` with `Upgrades` (UfoRebirthServer.luau:68-71).
- **B, passes and policy:** `askPolicy` re-checks the player after the yield. The join pass check, the 60 s late re-check and the gift paths are unchanged since R3/R4 (already verified).
