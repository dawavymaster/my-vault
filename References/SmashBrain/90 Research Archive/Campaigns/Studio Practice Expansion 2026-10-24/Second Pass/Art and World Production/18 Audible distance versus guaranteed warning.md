---
title: Audible distance versus guaranteed warning
date: 2026-10-24
tags: [smash, audio, fairness, accessibility]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Audible distance versus guaranteed warning

## A documented tradeoff

In [Ask VALORANT number 6](https://playvalorant.com/en-us/news/game-updates/ask-valorant-6/), audio director Peter Zinda explains a 2020 footstep design tradeoff: reliable audibility in noisy conditions was favored over precise distance portrayal through attenuation. He also describes investigating directional complaints using multiple viewpoints. This is historical production reasoning, not evidence of VALORANT's current audio configuration. I read the answer; I did not listen to or test its audio.

## Decide what information a cue owes the player

A sound may communicate presence, direction, distance, identity, urgency or a state change. These jobs are related but not interchangeable. A loud warning can guarantee awareness while giving poor distance information. A physically convincing quiet sound can disappear under the rest of the mix. State the intended job before adjusting attenuation or choosing a more exciting recording.

For SMASH, distinguish an actionable ability warning from decorative power texture. A warning should have a documented relationship to the ability's actual state. It should not imply that a move is ready or nearby when that is false. A dramatic cinematic cue can be deliberately stylized, but the transition back to gameplay must restore consistent information.

The design question is not simply whether a cue sounds realistic. Ask what a player should reasonably understand from it, under which conditions, and what other information supports that understanding. Avoid relying on a barely audible detail as the sole way to recognize a consequential event. Any additional visual presentation must preserve the established game rules and design approval process.

## Build a listening matrix

Create a small repeatable test arrangement with known source and listener positions. Include near, middle and far positions chosen for the specific arena and action, plus front, rear and side relationships. Record the camera and avatar orientations separately if the runtime audio listener may differ. Do not prescribe arbitrary universal distances without measuring the game's actual scale and intended interactions.

Test the cue alone, with ordinary combat, with music and with competing effects. A source that sounds balanced in isolation may become inaudible when several abilities overlap. Conversely, a cue that cuts through every mix can become exhausting or mask more urgent information. Judge the information hierarchy as well as the attractiveness of the sound.

Include walls, doorways and elevation changes if the game implements relevant obstruction behavior. Do not assume that a wall automatically modifies audio simply because it blocks sight. Record what the installed system actually does. If obstruction is absent or deliberately simplified, design the cue language honestly around that behavior rather than describing an imaginary simulation.

## Worked Iron Man warning review

Suppose an existing ability has a preparation phase followed by release. Define the preparation cue as information about that actual phase, not a promise about damage radius. Place an observer at several known positions and ask what they infer: who is preparing, approximately where, and whether the release has happened. Then compare their answers with the event log and recorded views.

If the cue appears too close at every distance, inspect its intended function before changing it. Perhaps the cue is an intentional reliable alert; perhaps it incorrectly collapses spatial information that players need. A correction might involve balancing layers with different jobs rather than making the entire sound quieter. This is a design option requiring implementation and listening tests, not a verified feature of the current sound system.

Now test multiple Iron Man actors. A useful single-source warning can become ambiguous when several identical sources overlap. Consider whether timing, spatial placement and visual confirmation remain understandable. Do not invent additional gameplay permissions or alter ability timing to make the audio demonstration convenient.

## Diagnose evidence, not impressions

When someone reports wrong direction, preserve a short recording and the corresponding actor, listener and camera states. Compare the same event from several positions. A report can reveal an implementation bug, an unclear cue, an unsupported playback setup or an expectation mismatch. Avoid dismissing it because a single developer heard the expected result.

Acceptance should describe the tested conditions and the intended information delivered. Check repeated exposure for fatigue, transitions between gameplay and cinematics, interruption cleanup and concurrent sources. Do not claim universal audibility or accessibility from one headphone test. This note establishes the investigation plan; no mix, hardware or runtime was tested here.

## Claude direction

“Name the information each cue owes the listener. Build near/far, direction, obstruction and competing-sound tests. Separate reliable warning from precise spatial portrayal. Preserve recordings and event state for complaints, and report tested conditions instead of declaring the mix perfect.”

Related: [Material foley](17%20Material%20foley%20and%20action%20state%20rhythms.md), [Perspective VFX](14%20Perspective-specific%20VFX%20dialects.md), [Cutscene scale](15%20Cutscene%20effects%20with%20visible%20cause%20and%20scale.md), [Index](INDEX.md).
