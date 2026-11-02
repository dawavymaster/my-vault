> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
area: security
date: 2026-10-22
auditor: Sonnet (read-only)
---
# Security Review 2026-10-22c
Scope: `git show` of cd94dec (MP fixes, MessagingService gifts), 3a6ddd1 (UfoFeedbackServer), 9b19eba + 2c93d66 (limited stock), 5f02028 (escape grace). Code in `.tools\UFOForEggs`. Nothing was run in Studio: every row is VERIFIED by reading the diff and the called code, not by a play test.

**Verdict: no exploitable hole, no dupe, no client trust gap. Six low/medium hardening rows.** The reference game is not relevant to security, so the "reference does" column is the roblox-security rule.

## Ranked rows
| # | Rule | We do | Fix | file:line | Fits? | Confidence + source |
|---|------|-------|-----|-----------|-------|---------------------|
| 1 | DataStore key <= 50 chars | `F.afterMark` key = `"u"..UserId.."_"..PurchaseId`. A GUID PurchaseId is 36 chars, so 1+10+1+36 = 48 for a 10-digit UserId. A UserId of 11+ digits (or a longer PurchaseId) = key too long -> pcall fails -> `"fail"` -> after-work deferred forever on live (Studio hides it: `STUDIO and "new"`). | Hash or shorten the key (`pid` without dashes = 32 chars), or key by PurchaseId only. Warn once on "fail". | UfoServer.luau `F.afterMark` (2c93d66) | yes | MED. UNVERIFIED: real PurchaseId length not seen live. Source: diff | **DONE 541f7c1**
| 2 | One slot per player, never stuck | `FB.submit` sets `FB.busy[p] = true`, then calls `FB.context` with no pcall. An error there (e.g. a nil `d` field) leaves `busy` true until leave and burns the slot (f.N, f.T not refunded). Only `filter` and `write` are pcalled. | `pcall` the body after `busy = true`; refund + clear `busy` on error. | UfoFeedbackServer.luau `FB.submit` (3a6ddd1) | yes | LOW (only self-harm, can't be triggered by the client: kind/text/device are all validated). Source: diff | **DONE 541f7c1**
| 3 | Bound shared storage | Feedback day key holds up to DAY_CAP 2000 reports; every write is an UpdateAsync that reads and writes the whole value (~0.5-2 MB at the cap). One key = one hot key. 200 alts x 10/day can fill the day and block real reports ("Try again tomorrow"). Limits are per profile, so alts bypass them. | Shard per hour (`d<day>h<H>`), or per-server key + JobId; raise the cap only with sharding. Optional: account-age gate (`p.AccountAge >= 1`). | UfoFeedbackServer.luau `FB.write`, K.DAY_CAP | yes | LOW-MED. Source: diff + DataStore 4 MB value limit (arithmetic, not measured) | **DONE 541f7c1**
| 4 | Dev verbs Studio-only | `feedback:N` reader lives behind `F.testCmds`; the BindableFunction `UfoTest` is created only `if STUDIO` (UfoServer.luau:2147). The metatable `__index` hook is only attached in the same Studio-only table. A client cannot reach it (BindableFunction in ServerStorage). It reads the LIVE store from Studio: read-only. | None. Keep the Studio gate when anyone moves it. | UfoVisServer.luau (3a6ddd1), UfoServer.luau:2147 | yes | HIGH (VERIFIED by reading the gate) |
| 5 | Limited stock cap per UserId | `w<week>_u<uid>` markers are never deleted: one DataStore key per claiming user per week, forever. A player who loses the marker race ("p" left behind) goes stale after 120 s, which is fine. Alts each need 20 eggs home, so stock-draining by alts is slow but possible. | Optional: weekly cleanup is impossible without ListKeys; use one OrderedDataStore-free scheme (marker inside shard value) or accept the growth. Consider an account-age/Stats gate on `ClaimLimited`. | UfoEventServer.luau `E.limMark` (2c93d66) | yes | LOW. Source: diff |
| 6 | Intent hold | `F.storeIntent` blocks a 2nd gift of the same pass to ANOTHER target for INTENT_HOLD_S = 3600 s. If the buyer closes the Robux prompt without paying, the intent stays (is it cleared on prompt-finished? only "after the receipt" is stated). The buyer is blocked from gifting that pass to someone else for an hour, with a misleading toast ("still being sent"). | Clear the intent in `PromptProductPurchaseFinished` when `isPurchased == false`; cut the hold to ~300 s. | UfoServer.luau `F.storeIntent`, `F.intentFree` (cd94dec) | yes | MED (UX, not money). UNVERIFIED: finished-handler not read. Source: diff | **DONE 541f7c1**
| 7 | Validate cross-server messages | `F.giftPingId` accepts only a positive integer. Only game servers can `PublishAsync`, and a fake ping only makes `claimGifts` run a read (GetAsync) for a player who is online; gifts are stored before the ping. `giftClaiming` guards double runs. | None. Optional: ignore the ping when `d.Passes` already holds every pass (saves a read). | UfoServer.luau `F.giftPingId`, `F.claimGifts` (cd94dec) | yes | HIGH (VERIFIED). Source: diff |
| 8 | Escape grace not extendable | See the grace section below. | None. | UfoRunPhases.luau `R.escapeGrace`, `R.chaseNow` (5f02028) | yes | HIGH (VERIFIED) |
| 9 | First launch from anywhere | `PAD_FIRST_N = 1`: the server skips the reach check when `d.Stats.Launches < 1`. The pad is still the player's OWN pad (`R.pad(p)`), the rest of the launch checks stay. Exploiter on first launch can start a run from far away; no gain (no cash, no other plot). | None needed; note only. | UfoRunPhases.luau (5f02028) | yes | HIGH |

## Checked, clean (no fix)
- **cd94dec**
  - Hub spawn: server-side only (`RespawnLocation`, `PivotTo`) and only in Idle/Training, so it never moves a player mid-run.
  - End-state casts: the CAST states carry no client data.
  - Friend Boost: `friendSet` ignores stale refreshes (`friendGen`). The value is never client-written.
  - Gift claim: gifts are given, saved, then removed (a failed save loses nothing). Bundle-aware refund: `UserOwnsGamePassAsync` is pcalled.
- **3a6ddd1 feedback**
  - Kind and device are whitelisted. Text is capped at 800 bytes and 200 chars, with a UTF-8 check and control characters stripped.
  - `FilterStringAsync` (PublicChat) -> `GetNonChatStringForBroadcastAsync`. A filter error = refuse, so raw text is never stored.
  - Limits (60 s gap, 10/day) live in the profile, so a rejoin does not reset them. The slot is reserved before the first yield. Client build is cut to 32 chars.
  - Act cooldown is 2 s. The report adds `U` (UserId) and the filtered text: no PII beyond the UserId (fine for a bug log, note it in any privacy text).
- **2c93d66 + 9b19eba limited stock**
  - A durable marker "p" -> "g" is written before the grant. A crash or rollback to an older save cannot give a second egg (fail closed).
  - Two taps = one claim (`busy`, marker, `profiles[p] == d` re-checks after every yield). Live + store down = refused, never the memory stock. Sharded stock walks to the next shard.
  - `limOf` in-place clean fixes the orphaned-claim bug. Weekly skin ask is saved in the profile and sanitised in `fill` (NaN/inf, unknown skin dropped). The client cannot write it.
  - Receipt after-work runs once: entries leave `receiptUnsaved` and `d.ReceiptPost` before any yield, and the durable marker is set-if-absent.
- Accepted risk (already documented in code): a timed-out UpdateAsync that committed can burn one stock unit, and a crash between "g" and the next save loses that player's claim.

## Escape grace (5f02028): can a client exploit it? No.
- The length is chosen on the server: `R.escapeGrace(d)` reads `d.Stats.Escapes` (server profile). The client only receives `grace` / `cue` for drawing the HOLD cue and camera.
- The chase starts from a server timer (`R.later` -> `R.chaseNow`). It is stamp-guarded to the run and fires once (`run.chased`). A client packet or remote can't trigger it early or delay it.
- In the grace the guardian record is `Emerge`: `Q.step` returns nil. Nothing else counts, but the run still validates every packet (`S.checkEscape`, speed vs `vmax`, packet cap, Timeout). `minTime` (`EscapeTooFast`) is computed from `startAt`, not from the grace, so it can't be shortened by it.
- Max free time is 1.0 s, or 2.5 s for the first 3 escapes ever (`Stats.Escapes < 3`, server-owned; counter increments only on success, UfoRunServer.luau:477). It can't be farmed.
- Residual: `guardianStart` still adds `em.graceExtra` on top, so the guardian is slow after the grace too. That is design, not a hole. UNVERIFIED in play: no Studio run was done.

## Fix table by file owner
| Owner (file) | Fixes | Rows |
|--------------|-------|------|
| UfoServer.luau (core / receipts / gifts) | Shorten `F.afterMark` key (hash or no dashes) and warn once on "fail". Clear the gift intent when the Robux prompt closes unbought; cut INTENT_HOLD_S to ~300. | 1, 6 |
| UfoFeedbackServer.luau | `pcall` the body after `busy = true`, refund on error. Shard day key per hour. Optional account-age gate. | 2, 3 |
| UfoEventServer.luau | Optional: marker cleanup / account-age gate on ClaimLimited. | 5 |
| UfoRunPhases.luau, UfoPlotServer.luau, UfoVisServer.luau | None. | 4, 7, 8, 9 |
