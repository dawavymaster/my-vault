---
title: K53 Animation replication facts
tags: [research, combat, animation, replication, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K53 Animation replication facts

**Purpose:** what Roblox does and does not replicate about animations, so combat presentation code does not double-play or miss tracks.

## Mechanism: facts from the docs

- The `Animator` is responsible for both playback and **replication** of animation tracks; all replication of playing tracks goes through it.
- In the default model, a client that owns its character can play arbitrary animations on it (the security guide lists "play arbitrary animations and manipulate animation state" among owner powers). Animations a client plays on its own character are visible to others through the Animator.
- `AnimationTrack.Length` is 0 until the animation has loaded.
- `Animator.EvaluationThrottled` signals frames where level-of-detail throttling reused the previous pose; `PreferLodEnabled = false` opts an animator out of throttling.
- Under server authority, animation state is rolled back with the simulation, so cached tracks can become invalid ([K06](K06%20Animation%20under%20server%20authority.md)).
- Animation events fire on the machine playing the track; a parameter string can be attached to each marker.

## Application: consequences for Smash combat

- **Who plays attack animations?** Option 1: the attacker's client plays its own (instant, replicates to others). Option 2: each client plays every fighter's attack locally from server cues (controllable start time, no reliance on replication timing). Option 3: the server plays them (replicates, but starts late for the attacker). Smash today mixes 1 and server `pose()` calls.
- Recommendation: the attacker client plays its own predicted wind-up (option 1), and remote viewers play attack animations from server cues locally with late-start compensation ([K54](K54%20Late-start%20animation%20for%20remote%20viewers.md)). If both happen, the remote viewer sees the replicated track **and** its local track: pick one per move family and stick to it.
- Hit reactions are played by each client from the replicated stun deadline ([K33](K33%20Attributes%20versus%20remotes%20for%20combat%20state.md)), not by the server.
- Never trust that an exploiter's character plays the right animation; gameplay does not depend on it.

## Failure checklist
- Same attack played by both replication and a local cue (double or stuttering pose).
- Gameplay reading animation state from a client-owned character.
- Assuming `Length` is ready on the first frame.

## Sources
- [Animator reference](https://create.roblox.com/docs/reference/engine/classes/Animator) (read description and LOD properties).
- [AnimationTrack.Length](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) (read).
- [Security: network ownership](https://create.roblox.com/docs/scripting/security/network-ownership) (read; owner animation powers).
- [Using animations](https://create.roblox.com/docs/animation/using) (skimmed).

## Evidence limits
Exact latency of Animator replication was not measured; the docs pages read do not specify it.

## Next exercise
In a 2-client test, log on client B the time between a server cue for client A's M1 and the replicated track appearing on A's character.

Related: [K Combat Systems Engineering](INDEX.md) · [K52 Server timeline drives animation](K52%20Server%20timeline%20drives%20animation.md) · [EP04 Replicated animation and local pose correction](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP04%20Replicated%20animation%20and%20local%20pose%20correction.md)
