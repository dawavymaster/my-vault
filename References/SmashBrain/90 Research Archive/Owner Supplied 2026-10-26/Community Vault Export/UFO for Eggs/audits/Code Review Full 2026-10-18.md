> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Code Review Full 2026-10-18 (roblox-reviewer, read-only; saved by the coordinator, condensed)

Scope: `.tools\UFOForEggs\*.luau`.
- Read: the server, its plug-ins, and the Act paths.
- Not read: UfoConfig lines 465-1554, UfoGuardianServer, UfoEventServer, UfoRunCarry, UfoRunPodium, UfoLoopServer, and most client UI. These were only grepped.

## High
1. **Escape and guardian trust client positions (within budget).**
   - Where: UfoRunPhases.luau:392-430 (R.onEscape, F.escapeSample), UfoSim.luau:105-135 (S.checkEscape), UfoGuardianServer.luau:134.
   - Risk: an exploiter flies straight at max allowed speed and stays outside the catch radius, so they get a guaranteed gate crossing and egg.
   - Fix: evaluate the catch and gate on the swept segment between accepted positions, expanded by the per-packet budget. Tighten SPEED_TOLERANCE and bank refill. Add rejection-rate analytics.
2. **One packet = 7-day universe ban.**
   - Where: UfoServer.luau:1162-1178, 1143-1147, 628-648 (F.cheat), BanAsync ApplyToUniverse=true at 643-646.
   - Risk: an unknown Act kind gives 10 points and an instant ban. Version skew after a publish could ban honest players.
   - Fix: drop unknown kinds and log them, without banning. Ban only on repeated H.Admin from a non-admin within a time window. Consider ApplyToUniverse=false. Add a build/version field to Act.

## Medium
3. **Admin remote is live, guarded only by an allowlist, not IsStudio.**
   - Where: UfoServer.luau:1117-1153, F.resetProfile at 1108-1115, admin IDs in replicated UfoConfig.luau:7-8.
   - Risk: `reset` wipes saves.
   - Fix: gate with IsStudio as well. Make reset a soft reset that archives the old save. Move the IDs server-side.
4. **d.Animals is uncapped and failed saves are silent.**
   - Where: UfoPlotServer.luau:1068-1120, UfoServer.luau:213-224, 253-261.
   - Fix: check the encoded size on save. Warn the player and stop auto-hatch near the limit. Add a selftest.
5. **The income tick walks all animals every second for every player.**
   - Where: UfoPlotServer.luau:181-186, 265, 1824-1836.
   - Fix: iterate d.Active, or cache the total.
6. **Full state push every 30 s for all profiles.**
   - Where: UfoServer.luau:1269-1274, 563-576.
   - Fix: push only on changes or threshold crossings.

## Low
7. F.add / F.spend have no NaN or inf guard (UfoServer 499-512).
8. Non-run egg grants bypass the 10 pending-egg cap (UfoPlotServer 843-862). Enforce the cap in addPendingEgg.
9. The trade replay guard keeps only 40 ids (UfoTradeServer 61, 125-126).
10. The tutorial egg flag is set before the grant succeeds (UfoPlotServer 1445-1448).
11. Top Spenders uses config prices, not the charged price (UfoSocialServer 319-328).
12. Invite inboxes are unbounded (UfoSocialServer 195-199).
13. Mail claim pruning on an empty cache can clear MailGot (UfoSocialServer 135).
14. Admin IDs are in replicated config. This is disclosure only.
15. Two BindToClose handlers have no ordering (UfoServer 1275-1287, UfoRunServer 600).
16. Schema V=1 has no version gate for breaking migrations (UfoServer 136).
17. Analytics spam via Opened/Setting (UfoServer 1156, 666-685).
18. Shout uses raw display names. Check RichText on the client (UfoServer 735, 769; UfoPlotServer 1149).
19. Skip Rebirth by Robux wipes Cash. Make the prompt say so (UfoRebirthServer 56-64, 87-90).
20. Strict typing is in only 8 of about 75 files.
21. Studio harness modules ship live. They are unreachable (they return early outside Studio); exclude them at publish anyway.
22. The installer runs fetched source. This is dev-only.
23. Minor client churn: UfoFreeRewards 68-85 runs per frame; UfoHud 1620 and UfoSocial 223 poll.
24. Fuse counts the whole list before the size reject (UfoFuseServer 79-80).
25. Group ID mismatch: UfoFreeRewardsServer:20 uses 33045014 vs C.GroupId=0 (UfoConfig 319).

## Verified clean
- Receipts are idempotent. Session locking is solid. The harness is unreachable live. Act inputs are validated. Outcomes are decided on the server.
- Trades are two-phase. Saves go through UpdateAsync with retries. Per-player cleanup is in place. No secrets were found.
- Feature flags skip disabled plug-ins.

## Pre-publish checks
- No UfoTest in the live ServerStorage.
- The Trade, Profile and Loop flags are consistent.
- Every product has a handler and the right Kind (Spins3 and Spins9 = WheelSpins).
- Fix item 25.

## Fix status (security coder seat, 2026-10-18, commit d460077)
Lune: `secfix` suite (5 checks: swept jump caught, control missed, no-miss on a far jump, admin/build config) PASS; guardian_sim + fixA + analytics PASS. check.ps1 red only from another seat's uncommitted Candy guardian/RecSpeed balance (`content` lunge Candy, `zone_guardian_sim` Candy Hyper) and sfx_lint; neither touched by this seat.

1. **High 1 (escape swept catch): FIXED (d460077).** The guardian catch now sweeps the real previous server sample (`S.guardianStep` prevPlayerIn, `rec.lastPlayer`), so a packet that jumps the player past the guardian inside the budget is caught. The gate was already swept on accepted segments (`S.gateCrossed`). Lune: secfix. Not done: tightening SPEED_TOLERANCE 1.12 and BANK_MAX: DEFERRED (honest-play feel; needs playtest rejection telemetry, `EscapeRejected` analytics already exist).
2. **High 2 (instant universe ban): FIXED (d460077).** Unknown Act kinds are dropped and logged (`UnknownAct`, no points). Admin abuse bans only at `C.ADMIN_ABUSE` = 3 strikes in 600 s. Build field: client sends `Act("Build", C.BUILD)` once, `BuildSkew` analytics only. Keeping `ApplyToUniverse = true`: WONTFIX (one place; a ban must hold across it). Studio selftest updated (strikes, no ban on 1-2) - UNVERIFIED in Studio so far.
3. **Medium 3 (admin remote): FIXED in part (d460077).** Reset now archives the old save (`UfoArchive_v1`) before replacing it. Live admin still needs both locks (C.IsAdmin AND SERVER_ADMINS); IsStudio-only was not added because owner allows admin in Studio. Moving the admin IDs out of replicated UfoConfig: DEFERRED (owner decision; disclosure only per item 14).
4. **Medium 4 (d.Animals uncapped): FIXED in part (d460077).** P.hatch refuses past `C.ANIMALS.CAP` (200): the egg stays Growing and the player is told (30 s throttle). Encoded-size check on save: DEFERRED (200 animals is far below the DataStore limit). No selftest yet: UNVERIFIED.
5. **Medium 5 (income tick): FIXED (d460077).** `P.incomeOf` walks d.Active. Same sum.
6. **Medium 6 (30 s full push): DEFERRED.** The 30 s push drives time-based view fields (gift timers, server luck, rotations). Changing it needs an audit of every time-driven field; a silent stale view is worse than the cost.
7. **Low 7 (NaN/inf): FIXED (d460077).** `sane()` guard in F.add / F.spend; Studio selftest line.
8. **Low 8 (pending cap): FIXED (d460077).** Non-run grants respect `C.RUN.PENDING_EGG_CAP`; run eggs keep their boarding check.
10. **Low 10 (tutorial flag): FIXED (d460077).** Flag set only after addPendingEgg succeeds.
19. **Low 19 (Rebirth prompt): PARTLY FIXED (d460077).** Rebirth panel note now says "Rebirth and Skip both reset your Money and Thrust!". The Roblox purchase dialog text comes from the Creator Hub product description: OWNER ACTION (WONTFIX in code).
24. **Low 24 (fuse count): FIXED (d460077).** Count stops at NEED + 1.
25. **Low 25 (group id): FIXED (d460077).** `C.GroupId = C.GROUP_ID` (33045014); FreeRewards reads it, no hard-coded copy. Side effect: Social's group claim is on if its feature is on (owner's group).
9. **Low 9 (trade replay): FIXED (uncommitted, guards seat).** d.TradeIds = {[id] = expiry}, 30-day window, 200-id cap (soonest expiry dropped, d.TradeFloor raised); records older than the window or at/below the floor are refused, never replayed. Lune: guards. Studio selftest line added - UNVERIFIED in Studio.
12. **Low 12 (invite inbox): FIXED (uncommitted).** Inbox entries carry the send time; cap C.InviteInboxCap (default C.InviteCap 20), oldest dropped, the sender gets a toast. Lune: guards.
13. **Low 13 (mail prune): FIXED (uncommitted).** MailGot forgets only surely-expired claims (cache Ends or id post time + 15 d), never because the cache misses them; bounded 64 (never a live claim). MailBox post drops expired then reward-less mails; 20 live reward mails = post refused. Lune: guards.
18. **Low 18 (RichText names): FIXED (uncommitted).** U.esc (UfoUI) escapes < > & " '; every toast and each rainbow-shout character is escaped. Lune: guards. In-game look UNVERIFIED.

## Fix status round 2 (security seat, 2026-10-18)
Check: `local\check.ps1` CHECK PASS (selene 0). Studio selftest `PASS 533` on Ufo For Eggs (VERIFIED, play stopped, save sent). Console: no errors from UFO code (only external asset-permission and UIBlox warnings).
Commits: 42a56c1 (save, admin, auto-hatch, selftests), 3ad0c0e (guards).
- **M4 encoded size: DONE.** `C.SAVE` WARN 60% / REFUSE 95% of the 4 MB limit; near = warn + Auto Hatch pauses (`F.saveFull`); over = write skipped, last good save kept. Lune selftests in `save`/`secl`.
- **L14 / M3 admin ids: DONE.** Ids live in server-only `ServerScriptService.UfoAdmins`; `C.Admins` is empty on the replicated config. Two locks kept. Install.luau maps the new file. Live-server admin check: UNVERIFIED (selftest did not test a live admin).
- **L15 BindToClose ordering: DONE** (`C.SAVE.CLOSE_WAIT`). UNVERIFIED in a live shutdown.
- **L16 schema gate: DONE.** `C.SchemaGate` + `F.MIGRATE`; newer saves are never written.
- **L9 trade replay guard by time: DONE** (Lune `guards`).
- **L12 invite inbox cap: DONE** (Lune `guards`).
- **L13 mail prune guard: DONE** (Lune `guards`).
- **L18 RichText escape: DONE** (`U.esc`, Lune `guards`).
- **M6 push and L23 client polling: NOT IN THIS COMMIT.** Not verified in the tree; the push/client seat's changes were not found in these commits. OPEN.
- **L11 Top Spenders actual price, L17 analytics throttle: NOT IN THIS COMMIT.** Not verified in the tree. OPEN.
- Selftests for M4, L8, L10: DONE in Lune (`save`, `secl`). Studio selftest not extended.
- SPEED_TOLERANCE: skipped by owner's instruction.

## Fix status correction (coordinator, 2026-10-18 13:05)
M6 (change-driven push), L23 (no client polls), L11 (Top Spenders uses the live price) and L17 (analytics throttle) ARE in HEAD: 42a56c1 (server parts) + 20e5753 (client parts). Marked FIXED. CHECK PASS. Studio selftest 533 was on 42a56c1.
