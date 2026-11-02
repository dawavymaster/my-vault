---
title: "Animation phase timing when playback speed changes"
date: 2026-10-25
tags: [smashbrain, engineering, animation, timebase, event-timing]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Animation phase timing when playback speed changes

## Evidence and distinct question

A punch is retimed, but its trail still begins after a fixed delay from input, so it arrives during recovery. AnimationTrack describes Speed, TimePosition in seconds and marker signals for authored events. Speed changes affect playback duration. Source: [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack), selected API descriptions read 2026-10-25. These mechanics motivate a phase contract; they do not authorize moving authoritative damage or approved control timing.

## Original timing representation

Keep source clip time, presentation elapsed time and authoritative action time distinct. With constant playback speed, the relationship can be simple. With pauses or speed changes, a single division by one speed value does not describe the whole action. Record the piecewise playback schedule or actual evaluated phase so contact cues can be compared meaningfully.

An authored contact marker can identify a visual beat, while the server separately decides whether an attack is legal. Do not trust a client marker as proof of a valid hit. For visual diagnosis, record when the marker was observed and which activation owned it. A marker from an obsolete track should not emit an impact for a new action merely because the character name matches.

Retiming also changes spacing. Speeding a clip can make a carefully readable anticipation too short, and slowing it can expose an awkward interpolation that looked acceptable at the intended pace. An optimized sample count or runtime schedule must preserve the directed rhythm, not just the total duration. Watch at normal delivery speed before judging isolated frames.

## Contact-relative comparison

Align source and candidate evidence by both action start and the intended contact event. Start alignment shows whether anticipation changed; contact alignment shows whether the strike and recovery shapes changed. Using only one alignment can hide a problem in the other. Never shift all timestamps until the plots look similar without reporting the offset that was applied.

For a hypothetical clip, mark preparation, support establishment, contact and release. Change playback speed only after support establishment in a disposable candidate. Now compare the phase times, foot support interval, fist trajectory and effect envelope. If an effect was scheduled from a fixed input delay, the mismatch should become visible. If it follows the intended authored phase, inspect whether its own lifetime still fits the new recovery.

For a concrete mathematical example, put support at clip time 0.2 seconds, contact at 0.4 and release at 0.8. Play the first 0.2 seconds at 1×, then the remainder at 2×. Contact now occurs at presentation time 0.3 seconds and release at 0.5 seconds. A cosmetic delay fixed at 0.4 seconds is 0.1 seconds late relative to contact. These numbers illustrate the mapping only; they are not proposed SMASH move timings and do not retime authoritative recovery.

Include a pause and resume case. A presentation pause does not automatically mean physics, authority, audio and every effect should pause. The earlier frame-pacing note establishes that separation; this study adds the explicit retimed-clip mapping. A resumed track should not replay every event it already emitted, and a cancelled track should not catch up missed cosmetic beats later.

## Evidence collection limits

Use actual source frame-rate basis and timeline origin. A frame label is not seconds, and two tools may label their first frame differently. Reuse the isolated camera/timebase witness for mathematical conversion checks, but do not confuse those calculations with an actual Eclipse import test. Capture actual destination phase behavior when implementation is authorized.

Sampling should include interior support and contact-sensitive intervals. A sparse trace can miss a brief foot slide or effect timing error. The presentation checker reports the largest sample gap and preserves supplied phase labels; it cannot know what happened between samples or whether a label was assigned correctly. Continuous playback remains necessary for judging twitch, rhythm and weight.

## Acceptance and prompt

Acceptance requires intended anticipation, support, contact and release timing, valid activation ownership, preserved gameplay rules and a coherent effect envelope. A candidate that removes a hitch by delaying the entire impact is not equivalent. Preserve the 1.1-second M1 recovery preference and current scoped exceptions rather than rewriting controls to make visual timing easier.

No track speed, animation marker, live clip or effect timing was changed here. This is a production comparison method, grounded in primary API semantics and separate from the offline synthetic metrics.

“Record clip time, presentation time and authoritative time separately. When retiming, compare start-aligned and contact-aligned evidence, including support and release. Bind cosmetic events to valid activation phase, never treat client markers as hit authority, and inspect continuous motion before accepting a timing optimization.”

Related: [Frame clock contracts](EP06%20Frame%20pacing%20across%20hitstop%20and%20effects.md), [Camera timebase witness](EP18%20Camera%20world%20transforms%20and%20parent%20motion.md), [Support contact](EP26%20R6%20support%20contact%20in%20the%20moving%20surface%20frame.md), [Index](INDEX.md)
