> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 2
area: E (events, retention, social, helper, notify, feedback, Shop flows)
seat: bug hunter (READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R2, area E

Method: code reading of `.tools\UFOForEggs` at HEAD 05ab431, with no Studio and no Lune run. Every row is **UNVERIFIED** (traced from code, not replayed).
Read first: R1 Verified, R1 E Events. Then `git show` of 5d4f720 and e6e3442, plus the files they touch.
Read: UfoHelper, UfoSocialServer, UfoNotify, UfoNotifyServer, UfoWheelServer, UfoFeedbackServer submit path, UfoEventServer (schedule, tokens, limited claim, Event Egg), UfoShop (weekly skin, Pass Bundle, Cash cards, Event Egg tile, redraw key), UfoShopServer (weekly, FirstCash view), UfoUI `U.valueTag`, UfoHud offer chips, and the UfoServer receipt, pass, `F.has`, `F.view` and `F.pushDeadlines` code.

**Result: 0 HIGH, 1 MED, 5 LOW.** The two commits to re-check are sound (section 2). The MED is the Pass Bundle card for a player who owns part of the bundle.

## 1. Findings

| # | Sev | file:line | Exact trigger | What goes wrong | Confidence |
|---|-----|-----------|---------------|-----------------|------------|
| R2-E1 | MED | UfoShop.luau:623-645 (card), UfoServer.luau:1464 (`H.Robux` pass branch, only `F.bundleFull`), UfoConfig.luau:160-161 | Owner fills the PassBundle `Id`. A player owns Coins2x (149) and FastHatch (199) but not AutoHatch (99), and opens Shop > Gamepasses. | The card only hides once all three granted passes are owned. It still shows `<s>447 R$</s>` next to 349 and a "BUNDLE DEAL" ribbon. What the player would actually get is 99 R$ of value for 349 R$. The server sells it anyway, with no partial-owner price or refusal. That is a wrong number on a Robux card, and an overpay by up to 250 R$. Inert today (Id = 0, card hidden). It becomes live the moment the owner sets the Id. Fix idea: hide the card (or strike only the unowned parts) when the sum of the unowned granted pass prices is `<=` the bundle price. | 70 % |
| R2-E2 | LOW | UfoNotify.luau:24 (new in 5d4f720), UfoNotify.luau:17-23 | `CanPromptOptInAsync` keeps erroring. Studio is the likeliest place, and any account where the call throws every time works too. The player is in the Lobby after the first rebirth, with `NotifyPrompt` true. | The E4 fix `continue`s forever. The loop runs again every 2 s, calls the async check again, and `warn`s each time ("opt-in check failed"). No backoff, no retry cap. Console spam in every Studio Play, and a platform call every 2 s for as long as the player is in the Lobby. R1 E4 was "never asked after one blip". Now it is "retried every 2 s without limit". Fix idea: 3 to 5 tries with a growing wait, then send `NotifyShown`. | 75 % |
| R2-E3 | LOW | UfoEventServer.luau:213-236, UfoPlotServer.luau:1970-1972 (the `refunds` exception) | Storage is at cap - 1. The player buys the Event Egg (49 R$). During the prompt a run or Helper egg lands. The receipt arrives with storage full. | `productKinds.EventEgg` returns false and `F.productRefused` pays `max(5, 49/2)` = 24 minutes of income instead of the paid random egg. This is the documented e2e3442 refund-at-cap contract, so not a regression. But the player can hit it, and the consolation is clearly worth less than 49 R$. Every other paid egg (Starter, Pro, packs) now skips the cap (B2). Lead call: let the Event Egg skip the cap too, and drop the selftest that expects the refund. | 65 % it is wanted by nobody, 90 % the code does this |
| R2-E4 | LOW | UfoRewardsServer.luau:173-196 (`ClaimQuest`, `ClaimQuestBonus`), UfoSocialServer.luau:152 (`ClaimOnline`), :193 (`ClaimMail`); UI deleted in fbbd9c9 | An exploiter fires `Act ClaimQuest(i)` and `Act ClaimQuestBonus`. `F.questAdd` still counts progress for every player. They can also fire `Act ClaimOnline(i)` and `Act ClaimMail(id)` (the latter only if an admin posted a mail). | The owner removed Quests, Mails and the Online window, but the server still pays them. Legit players can never see these rewards. Exploiters get a daily income from the Quest and Online tracks. Time and goal gated, so not unbounded. R1 E10 covered Online only. Fix idea: gate the four Acts (and `v.Quests` / `QuestBonus` in the view) behind a `C.Features.Quests` / `Online` / `Mail` flag set false, or refuse them outright. | 80 % reachable, 40 % anyone cares |
| R2-E5 | LOW | UfoShop.luau:948-954 (redraw key), UfoEventServer.luau:152-175 (`E.tick` sets the attr and fires `Fx Event`, no State push), UfoServer.luau:1029-1050 (`pushDeadlines` has no event end) | The Shop is open when an event starts or ends. | The Event Egg tile only appears or disappears on the next State push (any change, else the 120 s fallback sweep). The redraw key reads `RS:GetAttribute("EventId")`, but the key is only evaluated inside `U.onState`. After the event ends the stale tile stays for up to 2 min. A tap is refused by `F.canBuy.EventEgg` before any prompt, so no money is lost. Cosmetic. Fix idea: also redraw on `RS:GetAttributeChangedSignal("EventId")` while the Shop is open. | 70 % |
| R2-E6 | LOW | UfoShop.luau:549-552 | A player opens Shop > Exclusives while the weekly skin is live. | The line says "Back in 6 weeks" (`#ORDER`). The skin returns on its week index + 6, which is 5 weeks after it LEAVES. Next to "Ends in Nd Nh" it reads as 6 weeks gone, and it is 5. The number is not wrong for a kid but it is not true. Fix: "Back in 5 weeks" (`cycle - 1`), or "Comes back every 6 weeks". | 60 % |

Not new, still open from R1 (unchanged, checked in the code at HEAD): E1 (UfoAlive `auraList` grows, UfoAlive.luau:593-594, 702-709), E3, E5, E7, E8, E9, E11 (`ClaimGroup` has no `p.Parent` re-check after `IsInGroupAsync`, UfoSocialServer.luau:333-337, so `F.custom` still pins a leaver). All LOW, none fixed in the commits after 7b67d0a.

## 2. Re-check of the two commits

### 5d4f720 (G5: E2 invite, E6 helper Seen, E4 notify)
| part | verdict | evidence |
|---|---|---|
| E2 `S.joinRef` + `task.spawn` onJoin (UfoSocialServer.luau:240-267) | **OK, one residual** | Only an inviter who is in this server or a friend of the joiner is accepted. `profiles[p] == d` is re-checked after the yield. `ReferredByPlayerId` still works with no check, and the real invite (`PromptGameInvite`, UfoSocial.luau:196) goes to friends, so honest invites still pass. `jdOverride` is test-only. The selftest stubs `IsFriendsWith` on a plain table, which works through `pcall(p.IsFriendsWith, p, lr)`. **Residual (not a regression):** an alt that friends or joins the server of its own main can still pass. The reward is `IncomeMin = 5` and the cap is `C.InviteCap` 20, so worth nothing. The random-victim inbox spam from R1 E2 is closed. |
| E6 `h.Seen = now` in `creditOffline` (UfoHelper.luau:156) | **OK** | It runs after the trips loop and on every path that reaches `h.Away = 0`. A crash or lost release save no longer pays the stretch twice. The early return when `not h.On` leaves Seen alone, which is right (the helper isn't unlocked yet). The leave hook still sets Seen only when the credit was already paid (`due` nil). A leave before the credit keeps the old Seen on purpose. Trips lost to a full storage inside the loop are not retried now. Same as before the fix (`Away = 0` already ended them). |
| E4 `continue` (UfoNotify.luau:24) | **OK for the blip, bad for a persistent error** | Row R2-E2. |
| selftests | OK | `HelperOfflineTwice` could pass vacuously when the first call gives 0 eggs (full storage), but the `h.Seen >= F.now() - 5` check still tests the fix. |

### e6e3442 (Shop: value chips, weekly back-in line, FirstCash pulse, Pro rule, Event Egg comment)
| part | verdict | evidence |
|---|---|---|
| `valueTag` maths (now `U.valueTag`, UfoUI.luau:699-737, moved in U7) | **OK** | Uses the cheapest R$ rate of every Shop SKU that is `U.ready`, and a pack Floor is a guaranteed minimum, so the claim is never inflated. Under 2X gives no chip. A NoRandom player gets no Spins part (matches the server's `packReward` swap). Pro (99) and Starter (49) both come out well over 2X. Chip, Shop ribbon and HUD chip all call the one function. |
| FirstCash +50% (server UfoServer.luau:1233-1245, view UfoShopServer.luau:78, cards UfoShop.luau:814-822) | **OK** | The server scales `IncomeMin` and `Floor` by k and the card shows `incomeCash(IncomeMin, Floor) * k`. The maths is linear, so they match. `FirstCashUsed` is set inside the receipt and survives a reset. The ribbon shows on all four cards, and the server gives the bonus on any CashPack, so no mismatch. |
| FirstCash pulse (UfoShop.luau:70-85) | **OK, one ASSUMED** | A `FirstPulse` UIScale is guarded by `FindFirstChild`, and destroyed on Completed or after 1 s with Reduced Motion. If the card is destroyed by a redraw, the scale goes with it. ASSUMED: `scrollTo` runs 0.05 s after `U.open`, and the section may not exist yet on the very first open, so the HUD chip might land at the top with no scroll and no pulse. Needs a Studio look. Not rated. |
| Pro rule (UfoShop.luau:754-757 vs UfoHud.luau:511-516) | **OK** | Both: Rebirths >= 1 and not bought. The Shop reads `packs.ProPack ~= true`, the HUD `bought(proKey)`. Same for a boolean `true`. Pro now shows next to a live Starter pack in the Shop, matching the HUD. |
| Weekly "Back in N weeks" | LOW | R2-E6. |
| Event Egg comment (UfoConfig.luau) | OK | Comment only. |

## 3. Hard checks (area E, round 2)

1. **Connections.** The new code adds none. `UfoNotify`'s loop has no exit on persistent error (R2-E2). The Shop pulse tween and UIScale clean themselves up.
2. **Remote handlers.** `Spin`, `ClaimLimited`, `ClaimEventEgg`, `ClaimGroup`, `Feedback`, `NotifyShown`, `HelperUpgrade` re-checked: types, cooldowns and busy flags hold. No double-claim path found. The hidden removed-feature Acts are R2-E4.
3. **Yields re-checked.** `limClaim` re-checks `profiles[p] == d` and `d.Limited == L` after each store call. If the week rolls over mid-claim, `E.limOf` swaps `d.Limited`, and the claim undoes with no toast (the player taps again). `S.checkInbox`, `ClaimGroup` and the new invite `task.spawn` all re-check. `Feedback` clears `busy` in every path.
4. **Tables keyed by Player.** Nothing new. `N.sent[userId]` and the E11 `anThrottle` pin are the same as in R1.
5. **Numbers shown.** FirstCash, value chips, weekly skin and the Event Egg odds all use the server's own rule or the same function. The only mismatches are R2-E1 and R2-E6.
6. **Exit on every failure path.** Event Egg receipt (refund path), weekly receipt (`weeklyGrantId` refuses then refunds), limited claim (every branch undoes), Wheel (spin first, consolation on an empty prize). The Weekly Monday flip pushes at UTC midnight + 1 s (`pushDeadlines` default `best`), so the card refreshes. Clean.
7. **Nil checks.** `FindFirstChild("Cash1", true)` is checked. `C.WEEKLY_SKIN.ORDER` is type-checked. `U.valueTag` guards `U.S`.

## 4. Owner rules

Podium, Quests window, Mails window, Money Boost row, next-event timer, wheel lights: no UI path found for any of them. The server-side leftovers of Quests, Mails and Online are R2-E4.
