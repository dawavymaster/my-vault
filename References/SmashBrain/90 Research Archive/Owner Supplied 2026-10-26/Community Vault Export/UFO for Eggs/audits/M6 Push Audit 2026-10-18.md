> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# M6 Push Audit 2026-10-18

Code Review Full 2026-10-18, Medium 6: the 30 s full State push. This audit also covers L23 (client polls).

## What changed
- **UfoServer.luau.** State is now pushed when something changes: every change already calls `F.push`. The 30 s sweep is gone. In its place:
  - `F.pushDeadlines(p, view)` runs after each push. It reads the view that was just sent and books ONE re-push at the nearest time when the server view itself changes on a clock (the list below). The day reset is always a candidate.
  - `F.pushAt(p, t)` books an extra re-push (os.time) for a plug-in.
  - A 1 Hz loop fires the booked re-pushes. The fallback sweep now runs every `F.PUSH.FALLBACK` = 120 s.
  - Both booking tables are cleared when the player leaves.
- **UfoSocialServer.** The mail view now carries `Ends`, so mail expiry gets a booked re-push. When the 60 s MailBox read changes the list, it pushes to everyone.
- **UfoWheelServer / UfoWheel.** The view adds `WheelNextAt` (an os.time end timestamp). The client counts down to it with `U.now()`. `WheelNextIn` is kept as a fallback.
- **UfoHud.** The gift timers count from the `SessionStart` timestamp on `U.now()`. The Daily footer counts to `Daily.Next` with `U.now()`, clamped at 0. The landing pencil is driven by State (it was a 1 s poll).
- **UfoSocial.** The "your rank" rows are driven by events: the SpendRank / SpendAmt / SpendWRank / SpendWAmt attribute signals, plus a board `List` streaming in. This replaces a 2 s poll.

## Time-driven view fields
| Field (owner) | What it is | Covered by |
|---|---|---|
| Gifts[i].Ready (Rewards) | play-time gift ready | Timestamp `SessionStart` (the client counts down) + booked re-push at SessionStart + Min*60 + 1, retried every 1 s until the server agrees |
| Gifts[i].Claimed | claim | Event (ClaimGift pushes) |
| Boosts[k].Until (Plot) | Cash / Thrust / Luck boost end | Timestamp (server time) + booked re-push at the end (IncomePerSec, Luck and CashPerSec drop) |
| IncomePerSec / CashPerSec (Plot) | income rate | Events (hatch, upgrade, pass, index, rebirth) + boost-end booking. The live coin count comes from Fx "Cash" at 1 Hz, never State |
| Luck (core + Plot) | 2x pass x server luck x Luck boost | Events (pass) + ServerLuckUntil booking + boost-end booking |
| ServerLuckUntil (core) | 2x Server Luck end | Timestamp + booked re-push at the end. Purchase: push to all profiles (event) |
| StarterUntil (core) | starter pack window | Timestamp + booked re-push at the end (the view sends 0 after) |
| DealBought (core) | today's deal bought | Event (buy) + day-reset booking |
| Daily {Day, CanClaim, Next} (Rewards) | daily calendar | Timestamp `Next` + day-reset booking (CanClaim flips at UTC midnight) |
| Quests / QuestBonus (Rewards) | daily quests | Events (F.questAdd pushes) + day-reset booking (new quest set) |
| Store {Day, Items, Bought} (Shop) | daily store rotation | Events (buy) + day-reset booking |
| WheelNextAt / WheelNextIn / WheelSpins (Wheel) | free daily spin countdown | Timestamp `WheelNextAt` (new) + event (the accrue loop pushes when a spin is granted) |
| Online {Sec, Got} (Social) | online-today reward track | The client extrapolates locally from Sec. Booked re-push at the next stop (+10 s, because the server accrues in 10 s steps). Claims are events. Day reset booking |
| Mails (Social) | admin mailbox | Event (the list changed at the 60 s DataStore read: push to all) + booked re-push at `Ends` (expiry) |
| Growing[i].Ready (Plot) | egg grow countdown | Timestamp (the client counts down). The world prompt is handled by the plot loop. Hatch is an event |
| Run {State, Since} (Run) | run state machine | Events (every transition pushes / Fx "Run") + timestamp Since |
| SessionStart (core) | session start | Timestamp (constant) |
| Thrust / Training (Train) | training gains | Events (each training tick pushes) |
| Rebirth* (Rebirth) | rebirth readiness | Events (Thrust / zone changes push). The 5 s loop is analytics only |
| NoRandom / WheelPaidOk (core) | PolicyService result | Event (push when the async result lands) |
| OfflineCash / OfflineAway (Plot) | offline pile | Events (join, claim) |
| Event (UfoEventServer) | live event Until / NextAt | Not in State: RS attributes + Fx "Event", with timestamps the client counts down |
| Leaderstats (core) | Coins column | Written on every push + by the 1 Hz income Fx path |

## Kept on the slow fallback (120 s), by design
- Clock skew between the os.clock gift timer and the os.time `SessionStart`. The 1 s retry covers it; the fallback is a backstop.
- The wheel when a profile's first accrue tick sets `WheelNextAt` without a push. The client is off by at most C.WHEEL.TICK until the next push.
- Any future plug-in field that changes on the clock without calling `F.push` / `F.pushAt`. Add a booking in `F.pushDeadlines` instead of shortening the fallback.

## L23 client polling
- No client file calls the server on a timer. There is no RemoteFunction or InvokeServer anywhere on the client. All server data arrives by State or Fx pushes. VERIFIED (grep).
- Removed polls: the UfoHud landing pencil (1 s, now `U.onState`) and the UfoSocial rank rows (2 s, now attribute and DescendantAdded signals).
- Kept on purpose (local rendering only, no server traffic):
  - The UfoHud 0.5 s countdown and tile draw, the Daily footer at 1 Hz, and the offer rotation.
  - The UfoWheel 1 Hz timer, only while the window is open.
  - The UfoClient 5 Hz goal guide (character raycasts plus guide placement; it needs the character's position).
  - The UfoFreeRewards Heartbeat model turn. It returns at once while the window is hidden.

## Status
- Lune `compile` + `analytics` PASS, and selene shows 0 errors on the changed files. VERIFIED (local).
- Studio behaviour is UNVERIFIED: no Studio session was used for this change. The next Studio selftest should watch the gift Ready flip, the boost end, and the server luck end.
