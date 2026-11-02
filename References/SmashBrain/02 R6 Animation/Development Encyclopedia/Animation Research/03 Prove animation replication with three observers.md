---
title: Prove animation replication with three observers
date: 2026-10-17
tags: [animation, replication, diagnostics, r6]
status: researched-production-guidance
implementation: false
---

# Prove animation replication with three observers

## Evidence and the question

An attack can look correct to its performer and wrong to everyone else. That is not automatically a bad keyframe problem. This study designs a three-observer comparison to separate local playback, replicated animation state, and character movement. No multiplayer session or network measurement was performed for this note.

ContextLost’s November 6, 2020 [Animator deprecation announcement](https://devforum.roblox.com/t/deprecating-loadanimation-on-humanoid-and-animationcontroller/857129) explains how legacy proxy calls could create a local Animator before the server’s instance existed. The current [Animator API](https://create.roblox.com/docs/reference/engine/classes/Animator) retains the server-created Animator requirement. It distinguishes animation started by a player’s client on that player’s character from non-player-character animation that must be loaded and started on the server to replicate. Motor6D Transform is separately marked non-replicated in its API; local procedural motion therefore needs its own intentional synchronization design.

The January 2026 [AJU announcement](https://devforum.roblox.com/t/avatar-joint-upgrade-for-physically-simulated-character-movement-is-now-live/4298561) describes a mixed kinematic/physical replication timing limitation. That is a scoped platform report, not a diagnosis for every classic R6 twitch. Record whether the tested rig even contains the relevant mixture before applying that explanation.

## Create three views of one event

Proposed protocol: observe the performing client, the server’s state, and a second client watching the performer. Give the action a unique occurrence identifier. Record the approved action start, character generation, animation asset revision, track priority, requested speed, and whether the view is local or remote. The purpose is to correlate one action across contexts without relying on human guesses about when the player clicked.

The server view is useful as state evidence, but it is not automatically a faithful representation of what another player sees. The remote client has its own rendering, asset readiness, camera, and local presentation code. Preserve all three observations. A single Studio recording cannot certify the other two. If only one client can be run, record the limitation and avoid claiming multiplayer correctness.

Use a neutral test environment and a fixed camera at first. The performer executes a short asymmetric gesture with a visible start and recovery. An asymmetric pose makes mirroring or missing joint motion easier to detect. The observer stands close enough to see the entire character, with no effect bloom or camera shake. Test the animation alone before adding combat movement or VFX.

## Distinguish the replicated quantities

Write down what is expected to synchronize. The character’s world travel, an animation being played, a procedural aim target, and a particle burst are different data flows. A replicated track does not prove that a locally computed head offset is present remotely. A replicated root position does not prove that the intended arm track is loaded. A remote effect can trigger correctly while the pose remains absent.

For each channel, name the sender, receiver, authority, and allowed late behavior. An action occurrence can have a server-approved start while cosmetic interpolation remains client-side. A late observer might begin from a current phase or omit a short expired flourish. The chosen behavior must be documented. Do not recreate a whole attack merely because an observer starts watching halfway through its recovery.

This protocol does not authorize moving gameplay decisions to the animation client. Damage, allowed actions, and G-only control denial remain governed by the existing authority design. Cosmetic synchronization should report what the approved action is doing. It should not treat a client’s animation marker as unconditional permission to damage or freeze another character.

## Investigate failure signatures

If the performer sees motion but both server and observer lack the track, inspect Animator identity and creation before editing the clip. If the server records the intended track but the observer shows a different limb pose, inspect priority, competing tracks, local procedural layers, and asset availability. If all views show the same pose sequence but the feet slide only during travel, investigate the relationship between root motion and support planning.

If only the remote body position appears discontinuous, keep animation and movement measurements separate. Do not compensate by adding opposing hip keys into the source animation. That correction would distort the performer’s clean local pose. Similarly, a remote-only effect delay should not be corrected by moving the authored impact pose earlier for everyone. Fix the channel responsible for the mismatch.

Perform controlled comparisons under ordinary conditions before introducing artificial delay or loss. When network conditions are varied, label the configuration and distinguish configured conditions from measured outcomes. Repeat the same action version and camera arrangement. A different attack, distance, or rig scale in the second test makes the comparison difficult to interpret.

## Respawn and observer entry

Repeat the test after a respawn and after changing the selected character. A cache tied to the old Animator can leave tracks or callbacks pointing to a destroyed model. Use a character generation identifier in diagnostic records so late callbacks cannot be mistaken for the new character’s activity. Also test an observer joining or entering visibility during an ongoing long action, if that scenario exists in the game.

Claude’s handoff should include a compact evidence table: occurrence, viewpoint, expected event, observed event, first divergence, and unresolved cause. Negative prompt: do not declare networking fixed because the initiating player sees a polished clip; do not install a second animation system to compensate for an unexplained replication failure. Acceptance is a documented agreement across the three views for the tested scenarios, with residual gaps stated precisely. It is not a claim of perfect synchronization under all network conditions.

## Related

- [Actual rig contract](01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md)
- [Procedural contributions](02%20Compose%20procedural%20motion%20without%20accumulating%20stale%20poses.md)
- [Track readiness](11%20Treat%20animation%20assets%20and%20track%20caches%20as%20stateful%20resources.md)
- [Interruption matrix](12%20Test%20interruptions%20as%20animation%20state%20transitions.md)
- [Cosmetic intent authority](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/05%20Replicate%20approved%20effect%20intent%20without%20trusting%20cosmetic%20claims.md)
- [Falsifiable R6 benchmark](../../R6%20Production/Mechanics/07%20A%20falsifiable%20R6%20animation%20repair%20benchmark.md)
