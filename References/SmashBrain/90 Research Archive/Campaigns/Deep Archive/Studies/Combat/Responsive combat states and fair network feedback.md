---
title: Responsive combat states and fair network feedback
tags: [research, combat, networking, responsiveness, fighting-games, roblox, design]
date: 2026-10-14
---

# Responsive combat states and fair network feedback

Related: [Combat readability and camera feedback](Combat%20readability%20and%20camera%20feedback.md) · [Moveset identity and mastery](Moveset%20identity%20and%20mastery.md) · [Owner preferences](../../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Media candidates](../../Records/combat_craft_media_candidates.json)

This is a research and design study, not an implementation report. No live scripts, animations, networking configuration, or combat rules were changed or playtested. The proposals below need comparison with current Studio code before any authorized implementation. They preserve the owner's rule that **only G abilities may stun or knock down**. X, C, V, and ordinary attacks must not acquire microstun, forced stagger, forced recovery, immobilization, or knockdown disguised as cosmetic polish. Previously approved basic-punch slowdown is outside this research scope; this note neither removes it nor extends it.

## Evidence and transfer boundaries

Riot's Kevin Lee distinguishes hit-registration correctness from presentation clarity. His 2020 VALORANT article describes an immediate local firing presentation followed by authoritative hit confirmation, and explains why the frame showing a tracer can differ from the simulation frame that evaluated the shot. This is a useful diagnostic distinction, not evidence that SMASH uses VALORANT's simulation, pose rewind, or hit-confirmation implementation. [Primary article](https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/)

Riot's netcode discussion describes the responsiveness benefit of client prediction and the reconciliation problems when client and server disagree. Its historical shooter architecture, tick targets, and lag compensation are reference material rather than Roblox requirements. A feature being described in another engine does not make it a supported configuration switch here. [Primary netcode article](https://www.riotgames.com/en/news/peeking-valorants-netcode)

Roblox documents RemoteEvents as one-way asynchronous communication, RemoteFunctions as request-response calls that yield, and UnreliableRemoteEvents as a tradeoff that gives up reliability and ordering for suitable noncritical or frequently changing data. The documentation also makes server verification central to deciding whether requested gameplay outcomes are valid. These facts establish available communication categories, not the current project's architecture. [Official documentation](https://create.roblox.com/docs/scripting/events/remote)

The remaining sections are original design analysis and proposed review exercises. They do not summarize unseen GDC talks. The candidate list includes the official NetherRealm rollback talk and other engineering presentations for later full viewing; their metadata and descriptions were checked, not their complete contents.

## Define the chain from intention to result

A player experiences one action, but a production team has several different events to coordinate. The button is pressed; the action becomes eligible; a request is accepted or rejected; an animation begins; an attack becomes dangerous; a target qualifies; damage resolves; feedback appears; the attacker becomes ready for the next intended action. Treating all of those as one timestamp makes faults hard to locate. A delayed impact sound and a delayed attack acceptance can feel similar while needing completely different fixes.

For a proposed review, write a short event ledger for one move. Record input reception, local presentation start, authoritative action acceptance, active interval, confirmed contact, end of the attacker's commitment, and presentation cleanup. These are diagnostic labels, not instructions to add a new service. Where events are observed on different machines, state their clock domains and synchronization method. Subtracting unrelated wall clocks produces a precise-looking number with no reliable meaning.

Separate the input's meaning from its visual expression. A rejected cooldown request may receive a restrained UI acknowledgement without beginning a convincing damaging swing. A valid local swing may begin before a network result exists, but its contact marker should not announce a successful hit that has not been established. A confirmed hit can produce emphatic feedback without taking control away from the defender. Each signal should tell the player something true about the current stage of the action.

## Make the state model small enough to reason about

Startup, active time, and recovery are useful descriptions of the **attacker's own move commitment**. They do not authorize hitstun on a target. Startup establishes the intent and allows the attack to develop. The active interval defines when the attack can qualify for contact. Recovery describes when this particular action has finished and what the attacker is allowed to do next. Movement, aiming, defensive options, and follow-up attacks may have different permissions; a single universal busy flag can conceal those distinctions.

For future design review, create a permission table rather than a collection of exceptional conditionals. For every state, describe which requests are accepted, buffered, rejected, or allowed to replace the current action. Include death, respawn, equipment changes, cinematic participation, and an interrupted G sequence. Make entry and exit conditions explicit. If two systems both decide when the player becomes available, investigate ownership before adjusting blend durations or adding another timeout.

A state's name is insufficient evidence of behavior. A state called reaction can still suppress input, override velocity, anchor a root, or continually replay a pose. Review the actual consequences. Under the owner's rule, an ordinary hit reaction should be a cosmetic contribution compatible with movement and control, or should be omitted if the existing rig cannot support it cleanly. Renaming a lock to impact emphasis does not make the lock acceptable.

## Use buffering to remember intent, not invent it

A bounded input buffer can help a player whose request arrives near the end of an eligible transition. It can also create unwanted attacks after the player has changed plans. The design therefore needs an expiry policy, a replacement policy, and a clear definition of eligibility. A recent explicit request should not become an indefinite promise to attack whenever the system eventually finds a free moment.

Consider three cases separately: a tap during a short existing recovery, a held button, and repeated taps during a long unavailable period. They express different intentions. In a proposed experiment, compare a single remembered tap with an unbounded queue and observe whether players can predict the next action. Reject the queue if it executes stale commands after movement changes, death, a cinematic, or a target disappearing. Clear ownership should decide exactly when remembered input is invalidated.

Do not choose a universal buffer duration from a tutorial. The appropriate window depends on the action's commitment, animation timing, device input, defensive system, and measured behavior. First establish whether missed requests come from input sampling, state eligibility, UI focus, networking, or animation suppression. Increasing the buffer can hide some symptoms while making deliberate spacing less dependable.

## Preserve force without freezing the player

Perceived weight can come from acceleration into contact, a clear striking silhouette, coherent impact direction, a sharply timed sound, and visible follow-through. It need not come from stopping the defender's controls. For ordinary attacks, a compact torso response can acknowledge contact while the root continues the player's commanded movement. If this creates impossible twisting on a particular rig, prefer a simpler flash and sound over a full-body flinch that interrupts locomotion.

Presentation timing and gameplay timing must be distinguished explicitly. A stylized animation accent may hold an illustrated-looking pose briefly, but it must not delay accepted movement, attack eligibility, authoritative contact, or required warning information. Even a visual hold can become harmful if it conceals what the controlled body is doing. Test whether the player can still understand their position and next action during the accent. There is no blanket recommendation to add hit-stop.

For G, the allowed control restriction still needs a finite and owned lifecycle. Identify who is participating, when the cinematic begins, how it ends, and how control returns if either participant disappears. Bystanders should not inherit a participant's camera, movement restriction, or visual blackout merely because an ultimate is happening nearby. The spectacular sequence and the gameplay contract must describe the same participants.

## Distinguish local response from remote smoothing

The local player wants an immediate, stable relationship between input and action. A remote observer wants a comprehensible depiction of another player's motion. Those are related but different goals. A smoothing adjustment that makes a distant character look less jittery can make local steering feel delayed if applied indiscriminately. Review separate layers before treating all motion as one interpolation problem.

As an original architecture exercise, classify every visible transform by ownership: current authoritative state, locally predicted presentation, remote interpolation, authored cinematic placement, or a cosmetic effect offset. A foot that drifts may come from competing root owners rather than a bad walk cycle. A sword that misses may come from a delayed remote pose rather than the damage test. The classification helps the team decide what to inspect without prematurely rewriting animation assets.

When disagreement occurs, distinguish a small presentation correction from a meaningful gameplay correction. A hidden smoothing layer should not make an actor appear inside a wall or show an attack from a position the rules never accepted. Large discrepancies need an explicit policy and reproducible diagnosis. It is better to recognize an exceptional correction than to smear the character through several implausible positions and call the result smooth.

## Telegraphs must survive the whole delivery path

A startup gesture is only useful to a defender if it arrives while a response is still possible. The authored warning duration, network delivery, interpolation, frame presentation, visual clutter, and the response's own commitment all contribute to the usable opportunity. This does not imply a simple subtraction formula can certify fairness. It means testing the final experience at the defender's screen rather than timing only the animation file.

For a proposed test, use an attack with an unmistakable directional setup. Compare the attacker's recording, defender's recording, and accepted contact records. Ask whether the defender could identify the direction before contact, whether an eligible response was available, and whether the final visual result matched the accepted state. Then vary distance and viewpoint. A warning visible from directly ahead may disappear behind the attacker's torso from an oblique angle.

Do not solve uncertain outcomes by quietly enlarging invisible hit volumes or extending active time. That can improve the attacker's apparent consistency while making the defender's failures harder to explain. Any tolerance should be bounded, documented, and tested from both sides. Likewise, copying a shooter rewind technique into melee without considering continuous movement, pose data, state history, and simultaneous attacks is a design and engineering change, not a polish shortcut.

## Give events an identity and an expiry

A useful proposed event record identifies the actor, current life or spawn instance, action instance, action type, phase, and accepted result. The exact implementation belongs to the existing codebase, but the reasoning is general: a repeated message should not create a second impact, and an old result should not attach to a newly spawned character that happens to reuse a player identity.

Treat audiovisual presentation as a lifecycle with a beginning, an update policy, and an end. A missed or late cosmetic update should not leave a permanent beam, camera impulse, sound loop, or movement restriction. For optional continuous decoration, a lossy channel may be appropriate after verification. Essential state transitions and authoritative outcomes need a delivery design consistent with their importance. The Roblox communication categories cited above are options to evaluate, not a prescription to put every combat event on one remote type.

An effect should also know what remains meaningful when it arrives late. A confirmed damage change may still matter; a long startup flourish played after contact may mislead. A useful design exercise is to list which presentations can be shortened, skipped, or replaced by a concise confirmation when their context has expired. Do not replay obsolete anticipation as though the attack is beginning again.

## Build evidence that can distinguish root causes

Test one representative move before expanding to a whole roster. Begin with stationary participants, then moving participants, then crossing trajectories and competing inputs. Add realistic variation in network delay, jitter, rendering rate, and device input using supported test methods. Record what was configured and what was actually measured. A nominal simulation setting does not prove an exact end-to-end latency on every frame.

For each failed case, preserve a short clip and a small event trace. Classify the failure as intent lost, request rejected incorrectly, visual startup delayed, contact resolved incorrectly, confirmation misleading, cleanup failed, or control restored incorrectly. These categories help route a defect to the right system. They are not proof by themselves; the trace and current code must support the conclusion.

Evaluate frame-time distribution and worst noticeable interruptions, not only average frame rate. Several heavy effects may cause a brief hitch exactly when a defensive decision matters. A scene that averages a healthy rate can still feel unfair at contact. If the hitch appears only when an effect is first used, investigate first-use work separately from sustained emission cost rather than reducing every animation's quality.

The acceptance record should include both a successful ordinary hit with uninterrupted defender control and a G sequence that ends correctly under interruption. Also test death, respawn, target departure, rapid repeated requests, and switching camera modes. These are proposed test cases; none were executed for this note. The research is complete when its boundaries are clear, while implementation quality can only be established by subsequent authorized gameplay testing.

## Targeted long-form follow-up

The official [NetherRealm rollback presentation](https://www.youtube.com/watch?v=7jb0FOcImdg) is 59:38 and is a specialist study candidate. Record the speaker's actual prerequisites and tradeoffs after viewing; do not infer them from the title. The official [God of War combat presentation](https://www.youtube.com/watch?v=hE5tWF-Ou2k), 59:52, is a separate candidate for how camera perspective changes combat design. Full-video viewing and detailed timestamp analysis remain pending. Their value here is a well-attributed research route, not claimed evidence of a finished architecture review.
