---
title: Crowded fights and target ownership
date: 2026-10-24
tags: [smash, studio-methods, combat, targeting, multiplayer]
type: applied-study
source_mode: primary-article-text
implementation: false
---

# Crowded fights and target ownership

This original arena-fighter exercise uses [Riot's historical 2XKO balance discussion](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) as a professional example of studying interacting combat systems. See its short capsule in [Sources](SOURCES.md). SMASH is not assumed to use that game's assist or tag mechanics. The purpose here is to catch failures that a clean two-character showcase cannot reveal.

Every directed move needs a target contract. State when a target is selected, whether it can change during preparation, what makes it ineligible, and what happens when the move loses it. Distinguish a target used for aim assistance from a target granted exclusive cinematic participation. A third player crossing the camera should not accidentally replace an already committed victim unless that behavior is intentional, legible, and permitted by the game rules. Also distinguish facing direction from target identity: rotating the actor does not necessarily mean reacquiring a person.

Create a three-actor board with attacker A, intended defender B, and interfering player C. Begin with C doing nothing. Then let C cross the approach path, stand between A and B, hit A during preparation, hit B during contact, and move behind the camera. Add environmental obstruction only after these relationships are understood. Each case should predict target selection, legal contact, camera ownership, damage eligibility, and exit behavior. A design with no answer for interruption is incomplete even if its successful take looks excellent.

For a hypothetical Spider-Man web pull, ask what the web visibly attaches to and what the gameplay request names. If B steps behind C, should the move fail, hit C, or continue toward B? Each is a possible design, but each requires different visual and rule support. A web that appears to hit C while B moves is a broken explanation. A camera that follows B after the move is rejected is an ownership bug. Do not fix these by silently extending the capture area or immobilizing everyone nearby.

Crowd interactions also change perceived agency. A brief permitted control interruption can become oppressive if independent attackers alternate it. The audit therefore needs a sequence-level view: who can act after each event, whether a new request is accepted, and whether the defender has a meaningful escape opportunity. Preserve the current scoped combat rules rather than resurrecting an obsolete global rule. The worksheet should cite the current rule record and mark potential alternating-attacker lock as a failure to investigate. These notes do not prescribe new live cooldowns or immunity systems.

Review cinematic exclusivity separately from ordinary combat. If a special move temporarily owns two actors and a camera, define which interactions continue around them and how observers understand that state. The design cannot pretend outside players cease to exist. A production packet must specify cleanup on death, respawn, disconnect, blocked placement, and cancellation. It should also specify a graceful failed-start presentation that consumes no unauthorized resources. A rejected move needs a clear result; it must not leave attachments, effects, or a camera waiting for an event that will never arrive.

Failure signatures help assign responsibility. Sudden victim swaps point toward acquisition or stale references. Correct victim identity with a visibly wrong tether suggests attachment or interpolation problems. A crowd that overwhelms the intended warning suggests cue priority. A defender who cannot regain action across separate moves suggests interaction rules. An otherwise correct effect that persists after cancellation suggests lifecycle cleanup. Ask Claude to classify the symptom before editing the most conspicuous animation. More particles and longer hit pauses make several of these failures worse.

Pass when the team can predict all selected third-player scenarios and demonstrate recovery from every tested interruption. Fail when only the uninterrupted cinematic works, when ownership is inferred from whichever object is nearest each update, or when camera and combat state disagree. Keep an explicit unsupported-case list while prototyping; it is more useful than claiming universal robustness. Once implementation exists, record build, actor roles, action order, and evidence for each case. Until then, label the board a proposed test specification.

**Claude production prompt:** Treat this as a three-actor interaction. Write target selection, commitment, loss, interruption, and cleanup contracts. Give competing diagnoses for the observed failure, including a non-animation cause. Preserve current control limits and approved locomotion. Do not make the cinematic more restrictive merely to simplify the implementation. Provide an evidence table with untested cells left visible.

## Related

- [Cue arbitration](09%20Cue%20arbitration%20under%20combat%20load.md) handles multiple simultaneous warnings.
- [UI state contracts](08%20Ability%20UI%20as%20a%20state%20contract.md) explains accepted and rejected actions.
- [Animation contact study](../../../../../02%20R6%20Animation/Studio%20Practice/Animation%20Studio%20Methods/05%20Two-actor%20contact%20and%20target%20contracts.md) handles authored contact after target selection.
- [Index](INDEX.md)
