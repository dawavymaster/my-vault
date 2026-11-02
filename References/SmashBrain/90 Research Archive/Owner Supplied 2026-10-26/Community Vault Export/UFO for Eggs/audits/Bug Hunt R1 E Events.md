> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
updated: 2026-10-23
---
# Bug Hunt R1, area E: events, retention, social, feedback, notifications, analytics, leaderboards, wheel, offline, helper

Hunter: read-only, code reading only (no Studio, no Lune run). Every row is **UNVERIFIED** (read from code, not replayed).
Files read in full: UfoEventServer, UfoEventFx, UfoSocialServer, UfoSocial, UfoFeedbackServer, UfoNotifyServer, UfoNotify, UfoWheelServer, UfoWheel, UfoHelper, UfoHelperSim, UfoHelperConfig, UfoHelperClient, UfoHelperUI, UfoAlive, UfoRunPodium. Read in part: UfoHud (event block 1335-1810, welcome-back, limited card), UfoServer (analytics 420-640, F.give, F.view, leave path), UfoPlotServer (offline, F.give, addPendingEgg), UfoPlot (Offline card), UfoWorldBuilder (board layout), UfoConfig (EVENTS, WHEEL, RETENTION, NOTIFY, Leaderboards).

**Result: 0 HIGH, 0 MED.** 10 LOW rows below. Nothing found that loses or duplicates progress or money in a normal session.

## Findings

| # | Sev | file:line | Exact trigger | What goes wrong | Confidence |
|---|-----|-----------|---------------|-----------------|------------|
| E1 | LOW | UfoAlive.luau:593-594, 702-709 | A Legendary+ animal model is added to `Runtime.Animals` many times in one session (re-equip, other players' pets joining and leaving, streaming a pen out and back in). | `tryAura` adds `{m, e}` to `auraList` every time. `m.Destroying:Once` only clears `auras[m]`, never the `auraList` row. Dead models (plus their emitters) stay referenced forever, and the 0.5 s `refresh` loop walks a list that only grows. Slow leak. Becomes MED if streaming re-creates the models often (ASSUMED, not checked). Fix idea: remove the row in the `Destroying` handler and when `a.m.Parent == nil`. | 80 % the code leaks, 40 % it matters in a real session |
| E2 | LOW | UfoSocialServer.luau:246-251, 239-244 | A brand-new account joins through a URL that carries `launchData=inv:<anyUserId>`. | `S.joinRef` trusts `LaunchData`, which the joiner can write. The new account gets `InvitedBy = <anyUserId>` and a free C.InviteReward, and that user's inbox gets a reward (capped at C.InviteCap = 20). The platform field `ReferredByPlayerId` is trustworthy, `LaunchData` is not. Still needs a fresh account each time, so the same alt-farming as a real invite. Fix idea: use only `ReferredByPlayerId`. | 75 % |
| E3 | LOW | UfoNotifyServer.luau:61-77, 107-110 | Player leaves server A with a free spin due in 1 h, then joins server B and keeps playing. | The "still offline" test is `Players:GetPlayerByUserId` on server A only. When the spin is due, A sends the Open Cloud notification to a player who is online in B, and burns his 1-per-day slot. Also per-server `N.sent`, so two servers can each send. | 70 % (needs the keys and message ids filled, MSG = 0 today so inert) |
| E4 | LOW | UfoNotify.luau:16-24 | `CanPromptOptInAsync` errors (network blip) the first time the prompt is due in the Lobby. | `can` stays nil, the code still sends `NotifyShown`, and the server sets `d.NotifyShown = true` for good. The opt-in prompt is never shown to that player. Fix idea: only send `NotifyShown` when `okC` is true. | 80 % |
| E5 | LOW | UfoFeedbackServer.luau:192-194, 214 + UfoSocial.luau:565-574 | Player taps Send, the report is reserved (`f.N + 1`), and ANY State push reaches the client during the filter and DataStore wait (about 1 to 3 s). Then the filter or DataStore fails. | The client sees `Left` drop, clears the draft and closes the form. The server then refunds the slot and says "Couldn't send. Try again soon!", but the typed text is gone. Success path is fine. Rare: needs a store or filter failure plus a push in the window. | 60 % |
| E6 | LOW | UfoHelper.luau:141-163, 174-179 | Server crashes (no `onLeave`) or the player rolls back to an autosave taken after the offline credit but before a leave. | `creditOffline` pays eggs but never sets `h.Seen = now`. `Seen` only moves on leave. After a crash or rollback the next join credits the same stretch again, up to OFFLINE_MAX_TRIPS = 6 eggs. Needs a crash, so not farmable on demand. Fix idea: set `h.Seen = now` at the end of `creditOffline`. | 55 % |
| E7 | LOW | UfoSocialServer.luau:480-499 + 474-479 | Player joins and is already in the top 100 spenders. | `SpendRank` and `SpendAmt` attributes are written only by `S.refreshBoards` (first at 8 s, then every 60 s). The "MyRank" row under the spender boards shows "-" for up to a minute after join. | 85 % |
| E8 | LOW | UfoWheelServer.luau:68-75 | Player spins. | The server pays the prize and `F.push` at once, so Cash, the egg badge and the spin count change on the HUD while the wheel is still turning (4 s plus the creep back). Spoils the reveal. UfoWheel only redraws its own window after the spin, the HUD is not held back. Design call. | 50 % it is a problem |
| E9 | LOW | UfoEventFx.luau:199-219, 399-433 | Owner place has no Atmosphere instance, an event starts and ends. | `ensure` creates a default Atmosphere that appears at once at default values (fog pop), and at the end there is no tween back: `finishRestore` destroys it after 2.6 s (fog pop out). Clouds are handled (Cover tween from 0), Atmosphere and ColorCorrection are not. | 40 % (depends on the real Lighting, not checked) |
| E10 | LOW | UfoSocialServer.luau:137-149, UfoConfig.luau:384-390 | Any exploiter reads `ReplicatedStorage.UfoConfig` on the client. | `C.Codes` (every code, with rewards and end dates) and `C.OnlineTrack` are in the shared config. Today both codes are public, so no harm. Any future secret or influencer code is readable. Also `Act ClaimOnline(i)` still works on the server although no UI opens the Online window (UfoSocial.luau:219 is never opened), so a client can claim that hidden daily track (IncomeMin up to 10 min, a Cash boost, one Farm Uncommon egg). Server checks the played time, so it is time-gated, but it is a path the owner dropped from the UI. | 85 % the exposure is real, 30 % it is unwanted |
| E11 | LOW | UfoSocialServer.luau:320-329 + UfoServer.luau:477-483, 445-452 | Player taps Claim group, leaves while `IsInGroupAsync` yields. | The handler goes on and calls `F.custom(p, "GroupClaimed")` for a player already gone. `F.custom` only checks `typeof(p) == "Instance"`, so `anAllow` re-creates `F.anThrottle.used[p]` after `funnelForget` cleared it, and the strong key pins the Player until the server closes. One small table per leaver, only on this path. Fix idea: `if not p.Parent then return end` after the yield. | 65 % |

## Hard checks (what I looked at, so round 2 does not redo it)

1. **Connections.** UfoEventFx (RS attrs, ArchBoard, Heartbeat start/stop), UfoAlive (tags, ChildAdded, Heartbeat), UfoSocial (rank attrs, `workspace.DescendantAdded`), UfoWheel (per-spin RenderStepped, disconnected in `finish`), UfoHelperClient (Heartbeat): all session-long on purpose or cleaned. UfoSocial slider connections go with `track.Destroying`. Only E1 grows.
2. **Remote handlers.** Redeem, ClaimOnline, ClaimMail, ClaimGroup, ClaimInvite, ClaimEventEgg, ClaimLimited, Spin, HelperUpgrade, Feedback, NotifyShown: types and ranges are checked, cooldowns are set (F.cooldown), `ClaimLimited` has a busy flag, `Feedback` reserves its slot before the first yield. No double-claim path found, including two quick taps on the limited claim (marker "p" then "g" in the DataStore, stock given back on every failure).
3. **Yields re-checked.** `limClaim` re-checks `profiles[p] == d`, `d.Limited == L`, storage and the week after each store call. `ClaimGroup` re-checks `GroupClaimed`. `checkInbox` re-checks `profiles[p] == d`. OK except E11 (analytics only).
4. **Tables keyed by Player.** offlineDue, awayEggs, E.lim.busy, W.last, lbLast (by UserId), FB.busy (weak), inGroupCache (weak): cleared. `N.sent[userId]` is never cleared (tiny, one number per player per server life).
5. **Numbers shown.** Wheel odds come from `C.wheelOdds()` on both sides. WheelNextAt (os.time) vs `U.now()` (server time) differ by well under a second. Event Until / Next use server time on both sides. Limited stock, Feedback Left / Wait, leaderboard values come from the server. OK.
6. **Exit on every failure path.** Limited claim (all `undo()` paths), Feedback (pcall, busy always cleared, slot refunded), EventFx (restore always runs, `restoreNow` on an apply error), Wheel (spin taken first, consolation when the prize gives nothing), Helper (per-player pcall, retry after RETRY_S), event egg claim (tokens refunded when the egg is not added), Event Egg product (returns false so the core refund path runs). OK.
7. **Nil checks.** `S.gui`, `Pod.model`, `Pod.place`, `scanBoards`, `myRankRows`, EventFx `inst()`: guarded.

Also checked and clean: event schedule maths (hash, no-repeat with an odd slot count, weekend BIG slots, hour wrap, `nextAt`), `C.limitedWeek` boundaries, mail pruning (`G.pruneGot` never drops a live claim), inbox write ordering (give, save, then remove; `d.InviteFrom` stops repeats if the removal fails), `C.WHEEL` weights (sum 100), analytics names in this area (all in `F.EVENTS`; funnels Wheel 1-3 exist), Top Spenders week boundaries (Monday 00:00 UTC, label matches), stat board writes (only on change, cleared on leave).

## Owner rules

- Podium: `UfoRunPodium` still loads, but the world has no `Leaderboards.Podium`, so `Pod.refresh` returns at once. Nothing shown. Dead code only.
- Next-event timer: `showNext = false` in UfoHud.luau:1743, label hidden. The server still publishes `NextEventAt`. Not shown.
- Wheel lights: `WH.bulbs` is an empty list. OK.
- Events changing Sky and Lighting in UfoEventFx is the standing OWNER EXCEPTION (DECISIONS line 124), restore is exact and verified in code. Not a bug.

## Not reachable, so not counted

- UfoSocial Online window (`T.onlineSec` counts from the last State, the server ticks Sec in 10 s steps, so a Claim button could show up to 8 s early). The window is never opened, so no player sees it.
- UfoRunPodium (see above).
