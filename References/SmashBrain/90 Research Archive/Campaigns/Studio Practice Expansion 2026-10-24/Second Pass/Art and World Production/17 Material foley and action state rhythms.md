---
title: Material foley and action state rhythms
date: 2026-10-24
tags: [smash, audio, animation, materials]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Material foley and action state rhythms

## Primary evidence and limit

The authored [VALORANT arsenal article](https://playvalorant.com/en-us/news/dev/how-the-valorant-arsenal-was-built/) discusses animation patterns that communicate weapon states and audio that reflects direction and surface character. The text informed this study; I did not audition the game's audio. The SMASH event mapping, material families and review exercises below are original proposals, not claims about Riot's exact implementation.

## Give actions a readable rhythm

Foley should make an action legible even when its most detailed visual features are small. Start with the action's meaningful physical states: preparation, load transfer, release, contact and settling. Determine which states deserve sound. A tiny costume movement does not automatically need a separate cue, while a major foot plant may require a clear relationship between picture and sound.

Do not assign one identical impact to every contact. Distinguish what moved, what touched, how much momentum the action suggests and what the surface contributes. A cloth sleeve, armored wrist and heavy boot should not all produce the same bright metallic transient. Equally, material accuracy alone is insufficient: an overly literal quiet recording might fail to communicate an important game event.

Create a short action-state sheet before choosing sounds. Include the actor, visible event, suggested material family, cue purpose, priority and interruption behavior. Label whether each cue is functional information, character identity or ambience. That distinction helps remove decorative sounds when the mix becomes crowded without discarding signals the player needs.

## Map sound to authored motion

For an R6 action, derive contact events from the actual rigid-limb animation and root movement, not a generic assumption that every cycle has evenly spaced steps. Inspect the supporting leg, apparent body weight and foot placement. A sound can exaggerate mass, but it cannot repair a foot that slides across the floor while pretending to be planted.

The approved BZ1 ordinary movement remains the starting point; this research does not authorize replacing it or modifying fliers. When adding sound to an existing clip, identify its actual contact moments and verify the runtime blend behavior. A footstep event emitted during a canceled transition can be as distracting as a visibly twitching leg. Give event ownership and cancellation a deliberate policy.

Separate costume motion from ground contact. A cape settling may follow the body's main beat, while a boot transient sits at contact. Avoid stacking every layer at exactly the same instant simply because a single event marker is convenient. Conversely, avoid arbitrary offsets that make armor sound disconnected from the action. Timing decisions should explain the character's motion.

## Worked character contrasts

Batman moving across a gritty roof can use restrained boot contact, limited equipment motion and a soft cape response. His audio identity should not turn every subtle adjustment into a large mechanical clatter. A decisive landing may concentrate several sounds around the transfer of weight, with a short settling tail. His visual non-glow direction remains intact; audio is not an excuse to add a glowing physical suit.

Iron Man's articulated armor can support small mechanical cues at meaningful changes of state, but a continuous loud servo layer can mask the actual release of an ability. Separate assembly motion, power preparation and discharge. Keep the most informative moment audible and test whether the same cue still reads from the opponent's position.

For Hulk, a heavy stance can carry a different low-frequency impression from Spider-Man's quick redirection. Do not simply lower pitch and raise volume for every Hulk movement. Vary the envelope and emphasis according to the action. Spider-Man's agile contact still needs weight and a readable surface relationship; agility does not mean silent feet sliding between poses.

## Material variation with a purpose

Define a small set of gameplay-relevant surface families before collecting many recordings. Each family should have a clear audible distinction and an explicit fallback for unknown materials. Then create restrained variation within a family to avoid mechanical repetition. Variation should preserve event identity, priority and perceived weight. Randomly selecting radically different recordings can make one surface sound like several unrelated places.

Review a repeated traversal and a single complex action. Listen for accidental double triggers, missing contacts, inappropriate tails and excessively broad random pitch changes. Check transitions between surface families and states. These are proposed listening tests; no audio was generated or listened to for this note.

## Acceptance and Claude direction

Accept only after picture and sound are reviewed together, followed by an audio-focused pass that checks cue meaning and repetition. Record actual tested hardware and settings rather than assuming all speakers behave alike.

“Build the action-state sheet before selecting foley. Align cues to actual R6 contacts, preserve approved locomotion, and separate costume motion from ground impact. Diagnose animation defects directly; do not hide sliding or twitching beneath louder audio.”

Related: [Audible distance](18%20Audible%20distance%20versus%20guaranteed%20warning.md), [Surface contact](16%20Surface-aware%20effect%20contact%20and%20grounding.md), [Moving assemblies](04%20Moving%20assemblies%20and%20ambient%20occlusion.md), [Index](INDEX.md).
