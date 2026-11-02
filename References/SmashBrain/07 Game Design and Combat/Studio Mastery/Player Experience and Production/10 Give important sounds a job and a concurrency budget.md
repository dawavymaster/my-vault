---
title: "Give important sounds a job and a concurrency budget"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Give important sounds a job and a concurrency budget

## Evidence boundary

In a PlayStation interview, Housemarque's audio team discusses helping the player track threats outside the view and reducing background detail during combat. Capcom discusses how unseen sounds contribute to horror. Their examples concern specific shipped games and PS5 audio technology. This note reads their account; it does not evaluate those mixes by listening and does not establish an equivalent Roblox feature. [Primary developer interview](https://blog.playstation.com/2021/05/10/ps5s-3d-audio-returnal-resident-evil-village-creators-detail-tempest-implementation/).

## Original production problem

Adding more individually impressive sounds can make a fight less understandable. A cue needs a job: confirm an input, communicate an outcome, warn of a threat, describe location, express a character, or sustain atmosphere. Several cues can share a sound, but the intended job must be explicit. Otherwise loudness becomes a general-purpose substitute for design.

Build a cue inventory for one hypothetical combat exchange before making a global audio pass. Record the trigger, intended listener, information conveyed, duration, priority, positional relevance and competing cues. An attack windup, impact, hit confirmation, voice line and reward notification may all occur within a short interval. Their priority cannot be decided independently. An offscreen threat may deserve attention while a cosmetic reward can wait, but the actual rule needs a designed scenario and review.

The owner's rejection of the obnoxious Battle Beast hit sound is a concrete constraint. It should not be rationalized away as character intensity. The response is to identify the objection in context—repetition, harshness, duration, relative level or mismatch—then compare alternatives. Do not claim the reason is known without listening or asking the owner through the parent workflow. This study has not inspected that asset.

## Proposed concurrency fixture

Create a reproducible event timeline in a test environment, not the live game. Begin with a single attacker and one listener. Add an offscreen attacker, ambient sound, ability effect and voice line in separate steps. Keep the timeline constant between revisions. Capture the event log and listening condition so an apparent improvement is not merely a different encounter.

Ask the listener which event occurred, which direction mattered, and which action they would take. Also ask what they could not distinguish. Compare these answers with the intended information, not with whether the sound felt expensive. If the impact is recognizable but the threatening windup vanishes, the mix communicates the outcome after the opportunity to respond has passed.

Repeat at a comfortable lower listening level and with the relevant output devices available to the project. This is a proposal, not evidence that every device will work. A cue that depends on a subtle frequency detail may fail under ordinary listening conditions. Conversely, aggressively making every cue cut through can be tiring. Inspect repeated exchanges over a meaningful session rather than approving a single isolated playback.

Treat visual and textual alternatives as a separate design responsibility. A player should not need to infer a critical competitive event from a voice line they cannot hear. Specify which information must also appear through approved visual feedback. Do not add unapproved subtitle panels: voice-line subtitles remain plain white text with no background. Information equivalence does not require identical presentation.

## Failure signatures and diagnosis

- **Everything is urgent:** overlapping cues compete at the same intensity. Revisit priority and concurrency rules before replacing all assets.
- **Identity overwhelms function:** a recognizable character phrase masks the actual threat. Review timing and the cue's information job.
- **Too much aftermath:** long impact tails obscure the next windup. Test successive exchanges, not isolated attacks.
- **Direction without meaning:** a sound localizes clearly but players cannot identify the event. Separate recognition from spatial interpretation.
- **Quiet success only:** comprehension collapses once another ability begins. The single-event review is not acceptance evidence.

Accept a candidate only when its intended information survives the defined concurrency cases, the owner-specific objection is addressed, and the report identifies what was actually heard. Fail any report that claims audio quality from a waveform, a filename or this article alone. Spatial implementation, mix behavior and performance require their own measured checks.

## Compact Claude review prompt

“For this encounter, assign each sound an information job and priority. Propose a repeatable concurrency timeline, identify likely masking pairs, and describe how a player receives essential information without hearing the cue. Preserve current subtitle and owner audio preferences. Do not claim listening, positional accuracy or Roblox runtime support without evidence. Return the smallest mix experiment and its pass/fail questions.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Separate a correct hit from an understandable hit](01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md), [Budget uncertainty in horror without hiding the controls](04%20Budget%20uncertainty%20in%20horror%20without%20hiding%20the%20controls.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Preserve essential information across access needs and game modes](11%20Preserve%20essential%20information%20across%20access%20needs%20and%20game%20modes.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md)
