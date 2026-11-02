---
title: "Keep accessible cues truthful about what the player may know"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-official-static-image-review-with-original-exercise
implementation_tested: false
---
# Keep accessible cues truthful about what the player may know

## Primary source capsules and still

[Santa Monica's accessibility account](https://blog.playstation.com/?p=364812) describes captions, directional information and separately adjustable gameplay audio cues. One [official settings still](Records/References/God-of-War-Caption-Options-Official.jpg) was inspected: settings occupy the left, explanation and a preview the right. No settings, narration or playback were operated. [Xbox's 2023 feature account](https://news.xbox.com/en-us/2023/10/17/xbox-new-accessibility-updates/) describes directional and pitch-based aiming cues in Sea of Thieves. Its relevant section was read; the demonstration was not heard or watched. Neither account establishes SMASH's information policy.

## Original design problem

An alternative cue should communicate the intended information without accidentally promising certainty the underlying game does not provide. A direction indicator, spoken label or aiming tone can expose a target earlier, remain active after the target is unavailable, or identify a hidden object more precisely than the ordinary presentation. This is an information-contract question as well as an accessibility question. It must be designed deliberately rather than discovered after players rely on inconsistent signals.

Write down the fact being conveyed. Examples include an interactable nearby, an interaction currently available, a visible target aligned with aim, or an incoming action requiring a response. These are not interchangeable. A tone for proximity does not necessarily mean activation is possible. A cue for a visible opponent does not necessarily authorize tracking that opponent through a wall after visibility changes.

## Worked SMASH cue review

Take a hypothetical audio alternative for an existing visible combat warning. Define its audience, triggering state, useful lead time, directional precision and cancellation condition. The proposal must follow the current action's real state and scoped rules. It must not extend hitstun or modify locomotion merely to accommodate the presentation.

Prepare four future test cases: the warning is visible; the source becomes occluded; the action is cancelled; and the player changes target or camera state. For each, specify what the player is entitled to know under the game's intended rules and which channels should reflect that knowledge. Do not assume that every game needs the same competitive information policy. Document the chosen contract and ask for owner review before an implementation that changes it.

In a cooperative exploration game, a cue might deliberately reveal an interactable even before it is visually noticed. In competitive combat, that same behavior could change tactics. In a horror sequence, a caption may need to communicate an audible event without naming a creature the sound intentionally leaves ambiguous. These are genre decisions, not reasons to omit access support. The aim is an understandable alternative that preserves the intended experience where possible.

## Review meaning rather than copying styling

The inspected settings image demonstrates a configurable information system and a visible explanation area. It does not authorize copying its colors, backgrounds or typography into SMASH. The owner's plain white voice subtitles without a background and protected Theme089 card sizing remain constraints. If an actual access need conflicts with the existing presentation, document the concrete evidence and proposed scoped option rather than silently replacing the approved design.

Review wording too. A caption that states an exact hidden cause can reveal more than a sound that merely suggests a distant impact. A directional marker can imply positional precision beyond what a diffuse environmental sound supports. Decide whether the cue describes an event, a source or an inferred cause. Preserve uncertainty intentionally rather than allowing inconsistent phrasing to decide it.

## Failures and acceptance

Two visually similar failures need different repairs. A cue may still describe the correct event but belong to a previous observer, or it may belong to the correct observer while describing an expired event. Capture the event identity, actor identity, observer and relevant state revision beside the cue's onset and removal. These are proposed diagnostic fields, not claims about the game's current data structures. Do not infer ownership solely because the indicator appears near the right character.

Consider an invented sequence: player A receives a warning about actor B, switches perspective, and then B cancels. If the caption persists, removing it on every camera movement might hide the symptom while also discarding valid warnings. Removing it only when B disappears might miss cancellation while B remains visible. The useful question is which part of the contract invalidates the information and which presentation owner must retire it. A future evaluation should include a still-valid event during the same perspective change as a control case. Otherwise, a fix that suppresses every cue can appear successful.

This lifecycle comparison extends the [earlier invariant-based accessibility guidance](../../../14%20Studio%20Production/Studio%20Practice/Player%20Experience%20and%20Production/08%20Accessibility%20without%20changing%20competitive%20promises.md). It does not replace participant evaluation or establish that any current SMASH cue has the described defect.

Failure signatures include cues surviving cancellation, captions misattributing the actor, a tone continuing across target changes, and important information disappearing when one volume category is lowered. Investigate with actual event and presentation evidence. A missing cue and an inaudible cue are different defects; only listening can establish the latter.

Accept the contract stage when each cue names its fact, audience, precision and lifecycle. Accept usability only after relevant players can interpret it in realistic conditions. Do not label the whole game accessible from a settings list.

Prompt: Compare this alternative cue with the ordinary information channel. Identify the exact fact, audience, precision, onset and cancellation. Test the proposed behavior against visible, occluded, cancelled and changed-target states. Preserve approved UI and current combat rules. Separate information-policy decisions from sound quality, and mark unlistened audio and untested usability explicitly.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Preserve essential information across access needs and game modes](11%20Preserve%20essential%20information%20across%20access%20needs%20and%20game%20modes.md), [Make assistance boundaries understandable in racing and simulation](18%20Make%20assistance%20boundaries%20understandable%20in%20racing%20and%20simulation.md), [Preserve expressive text while making its meaning accessible](43%20Preserve%20expressive%20text%20while%20making%20its%20meaning%20accessible.md), [Test accessibility settings as combined interaction states](46%20Test%20accessibility%20settings%20as%20combined%20interaction%20states.md), [Treat spectator and replay presentation as an audience-specific state handoff](69%20Treat%20spectator%20and%20replay%20presentation%20as%20an%20audience-specific%20state%20handoff.md)
