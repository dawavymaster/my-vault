---
title: Cue arbitration under combat load
date: 2026-10-24
tags: [smash, studio-methods, audio, vfx, readability, attention]
type: applied-study
source_mode: primary-article-and-report-text
implementation: false
---

# Cue arbitration under combat load

The primary professional references are [Riot's Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) and [Capcom's Street Fighter 6 development account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf). Their short factual capsules are centralized in [Sources](SOURCES.md). This is an original SMASH cue-arbitration proposal. No source footage or audio was evaluated for this note, and no live mix or effect stack was tested.

Good individual cues can become a bad combined experience. A spawn line, an ability warning, an impact, a kill announcement, and decorative ambience may all be reasonable alone. Together they can hide the one event that demands action. Create a cue inventory by player decision: imminent threat, confirmed contact, action readiness, navigation, social expression, and atmosphere. Then define which information must survive when several events occur together. Volume or brightness alone is not a complete priority policy.

For each cue, record audience, spatial origin, duration, repetition rule, and gameplay importance. A warning for a nearby defender may need different presentation from a celebratory line intended mainly for the attacker. A distant observer should not receive every local detail at full intensity. Also define what remains understandable if audio is muted or if a visual setting is reduced. Redundant information should communicate the same event through different channels without requiring every channel to be present at once.

Consider a hypothetical Iron Man beam charging while Hulk lands nearby and another player triggers a kill line. The review question is whether the threatened player can still identify the beam's direction and commitment. Prepare a quiet baseline, then add one competing event at a time. If the warning disappears only after the impact flash, investigate visual occlusion. If it disappears after speech, investigate audio masking or attention conflict. Do not immediately raise both brightness and loudness; that can make the whole encounter more exhausting.

Create a proposed arbitration table. Critical warnings retain their essential shape and timing. Repeated cosmetic speech may be deferred or omitted. Distant decorative effects may simplify. Contact feedback may remain strong for the involved players while being less intrusive for others. These are design candidates, not implementation claims. Any simplification must preserve the legal threat envelope and essential timing. Non-mesh spatial effects can still communicate direction through beams, trails, particles, and attachments, but that technique does not automatically make them readable.

Character identity should survive restraint. A distinctive sound onset, silhouette, motion rhythm, or color relationship can be more recognizable than constant screen coverage. Give each hero an identity motif and a priority budget for ordinary actions. Reserve the largest presentation changes for meaningful events. A forty-second cinematic may have different attention conditions from a crowded arena exchange, but it still needs a deliberate hierarchy. Do not reuse the full cinematic effect stack in normal combat without reviewing visibility, repetition, and observer needs.

Review fatigue as well as detection. A cue that is easy to notice once may become irritating after repeated encounters. Run a repeated sequence with ordinary spacing between actions, then ask which elements remain useful and which become noise. This is a proposed test; no participant responses are supplied here. Record discomfort separately from difficulty identifying the event. Also inspect reduced graphics and muted-audio scenarios. Missing evidence on those configurations should remain visible in the acceptance record.

Failure signatures include all effects reaching peak intensity simultaneously, warnings with no clear origin, dialogue covering defensive information, identical impact accents for different outcomes, and cleanup tails that obscure the next exchange. Pass when a reviewer can name the highest-priority event under the selected stack and when reductions preserve its essential meaning. Fail when readability depends on remembering which hero was off-screen before the flash. A strong isolated showcase is valuable artistic evidence but insufficient proof of crowded-match clarity.

**Claude production prompt:** Build a decision-based cue inventory for this encounter. Rank simultaneous events from the defender's perspective, identify masking risks, and propose reductions before amplification. Preserve character identity and non-mesh effect requirements. Separate visual inspection, audio review, and runtime evidence. Provide a quiet baseline and two stress cases for comparison.

## Related

- [Cosmetic clarity parity](11%20Cosmetic%20variants%20and%20clarity%20parity.md) tests presentation changes against the same cue contract.
- [Crowded fights](03%20Crowded%20fights%20and%20target%20ownership.md) supplies simultaneous-event scenarios.
- [Trailer proof](18%20Trailers%20that%20prove%20the%20player%20experience.md) keeps promotional clarity honest.
- [Index](INDEX.md)
