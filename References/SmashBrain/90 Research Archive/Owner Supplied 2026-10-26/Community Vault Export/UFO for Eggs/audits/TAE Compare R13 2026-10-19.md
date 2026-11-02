> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: COMPARER (R13)
updated: 2026-10-19
tags: [ufo-for-eggs, audit, tae-compare, first-10-minutes, retention]
---
# TAE Compare R13 2026-10-19 (UFO for Eggs vs Throw an Egg)

Read-only seat (no code edits, no Studio). Baseline = `TAE Compare R12 2026-10-19.md`. Head `a41952f`. Scope = commits since R12 (da7a10c R12 polish, Auto Place, stands any order, objective banner tutorial-only, caught sound stop, pen gate + Equip Slots sign, perf harness, sound preload, zone 9 file side).
Tags: VERIFIED = viewed in a shot or read in a file today. ASSUMED = from a commit/doc. UNVERIFIED = needs Studio.
Shots viewed: V63_1 gate closed, V63_3 gate open, V62_stand, V62_guard_Farm, V62_guard_Dino, ChaseBest_1. The other V62_guard_* read by name only. IMPORTANT: every V62/V63 shot is the OWNER'S late-game profile ($4.3M, 17 slots, Pro Pack ad). There is no fresh-profile first-10-minutes capture newer than R11.
Owner rulings kept: objective banner only during the tutorial; no token HUD (counter line removed); Speed stand in order, Thrust any order; chase = tsunami with instant catch; pen sign is the only pen buy point; no hold step; no Lighting changes; owned UFOs stack walk speed; decorations outside the map. No row below undoes one.

## 1. Area scores (R12 -> R13)

| Area | R12 | R13 | Why |
|---|---|---|---|
| First 5 minutes | 7 | 7 | Ghost, one-message fix and tutorial-only banner are in code (da7a10c, c10e742) but no fresh-profile shot proves them (UNVERIFIED). Farm guardian on run 1 is still the alien mesh (gap 1) |
| Core loop | 7 | 7 | Unchanged; escape side, landing and hatch frames still not captured |
| Animals (look) | 5 | 6 | Guardian now has eyes, teeth, claws (V62_guard_Farm, V62_guard_Dino); pen animals fine in V63. Farm guardian is the wrong creature |
| Animations | 5 | 5 | Gate open animation exists (V63_3); hatch shake/crack/pop and landing still unseen |
| Map | 5 | 5 | Grass still neon lime with hard stud contrast (V62_guard_Farm, V63_3); salmon wall slab unchanged |
| HUD | 5 | 6 | Pen tags no longer sit under Shop/Index, pen signs small and clear (V63_1, VERIFIED). Right column and top banner crowded (gap 10) |
| Menus | 7 | 7 | Thrust window readable (V62_stand) but first card is a Robux upsell (gap 5) |
| Monetization | 6 | 7 | Auto Hatch retired into Auto Place (real value, toggle); Creator Hub text still pending the owner |
| Retention | 6 | 6 | Daily, playtime, wheel, quests, codes, invite exist; no Friend Boost, no clone-style idle loop |
| Events | 6 | 6 | Meteor Shower banner shows (V63_1); no prop frame |
| Juice and sound | 6 | 6 | Collect burst + purchase fireworks + hatch ladder in code; all UNVERIFIED by eye/ear; ids preload clean (135 Success) |
| Performance | 5 | 6 | 4.2 ms avg, p99 6.9 ms at 18.2k parts (VERIFIED, 240 fps cap, desktop only); phone not measured |
| Security | 8 | 8 | Migration, Walk cosmetic, Upgrade funnel unchanged |
| Chase / guardian | 6 | 7 | Eyes + teeth model, every-zone guardian shots, music fade on caught (c8e2885, 19711e8) |

Average (same 13 rows as R12): 6.1 -> 6.3. Lowest: animations 5, map 5, then six rows at 6.

## 2. Top 12 remaining gaps vs Throw an Egg (ranked)

| # | TAE does | We do | Fix | file:line | Fits? | Conf. |
|---|---|---|---|---|---|---|
| 1 | First guardian matches its zone (farm animal in the farm). | V62_guard_Farm: lime alien with magenta eyes in the Farm, the zone every new player runs first. DECISIONS says Farm gets a rooster (Cluckzilla); STATUS zone 9 note: `Guardian_Alien_Mesh` still carries Zone attr "Farm". | Set the alien mesh Zone to ZorbMoon, point Farm at the rooster/goose model, rebuild UfoAssets in Edit, re-shoot V62_guard_Farm. | UfoModelBuilder.luau:317 (Honkzilla), :619 (rooster); UfoConfig.luau:1293 | Yes | high (STATUS) / med (rooster built) |
| 2 | First 10 minutes is a tight scripted ramp (SAE first spawn objective, first egg timer, first hatch within a minute or two). | Pacing is only simulated (first Farm egg median 0.4 min); the last fresh-profile walk-through is R11. All newer shots are late-game. | One fresh throwaway profile run with timestamps: spawn, first train, board, meter, extract, escape, carry, place, hatch, first upgrade. Save shots at each step and log minutes. | UfoClient.luau (objective), UfoConfig.luau:888 (TUTORIAL), :927 (TUTORIAL_EGG) | Yes | high |
| 3 | Landing and hatch are the big beats (TAECHASE_03-09, SAE hatch reveal Silver + Golden). | Landing frames never taken; hatch frames deleted by a cleanup (STATUS EGG FLOW QA2). Reveal ladder is only read in code. | Harness: 4 landing shots (0 / 0.25 / 1.6 / 3.0 s) and 6 hatch frames incl. Legendary slow-mo, keep in Screenshots. | UfoRun.luau (landing), UfoHatch.luau:108-111 | Yes | high |
| 4 | Caught and escape both felt in real play. | Only Lune sims (100 % each) plus a caught shot; Speed L1 escape never played, and the escape pop + RUN! line unseen. | Two Studio runs on a fresh profile: caught at Speed 0, escape after Speed L1; log margin. Check "You are too slow!" and music fade. | UfoGuardianServer.luau, UfoConfig.luau (RecFlight, Pursuit) | Yes | high |
| 5 | Treadmill/Speed shop = plain cash cards in order, Robux is a small alternative on each card (CTSE Treadmill Shop frame). | V62_stand: first Thrust card is "Super Thrust x1.5 / Forever!" at 5 R$, the free Starter "OWNED" is card 2, next card cut off by the arrow. A new player's first card is a purchase prompt. | Put the owned starter first, move the x1.5 boost to a header strip or last card, keep the arrow off the card edge. | UfoStands.luau:138 (row), :157 (order) | Yes | med (CTSE frame not re-viewed today) |
| 6 | Clones: automatic helpers walk eggs past the guardian while you are away from the run (CTSE Manage Clones, clone carries egg, portal timer). This is TAE's idle/retention engine beyond cash. | No equivalent. Income is passive pet cash only; the run needs the player every time. Backlog has no clone row. | OWNER CALL, not code. Light option: "Helper UFO" that auto-runs the lowest owned zone for one egg every N minutes (paid or timer). Needs a loop-change ruling because the loop is locked. | new; UfoRunServer.luau, UfoConfig.luau (TUNING first) | Maybe (loop is locked) | high (TAE has it) / low (fit) |
| 7 | Friend/community pull (more cash with friends in server; invite). | Invite reward exists (UfoSocialServer.luau:238); no Friend Boost on cash, no server-wide goal. | Add "+X % cash per friend in server" (cap) as a HUD pill under Money Boost; server computes from Players:IsFriendsWith. | UfoProfileServer.luau (income mult), UfoHud.luau | Yes | med |
| 8 | Muted lime, soft ground (TAE map frames). | Neon lime grass with hard stud contrast in V62_guard_Farm and V63_3; the red/salmon wall slab is flat. | Lower saturation of the grass part colour only; compare to TAEMAP side by side. Lighting stays the owner's. | UfoWorldBuilder.luau:52 | Yes | med |
| 9 | Phones keep 60 fps and a clean HUD; TAE is played mostly on phones. | Performance measured on desktop only (4.2 ms); no 390x844 or iPad shot of the pen, chase or Thrust window since R11. | `vis fillall` on a low preset, MicroProfiler, and roblox-ui-checker device sweep for pen, Thrust window, chase HUD. | UfoPetWalk.luau:520, :580; UfoVisServer.luau | Yes | high |
| 10 | HUD corners hold a few big tiles (CTSE HUD layout). | V63_1: top banner + offline line + Pro Pack ad + X2 Cash ad + Eggs + Pets + wheel all fill the right column; the Eggs/Pets tiles are clipped at the frame edge. V62_stand is fine, so this may be capture-only. | Re-shoot at 1920x1080 with Studio viewport sized right; if still clipped, move ads under the wheel or collapse Pro Pack after a day. | UfoHud.luau:658 (banner), UfoShop.luau (offer chip) | Yes | low |
| 11 | Auto Hatch upsell sits next to Growing Eggs (CTSE frame). | Pass is now Auto Place (works, toggle in Settings). Creator Hub name/description/icon still say Auto Hatch + Egg until the owner OKs the text. | Owner: approve "Auto Place" / "Eggs place themselves on your plot (toggle in Settings)" and change the icon. | UfoConfig.luau:153, :220 | Yes | high |
| 12 | Events show moving props and tint (GX 27:19). | Meteor banner OK; meteors, Ruby studs, tint never framed. Zone 9 build is file-side only (Studio UNVERIFIED). | Shoot Meteor and Ruby at 1600x900 and 390x844; Studio-build ZorbMoon and shoot its guardian. | UfoEventFx.luau:41, :223-250; UfoWorldBuilder.luau (ZorbMoon) | Yes | med |

R12 rows closed or moved: guardian look (1) partly closed by the face model; tag overlap (2) VERIFIED fixed in V63_1; sign size (3) fixed; Auto Hatch (6) closed by Auto Place; preload (11) done; perf row (9) half done. Rows 4 (carried egg size) and 5 (one ghost message) of R12 are code-fixed in da7a10c but still need a shot (folded into gap 2).

## 3. Flags in the newest shots
Overlap: V63_1 "COLLECT $4.3M" and the player name tag overlap the animals; ads and tiles cramped on the right.
Off-style: V62_guard_Farm alien lime guardian in a farm; magenta eyes brighter than any other thing.
Too bright: grass in V62_guard_Farm / V63_3; Farm sky cyan; yellow antenna glows on the Farm guardian.
Good: Pen signs now small with readable price buttons; Upgrade Pen shows MAX; the gate, fence and pen read cleanly.

## 4. New-player feel vs retention hooks
First 10 minutes: unverified end to end; the code path is complete (banner tutorial-only, one-line ghost, auto hatch, free tutorial egg), so the risk is pacing and the Farm guardian look, not missing features.
Hooks TAE has that we lack: clone helpers (gap 6), friend boost (gap 7). Hooks we have: offline banner, daily + playtime rewards, wheel, quests, codes, events, index, rebirth.

## 5. Owner calls
- Gap 6: do you want a clone-style helper at all? Default: no (loop is locked), log in IDEAS_BACKLOG.
- Gap 11: approve the Auto Place text for Creator Hub. Default: as written.
