> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 4
area: D + E (plots, pets, hatch, rebirth, multiplayer, events, rewards, limited animal, shop, social)
seat: hunter (READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R4, areas D and E (hunter, READ-ONLY)

Read first: [[02 COMMON RULES]], [[32 BUG HUNTER]], `Bug Hunt R1 Verified`, `R2 Verified`, `R3 Verified`. Tree = `.tools\UFOForEggs` at HEAD 1865442, **plus the uncommitted working-tree edits** (UfoPlot.luau +8: the 1 s "Hey!" poll; UfoHud.luau +1: `Paid` attribute; UfoRun.luau is area A and not read).
**Labels:** every verdict is a **code trace** (file:line). I did not take the Studio lock, did not run Lune, and did not run `check.ps1`. Nothing below is "verified in play".

**Result: 0 HIGH, 2 MED, 1 LOW new.** Both MEDs are interactions between a Bug Hunt R3 fix and the client's optimistic UI. Re-check of 1865442 (E1 claim undo, B3, E3) and 07a1373 (UfoPlot, UfoHatch): **no regression found in the fixed logic itself**; the two MEDs are around it (section 1).

## 1. New findings

| id | sev | file:line | exact trigger | what goes wrong | conf | fix (owner of the file) |
|---|---|---|---|---|---|---|
| R4-DE-1 | MED | `UfoPlot.luau:1128-1131` (Claim `onClaim`: `collectOffline(...)`, `U.confetti(30)`, `U.open(nil)`), `:1266-1273` (the new 1 s poll, working tree only), `:1226-1229` (`drawOffline`, committed in 07a1373) | Join with offline cash. The "Hey!" window opens. Tap **Claim**. The client sends Act `CollectOffline`, closes the window at once, and `U.S.OfflineCash` is still the OLD number until the server's State push arrives (RTT + up to `PUSH_MIN_GAP` 0.25 s, `UfoServer.luau:1008-1023`). The poll runs every 1 s with no link to the click. | If the poll lands in that gap (about 0.2 to 0.6 s of every 1 s, so roughly a 20 to 50 % chance per Claim), `U.openName == nil and U.S.OfflineCash > 0 and U.mode == "Lobby"` is true and "Hey!" **opens again** with the old amount, until the State arrives and `drawOffline` closes it (`UfoPlot.luau:1231`). The kid sees the card flash back after the confetti, and a second tap on the reopened Claim runs `U.collectFx` again with the stale cash (a second coin burst and "+$X" pop; the server pays once: `P.collectOffline` returns 0 on `n <= 0`). A State push in that gap does the same through `drawOffline` even without the poll (rarer). | 70 % (needs the poll to hit the gap; the logic is certain) | In `U.refresh.Offline`'s `onClaim` (`UfoPlot.luau:1128`): set `U.S.OfflineCash = 0` before `U.open(nil)` (client prediction; the server's State overwrites it). Same line in the in-world COLLECT sign handler `collectOffline` (`:1120`), so the sign cannot trigger a second burst either. Or keep `claimedAt = os.clock()` and skip the reopen for 2 s. |
| R4-DE-2 | MED | `UfoSocial.luau:397` (Daily Claim), `UfoHud.luau:1119` (Playtime Claim); server refusals added by R3-E1: `UfoRewardsServer.luau:146-153, 159, 163, 177, 180` | Have **10 eggs waiting** (`C.RUN.PENDING_EGG_CAP`, UfoConfig:953; R3 called this normal: pen full, Auto Place off). Open Daily on an egg day (days 1, 2, 3, 10, 17, 24 ...; day 7 when the skin is owned and its fallback is an egg) or the Playtime window with an egg gift ready (10, 25, 40, 90 min). Tap **Claim**. | The client is optimistic: `act("ClaimDaily"); U.cue("dailyClaim"); U.confetti(30); U.claimPay(c, r)` (and `act("ClaimGift", i); U.cue("giftClaim"); U.claimPay(c, g.Reward)`). `U.claimPay` pops the word **"CLAIMED!"** on the card (`UfoUISound.luau:552`). The server now refuses (R3-E1 fix, correct) and sends only a toast "Egg storage full! Place an egg first."; the card stays on "Claim". So the kid gets confetti, a sound and "CLAIMED!" for a claim that did not happen. Before R3-E1 the claim was burned instead, so this wrong state is new with the fix. No state is lost and nothing is duplicated; the toast is the only truth. | 85 % (both sides read in full) | Client pre-check in both handlers, before any effect: `local cap = C.RUN.PENDING_EGG_CAP; local n = 0; for _ in U.S.Pending or {} do n += 1 end` (the view's `Pending` is a list: use `#`). If the reward has `r.Egg` (or `r.Fallback.Egg` when the skin is in `U.S.Skins`) and `n >= cap`: `U.toast("Egg storage full! Place an egg first.", U.GOLD); U.sfx("Error", 0.4); return` (no Act, no cue, no confetti, no `claimPay`). The server rule stays as the real guard. |
| R4-DE-3 | LOW | `UfoSocial.luau:151` and `:214` (`redeem`, `box.Text = ""`) | Type the RELEASE code (an egg code) with 10 eggs waiting and tap Redeem. | The box is cleared on send. The R3-E1 server refusal toasts "Egg storage full! Place an egg first." and keeps the code redeemable, but the kid has to type it again. A wrong or used code clears the box too (older behaviour), so this is only a small annoyance. | 90 % | Clear the box on the server's success only (the "CODE REDEEMED!" Thanks card), or keep the text and let the server toast say why. |

## 2. Re-check of the two commits you named

### 1865442 (server fixes)

| item | verdict | evidence |
|---|---|---|
| **E1 claim undo** (Daily, Gift, Code refused before marking) | **Holds.** | `UfoRewardsServer.luau:159` and `:177` refuse before `dd.Day` / `taken[i]` are set; `:163` and `:180` roll back when `F.give` returned `""` (the day-7 skin that is owned plus an egg fallback at the cap takes this path). `UfoSocialServer.luau:143-150` does the same for codes. No yield between the check, the mark and the grant, so there is no race. The VIP x2 daily keeps one egg (egg count ignores `mult`). The paid `ClaimGifts` product tags its eggs `iap-`, which skip the cap (`UfoPlotServer.luau:1031`), so an egg gift is never refused there. The only gap is the client side (R4-DE-2). |
| **B3** limited claim vs leave / shutdown | **Holds.** | `UfoEventServer.luau:476` `gone()` = `profiles[p] ~= d or d.Leaving or F.closing`; checked at `:477` (after the stock call) and `:484` (after the "g" marker call). From `:484` to `L.Got = true` there is no yield, so the release snapshot cannot see the egg without the marker (and the other way round). `d.Leaving` is set before the release save yields (`UfoServer.luau:2319`) and by a "lost" save (`:436`); `F.closing` only in BindToClose (`:2385`). `undo()` gives the stock back and removes the marker (a "g" included). Residual, not a bug today: `undo()` retries the store up to 3 times with 1 s and 2 s waits, so a failing store holds a shutdown claim for about 3 s (inside the 30 s BindToClose). |
| **E3** "New week! Tap again." | **Holds.** | `:480` and `:485` split the cases; `:481` "Already got it!" and the storage line keep their own toasts. `E.limOf` (`:330-342`) still swaps `d.Limited` only on a week change. |
| B1, B2, B4, B5, D1, D3 (same commit) | Not re-traced in depth this round (they are area B/D rows already verified in R3). I did read the changed `UfoPlotServer.luau:1399-1424` (hatch: `keep` and `autoSold` decided before the Fx, `AutoSold` in the Fx table, no "resting" toast for a sold pet) and `UfoServer.luau:1687-1717` (`receiptCore`: `d.Leaving or F.closing` returns NotProcessedYet before the `d.Receipts` check, `why == "later"` returns NOT): both match the R3 fix text, no new hole. | |

### 07a1373 (client fixes)

| item | verdict | evidence |
|---|---|---|
| **UfoHatch.luau:485-492** (`makeCopy` takes MY egg copy only) | **Holds.** | The loop matches `m.Name == eggId and m:GetAttribute("OwnerUserId") == LocalPlayer.UserId`. `placeModel` sets `OwnerUserId` before `m.Parent` (`UfoPlotServer.luau:873-874`), so the attribute is there when the model replicates. A miss returns nil and `runHatch` falls back to the slot part (`box` from `P.slotPart`), so no error. The Fx is fired before `P.dropModel` (`UfoPlotServer.luau:1421-1423`), same order as before. |
| **UfoPlot.luau:260-262** (AutoSold from the server) | **Holds.** | `animal.AutoSold = animal.AutoSold == true`; the server sends it (`UfoPlotServer.luau:1422`). The reveal at `:215-216` appends " Auto-sold!" only on `true`. For a sold pet `P.mineAtSlot` finds no model and the reveal tag falls back to the slot part (`:225-228`), so nothing errors. |
| **UfoPlot.luau:1226-1231** (`drawOffline`, "Hey!" reopen) | **Logic holds, but see R4-DE-1** (the reopen races the Claim). | Committed form reopens on every State push while `openName == nil`; the working tree adds a 1 s poll (`:1266-1273`) that makes the race much more likely. |

## 3. Carried LOW rows, state checked at HEAD (not re-reported as new)

| row | state |
|---|---|
| R3-E5 Notify queue item and day slot used before a failed `N.send` | unchanged (`UfoNotifyServer.luau:112-116`) |
| R3-E6 Helper `Seen` only at credit and leave (crash re-credit up to 6 eggs) | unchanged (`UfoHelper.luau:156, 179`) |
| R3-D4 `P.rehomePen` token slot starts at the cell count | unchanged (`UfoPlotServer.luau:1199`: `local list, top = {}, cap`) |
| R3-D5 Fuse redraws the whole pen (`P.renderAll`) | unchanged (`UfoFuseServer.luau:106`) |
| R3-E4, E7, E8, E9, E10 | not re-read this round |

## 4. Corners traced and clean

| corner | result |
|---|---|
| Fuse (`UfoFuseServer.luau`) | Atomic: the 3 ids, `Active`, the new record and `Index` change in one no-yield block. Egg ids fail `d.Animals[id]`. A fused size past the top is refused. Event-only mutations stay (they are not on the ladder, so "better" turns into a size step). |
| Sell / Equip / Active (`UfoPlotServer.luau:1659-1760`) | `P.sell` removes from `Animals` and `Active` before paying; ids de-duplicated; `SellAnimals` drops a bad list whole; the client's price (`P.inc` with `SizeX`, `C.sellValue`) equals `P.value` on the server. |
| Rebirth (`UfoRebirthServer.luau`) | Count and resets in one step, state gate also on the Skip path (`"later"` for the product), `RebirthReady` includes the run-state rule. |
| Wheel (`UfoWheelServer.luau`) | Spin taken before the prize; an egg refused at the cap returns `""` and the consolation is paid; free-spin accrual never negative. |
| Hatch (`P.hatch`) | No yield inside; the collection cap keeps the egg Growing; `P.place` restores the egg on error. |
| Plot claim / release / scan, same-server rejoin | `P.claim`, `P.release` have no yield; `F.loadFor` waits for the leave save and reuses the newer in-memory copy only when the stored session matches. A shutdown-only re-claim by `P.scan` has no data effect (as R3 said). |
| Limited rotation vs `P.cleanEgg` | Every limited species (and Beamling) has a non-zero weight for its rarity in its zone, so the load-time "re-roll a zero-odds rarity" never changes a limited egg. Checked all species against `C.EGGS.Odds` with a script: 0 species with a zero-weight rarity. |
| Social: invite / group / codes / feedback | Invite ref needs presence or friendship (E2 fix present); `ClaimGroup` re-checks after the yield; `Feedback` reserves before the yield and always clears `busy`. |
| Notify | Secret read inside a pcall, never printed. |
| Removed items | Quest / Mail / Online claim Acts pay nothing; no podium, pencil, Money Boost row, event timer, under-glow, overhead egg text or wheel lights in the files read. The plot egg timer tag is the owner-approved one. |

## 5. Hard checks (areas D + E, round 4)

1. **Connections.** None new on the server. Client: `UfoStands.luau:489-504` (`UIS.InputChanged / InputEnded`) is built once with the window; `UfoPlot.luau` loops are session-long; per-animal connections die with the model. The new 1 s poll in `UfoPlot.luau:1267` is session-long on purpose.
2. **Remotes.** Every handler read in these areas checks type and range: `Equip`, `EquipBest`, `BuyActive`, `SellAnimals` (<= `C.SELL.MAX_LIST`), `Fuse` (exactly 3 distinct ids), `Rebirth`, `Spin`, `ClaimDaily`, `ClaimGift` (integer index), `Redeem` (<= 30 chars, string), `ClaimLimited`, `ClaimEventEgg`, `ClaimIndex` (known mutation and species), `HatchWant`, `PlaceEgg` (id <= 40, both coordinates or neither), `Feedback`, `FreeRewardClaim`, `NotifyShown`. Rate: `F.cooldown.*` plus the 60/s burst cap.
3. **Yields in handlers.** `ClaimLimited` re-checks the profile, `Leaving` and `closing` after each store call; `FreeRewardClaim` re-checks profile and parent; `ClaimGroup` re-checks the flag only (a left player loses nothing: the flag and reward are in the dropped copy).
4. **Player-keyed tables.** Cleared on leave in all files read: `giftsTaken`, `E.lim.busy`, `awayEggs`, `offlineDue`, `FR.busy`, `FB.busy` (cleared in every path), `P.charConn`, `receiptUnsaved`, `pendingGift`, `giftLock`. Weak-keyed: `P.autoAt`, `P.lastPlaceAt`, `P.fullAt`, `P.idxLast`, `inGroupCache`.
5. **Shown numbers.** Match the server source in Sell, Fuse, Active price, Thrust gain, Rebirth, Index reward. The two exceptions are the optimistic claim effects (R4-DE-1 stale cash, R4-DE-2 "CLAIMED!").
6. **State exits.** Every transition read has an exit. R4-DE-1 is the one place where a window can reopen after its own Claim.
7. **FindFirstChild.** A regex over the 27 server and client files of these areas finds 0 chained `FindFirstChild(...).x` or `:Method()` calls.

## 6. Fix table by file ownership

| group | files | rows |
|---|---|---|
| Plot client | `UfoPlot.luau` | R4-DE-1 (zero `U.S.OfflineCash` locally in `onClaim` and `collectOffline`, or a 2 s grace). Coordinate with the integration seat that added the poll (uncommitted). |
| Rewards client | `UfoSocial.luau`, `UfoHud.luau` | R4-DE-2 (egg-storage pre-check before cue, confetti and `claimPay`), R4-DE-3 (keep the code text until the server says yes) |

**Tests to add:** a client unit or Lune grep that the Daily and Gift Claim handlers read the pending count before `U.claimPay`; a Studio check with 10 pending eggs and Daily day 1: no confetti, no "CLAIMED!", one toast, card still "Claim". For R4-DE-1: Studio, join with offline cash, tap Claim, `U.openName` stays nil for the next 2 s.
