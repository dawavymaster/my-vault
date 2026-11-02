---
title: K Combat systems engineering
tags: [index, research, combat, engineering, networking]
date: 2026-10-25
---

# K Combat systems engineering (wave 2)

Engineering knowledge for Smash Universe combat: hit detection, netcode, remotes, state machines, physics, animation sync, data and testing. Notes use official Roblox documentation as fact, external engineering articles as primary references, and community posts as leads. The track also reads the exported combat code (`Blender/Cine189`, older than the current tuning). Nothing in the game was changed. All Luau sketches are untested proposals, and each note ends with the exercise that would test it.

**Start here:** [K01](K01%20Combat%20architecture%20map.md), [K02](K02%20Audit%20of%20the%20exported%20M1%20path.md), [K35](K35%20Combat%20state%20machine%20reference.md), [K64](K64%20Combat%20exploit%20checklist.md), [K65](K65%20Claude%20prompt%20pack%20for%20combat%20code.md), [K68](K68%20Combat%20refactor%20roadmap.md).

## Architecture and engine netcode
- [K01 Combat architecture map](K01%20Combat%20architecture%20map.md): before any combat change; which layer owns what.
- [K02 Audit of the exported M1 path](K02%20Audit%20of%20the%20exported%20M1%20path.md): before editing the M1 or Combat.Hit; known risks in current code.
- [K03 Roblox server authority beta](K03%20Roblox%20server%20authority%20beta.md): when anyone proposes engine prediction/rollback.
- [K04 Simulation access and attribute sync](K04%20Simulation%20access%20and%20attribute%20sync.md): when storing combat state in attributes.
- [K05 Instance stitching and predicted effects](K05%20Instance%20stitching%20and%20predicted%20effects.md): when a predicted effect could be wrong.
- [K06 Animation under server authority](K06%20Animation%20under%20server%20authority.md): when caching animation tracks.
- [K07 Choosing a netcode model](K07%20Choosing%20a%20netcode%20model.md): when comparing lockstep, rollback, snapshot and server authority.

## Hit detection
- [K08 Spatial query reference for melee](K08%20Spatial%20query%20reference%20for%20melee.md): choosing a query for a move.
- [K09 Query params configuration](K09%20Query%20params%20configuration.md): setting up filters, CanQuery, margins.
- [K10 Hurtbox model for blocky R6](K10%20Hurtbox%20model%20for%20blocky%20R6.md): when costumes change hittability.
- [K11 Box overlap melee hitbox](K11%20Box%20overlap%20melee%20hitbox.md): building a volume hitbox for a strike.
- [K12 Swept melee hitboxes](K12%20Swept%20melee%20hitboxes.md): fast dashes, carries and dives.
- [K13 Math cone hit tests](K13%20Math%20cone%20hit%20tests.md): the current M1 test, cleaned up and testable.
- [K14 Active windows and multi-hit rules](K14%20Active%20windows%20and%20multi-hit%20rules.md): multi-hit and sustained hitboxes.
- [K15 Hitbox library survey](K15%20Hitbox%20library%20survey.md): before installing any hitbox module.
- [K16 Hitbox debug visualizer](K16%20Hitbox%20debug%20visualizer.md): investigating hit disputes.
- [K17 Projectile hit detection](K17%20Projectile%20hit%20detection.md): bolts, beams-as-projectiles, thrown objects.
- [K18 Area abilities with line of sight](K18%20Area%20abilities%20with%20line%20of%20sight.md): slams, shockwaves, G bursts.

## Latency, prediction and fairness
- [K19 Latency budget for an M1](K19%20Latency%20budget%20for%20an%20M1.md): before changing hitstun, active or parry timings.
- [K20 Predicted presentation with authoritative hits](K20%20Predicted%20presentation%20with%20authoritative%20hits.md): the default client/server split for attacks.
- [K21 Client-reported hits with server validation](K21%20Client-reported%20hits%20with%20server%20validation.md): if a client ever reports hits.
- [K22 Server rewind for melee](K22%20Server%20rewind%20for%20melee.md): lag compensation with a cap.
- [K23 Time sources on Roblox](K23%20Time%20sources%20on%20Roblox.md): choosing a clock.
- [K24 What remote viewers see](K24%20What%20remote%20viewers%20see.md): judging "that hit me from there" complaints.
- [K25 Favor-the-attacker policy table](K25%20Favor-the-attacker%20policy%20table.md): whose screen wins per move type.
- [K26 Rollback ideas that transfer to Roblox](K26%20Rollback%20ideas%20that%20transfer%20to%20Roblox.md): GGPO lessons that apply anyway.

## Remotes and replication
- [K27 Remote delivery guarantees](K27%20Remote%20delivery%20guarantees.md): ordering, throttling and size facts.
- [K28 Combat remote schema](K28%20Combat%20remote%20schema.md): designing combat messages.
- [K29 Token bucket rate limits per action](K29%20Token%20bucket%20rate%20limits%20per%20action.md): spam protection.
- [K30 Validating combat remote arguments](K30%20Validating%20combat%20remote%20arguments.md): type, NaN and context checks.
- [K31 Unreliable remotes for cosmetic traffic](K31%20Unreliable%20remotes%20for%20cosmetic%20traffic.md): aim streams and charge levels.
- [K32 VFX cue replication](K32%20VFX%20cue%20replication.md): sending effects to clients.
- [K33 Attributes versus remotes for combat state](K33%20Attributes%20versus%20remotes%20for%20combat%20state.md): state versus events.
- [K34 Networking library survey](K34%20Networking%20library%20survey.md): before adopting ByteNet, Zap, Blink or similar.

## State machine and combat rules
- [K35 Combat state machine reference](K35%20Combat%20state%20machine%20reference.md): the reference model of states, priorities and transitions.
- [K36 Deadline-based state timers](K36%20Deadline-based%20state%20timers.md): timing states without stale callbacks.
- [K37 Stun stacking and alternation locks](K37%20Stun%20stacking%20and%20alternation%20locks.md): free-for-all lock prevention.
- [K38 Input buffering for M1 strings](K38%20Input%20buffering%20for%20M1%20strings.md): reliable strings at high ping.
- [K39 Cancel windows and action priority](K39%20Cancel%20windows%20and%20action%20priority.md): which action may interrupt which.
- [K40 Invincibility and armor on the server](K40%20Invincibility%20and%20armor%20on%20the%20server.md): i-frames, armor and resolution order.
- [K41 Block and parry resolution order](K41%20Block%20and%20parry%20resolution%20order.md): guard, parry window and parry spam.
- [K42 Combo counter and finisher](K42%20Combo%20counter%20and%20finisher.md): the 4-hit string and 1.1 s pause.
- [K43 Hitstop engineering](K43%20Hitstop%20engineering.md): where hitstop lives in a networked game.
- [K44 Grabs pulls and paired control](K44%20Grabs%20pulls%20and%20paired%20control.md): two-body moves within the 0.35 s cap.
- [K45 Death respawn and mid-move cancellation](K45%20Death%20respawn%20and%20mid-move%20cancellation.md): generations and cleanup.

## Physics
- [K46 Knockback mover choice](K46%20Knockback%20mover%20choice.md): velocity, impulse, LinearVelocity or AlignPosition.
- [K47 Ownership during knockback](K47%20Ownership%20during%20knockback.md): who simulates the victim; Humanoid call rules.
- [K48 Knockback recipes for finisher and G](K48%20Knockback%20recipes%20for%20finisher%20and%20G.md): concrete push and launch code.
- [K49 Ragdoll on blocky R6](K49%20Ragdoll%20on%20blocky%20R6.md): G knockdown ragdolls without accidental deaths.
- [K50 Collision groups for fighters](K50%20Collision%20groups%20for%20fighters.md): body-blocking, flings and cosmetics.
- [K51 Wall and ground impacts during launches](K51%20Wall%20and%20ground%20impacts%20during%20launches.md): launches that stop at walls.

## Animation sync
- [K52 Server timeline drives animation](K52%20Server%20timeline%20drives%20animation.md): the sync contract.
- [K53 Animation replication facts](K53%20Animation%20replication%20facts.md): who plays which track.
- [K54 Late-start animation for remote viewers](K54%20Late-start%20animation%20for%20remote%20viewers.md): late cues without late wind-ups.

## Timing, determinism and data
- [K55 Frame-rate independence in combat code](K55%20Frame-rate%20independence%20in%20combat%20code.md): dt, accumulators and clamps.
- [K56 Determinism limits on Roblox](K56%20Determinism%20limits%20on%20Roblox.md): what can be replayed exactly.
- [K57 Data-driven move definitions](K57%20Data-driven%20move%20definitions.md): the move schema.
- [K58 Move data lint against owner rules](K58%20Move%20data%20lint%20against%20owner%20rules.md): automatic rule checks.
- [K59 Single source of tuning numbers](K59%20Single%20source%20of%20tuning%20numbers.md): cooldown scale and balance edits.

## Testing
- [K60 Pure combat core for unit tests](K60%20Pure%20combat%20core%20for%20unit%20tests.md): testable logic without Studio.
- [K61 Automated combat harness in Studio](K61%20Automated%20combat%20harness%20in%20Studio.md): scripted multi-client scenarios.
- [K62 Network condition test matrix](K62%20Network%20condition%20test%20matrix.md): acceptance evidence under latency.
- [K63 Replay logs and sync tests](K63%20Replay%20logs%20and%20sync%20tests.md): logs, replays and SyncTest-style checks.

## Deliverables
- [K64 Combat exploit checklist](K64%20Combat%20exploit%20checklist.md): before handing off any kit or remote.
- [K65 Claude prompt pack for combat code](K65%20Claude%20prompt%20pack%20for%20combat%20code.md): briefing Claude or helpers on combat work.
- [K66 Combat code review checklist](K66%20Combat%20code%20review%20checklist.md): reviewing a combat diff.
- [K67 Bots on the shared combat API](K67%20Bots%20on%20the%20shared%20combat%20API.md): AI and test bots that obey player rules.
- [K68 Combat refactor roadmap](K68%20Combat%20refactor%20roadmap.md): the order to apply this track, if the owner asks.
- [K69 Source ledger](K69%20Source%20ledger.md): what was read, what is a lead, what was not reviewed.

## Key findings
- Roblox now documents an engine **server authority** model with prediction, rollback and resimulation (`BindToSimulation`, `Misprediction`, `Rollback`). Its own security page still calls it beta, and it needs six workspace-wide settings. Not for the live game yet.
- Reliable RemoteEvents are ordered **across all reliable remotes**, and the engine **delays** excess client messages instead of dropping them. Unreliable remotes drop payloads over 1,000 bytes. Neither is ordered with attribute changes.
- Casts (Spherecast, Blockcast, Shapecast) **skip initial overlap** and return one hit. OverlapParams and RaycastParams gained `IncludeInstances`/`ExcludeInstances`; RaycastParams gained `Margin` and `SizeGradient`.
- `Humanoid:ChangeState` only works from whoever owns the character. The exported knockdown recovery calls it from the server after ownership returns to automatic, so the call is probably ignored. The `Ragdoll` humanoid state is deprecated.
- The exported M1 uses a fixed-age rewind (0.1 and 0.18 s, accepting any sample), a single global rate limit, and an M1 chain tracked on the attacker. That chain cannot stop alternating attackers, which needs a victim-side control budget.

## Gaps
- No video or GDC talk was watched: GDC Vault was in maintenance and the Valve wiki sat behind a bot check.
- Roblox's default interpolation delay for characters is undocumented in the pages read.
- Live scripts were not read; only the older export was.
- Nothing was executed in Roblox.

Related: [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Engineering and Performance studies](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/INDEX.md) · [Networking knowledge](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/INDEX.md) · [Combat design knowledge](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/INDEX.md) · [A R6 Combat Animation](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/INDEX.md)
