> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Security Review 2026-10-10 (roblox-reviewer, read-only)
12 findings: 2 High, 4 Medium, 6 Low. Line numbers from a mid-edit read - re-grep before fixing.

## High
1. **FIXED** RAP pumpable - EggConfig.luau:1763, EggTradeServer.luau:398-414 (fair bar EggTrade.luau:86/278). Samples clamp to 1/10..10x the CURRENT RAP, mean of 20, every trade counts -> two alts ping-pong trades, ~1.45x per trade, shared "all" key -> scam bait. Fix: clamp around the rarity seed (seed/3..seed*3), median, max 1 sample per player pair per egg per day.
2. **FIXED** Quitter cancels the winner's win - EggServer.luau:889 F.drop, :1276-1280 matchBody requeue, H.Leave ~1380. Any forfeit before M.winner -> requeue path even after fights. Fix: requeue only when M.fights == 0, else award the stayer.
## Medium
3. **FIXED** Crash replay mints eggs - EggTradeServer.luau:118-121 takeCopy, :133-139, :165-176. Fix: save both profiles before T.pendAdd; if a give-side copy is missing, don't apply that side's gets.
4. **FIXED** TradeIds window of 40 - EggTradeServer.luau:138. Old pending record can replay after 40 trades. Fix: keep unconfirmed ids in a separate pending set, retry the delete on autosave.
5. **FIXED** Party 1v1 = alt farming - EggSocialServer.luau:397-421, C.PartySlots EggConfig.luau:1718. Fix: party 1v1 = friendly (no Wins/streak/steal/boards) or daily pair cap.
6. Limited bundle gift receipt - EggMoneyServer.luau:377-384: nil `live` errors after limGift cleared; target granted before buyer save -> double bundle. Fix: NotProcessedYet when nil; mark+save buyer receipt first (or inbox keyed by PurchaseId).
## Low
7. **FIXED** Trade start race across F.priceOk yield - EggTradeServer.luau:281-287/306-311: re-run T.refuse before T.start; T.valid checks T.of[a]==tr and T.of[b]==tr.
8. Retired products only blocked in H.Robux/H.Gift; F.grantProduct still grants (client can prompt any id); Starter 24 h window not checked at grant. Fix: off-sale in Creator Hub (owner); keep grant code.
9. **FIXED** Load: non-table stored value treated as new player (overwrite); add `and not locked` to UpdateAsync success check - EggServer.luau:201,206,216.
10. **FIXED** Ticket consumed before F.hatch (error eats it); restricted players get unusable tickets - EggServer ~1457-1462.
11. **FIXED** RAP writes one shared DataStore key per trade in every server - per-key write limits. Batch per server (e.g. every 60 s).
12. **FIXED** Leave-save gives up after 4 tries - EggServer.luau:228-259, PlayerRemoving ~2229.
## Clean
Open 100, F.priceOk, gift window, codes, fixed level track, [E] Join, trade rules, Act remote validation + rate limits, no RemoteFunctions, receipts idempotent + save-before-grant, session lock + BindToClose, tickets/free roll untradable.

## Fix log
- 2026-10-10: FIXED 1,2,3,4,5,7,9,10,11,12 (EggTradeServer, EggConfig RAP, EggSocialServer, EggServer); selftest PASS 249 with new exploit checks. 6 -> limited-drop agent, 8 -> owner.
