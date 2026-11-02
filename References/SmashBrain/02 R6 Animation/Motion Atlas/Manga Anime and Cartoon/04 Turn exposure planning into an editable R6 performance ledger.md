---
title: "04 Turn exposure planning into an editable R6 performance ledger"
date: 2026-10-17
tags: [research, manga, anime, cartoon, r6, claude-workflow]
evidence: primary-text-and-inspected-stills-or-samples
continuous_review: false
audio_review: false
implementation_tested: false
---

# 04 Turn exposure planning into an editable R6 performance ledger

## What must remain editable

Claude often describes animation with loose adjectives and then jumps directly to dense curves. That makes it difficult to identify whether a weak result comes from pose choice, timing, interpolation, or event synchronization. An exposure ledger keeps those decisions inspectable. It records what the viewer should read, when that information becomes available, which channels carry it, and which dependent events must move when it is retimed.

This is an original authoring proposal inspired by a practicing animator's explanation, not a claim that Roblox uses traditional exposure sheets internally. No Blender file, animation asset, marker system, or runtime controller was changed. The ledger is useful precisely because it separates the intended performance from the software representation that will eventually deliver it.

## Bounded source evidence

**Dave Burgess**, writing for Animation Mentor on July 3, 2017, describes establishing useful poses, experimenting with holds in a pencil test, and transferring timing decisions into production planning. He also describes differing animator workflows. The inspected chart image contains numbered ticks, circled endpoints, and underlined intermediate numbers; it illustrates an explicit timing notation rather than an animation preview. His numerical examples are not universal R6 recipes. [Primary animator article](https://www.animationmentor.com/blog/timing-the-12-basic-principles-of-animation/).

## Keep four identifiers separate

Give each important pose a stable identifier independent of time. Give each semantic event a separate identifier, such as commitment, contact candidate, or recovery complete. Record time in seconds and, when useful, authoring frames with an explicit frame rate. Finally, name the channel group responsible for the event. A pose named P4 is not necessarily the fourth displayed frame; an event named Contact is not automatically a hit-confirmation callback.

This separation allows a director to shorten preparation without renaming all later poses. It also prevents a VFX author from binding to an arbitrary row number that changes when a new breakdown is inserted. Claude should be able to explain which edits alter performance meaning and which merely alter representation. If it cannot, the motion graph is not ready for downstream coordination.

## A useful ledger row

Each row should contain purpose, entry condition, start time, readable destination, held channels, continuing channels, support state, and dependent effects. Add a confidence field stating whether the row is a design proposal, visually reviewed result, or implementation-tested result. A row can be complete as a proposal while still lacking engine evidence. This prevents an elaborate spreadsheet from being mistaken for a validated animation.

For a guarded punch, one row might establish the chosen support and torso orientation. The next records the committed arm travel. Another marks the intended contact relation, followed by a return destination. The head may continue following the target while the torso holds. The guard arm may settle while a hand accent fades. A single whole-body hold flag would hide those distinctions and encourage a mechanical freeze.

## Frame counts require a declared clock

The owner's current kick standard includes anticipation and recovery in seconds, a strike of three to six frames, and a two-frame contact hold. A proposed review at 60 authoring frames per second would express those frame spans differently in seconds than a review at 30. State the selected authoring rate and conversion; do not let Claude silently pick whichever interpretation makes a test pass. The frame counts remain owner requirements, not deductions from an unrelated film clip.

The support-slide check in that standard is also expressed per frame and in studs. Record scene scale and measurement cadence. A capture with missing frames cannot establish the same measurement as a complete authored timeline. A still image cannot establish sliding at all. Report a visual suspicion separately from a measured failure, and preserve the original evidence so another reviewer can reproduce the judgment.

## Distinguish a held pose from held information

A held pose can retain small purposeful movement, while a moving pose can preserve the same visual idea. For the ledger, name the information that must remain readable: guard direction, target relationship, balance, or expression. Then decide which channels may change without destroying it. Do not add micro-motion merely to avoid stillness; an unexplained wobble is especially conspicuous when the main gesture is supposed to be settled.

For R6, the representation remains rigid. A crouch can use the owner's approved torso-leg overlap with forward leg pitch and body lowering, not an imaginary knee curve. A kick must coordinate the whole body and planned support. The ledger records that visual intent without authorizing a rewrite of HumanoidRootPart movement or any live controller. Implementation ownership must be inspected separately.

## Retiming must move dependent meaning

Suppose the chosen contact pose moves later because preparation needs more clarity. Identify everything that depends on contact: the localized effect peak, any contact-specific camera accent, and the start of recovery. Then identify what should not move automatically: an independent environmental loop or an unrelated UI element. Retiming should follow declared relationships rather than applying a blanket scale to every animation and effect.

Create a revision diff listing old event time, new event time, dependent changes, and unchanged channels. If the body contact moves but the burst does not, the diff exposes the error before a polished render. If a reviewer asks for a shorter move, propose where to remove time without destroying the required preparation or return. Compressing every interval evenly may remove the contrast the sequence needs.

## Validate the ledger against images and playback

First inspect named destination poses as stills. Then inspect the transitions with effects hidden. Then compare the complete presentation. The first pass tests composition; the second tests whether the performance reaches and leaves those destinations; the third tests coordination. None substitutes for the others. Record camera, preview frame rate, capture reliability, and whether the review was continuous or sampled.

| Failure | Ledger repair | Evidence still required |
| --- | --- | --- |
| Markers drift after retiming | Bind dependencies to semantic events in the plan | Implementation inspection and replay |
| Every channel freezes at contact | Name held and continuing channels separately | Effect-free playback |
| The final pose is correct but the path jitters | Add a transition question rather than more endpoint detail | Reliable intermediate samples or playback |
| Different reviewers count different frames | Declare clock, scene scale, and measurement cadence | Reproducible capture or authored timeline |
| A visual hold becomes opponent stun | Separate presentation from gameplay authority | Approved control behavior check |

## Claude production prompt

“Before authoring curves, build a performance ledger with stable pose IDs and semantic event IDs. State seconds, authoring FPS, scene units, support state, held channels, continuing channels, and VFX dependencies. Apply the owner kick/crouch standard with its measurement context. Propose two timing revisions while keeping pose choice fixed, then one pose revision while keeping timing fixed. Do not claim any proposal is tested until its preview is inspected. Preserve Loco190, Theme089/Inked Steel, and G-only opponent control denial.”

Acceptance is an editable, internally consistent performance plan plus honest evidence of its current state. A dense key count is not evidence of quality. Claude should leave an explicit unresolved question when the needed temporal evidence is missing, rather than filling that gap with a familiar animation principle or an invented exact number.

## Local evidence

- [burgess-timing-chart: inspected still or sampled sheet](Media/burgess-timing-chart/reference.jpg) · [acquisition receipt](Media/burgess-timing-chart/receipt.json)

[Evidence boundaries and inspection receipts](Records/evidence-receipts.json) record which media were inspected. Downloaded footage was not continuously watched or audio-reviewed, and no native implementation was tested. Reference imagery remains source material, not a production texture license.

## Sources

- [Dave Burgess — Timing, July 3 2017](https://www.animationmentor.com/blog/timing-the-12-basic-principles-of-animation/)

## Related

- [05 Give rigid characters weight personality and scene cohesion](05%20Give%20rigid%20characters%20weight%20personality%20and%20scene%20cohesion.md)
- [01 Translate manga panels into causal R6 shots](01%20Translate%20manga%20panels%20into%20causal%20R6%20shots.md)
- [Semantic retiming keeps dependent events aligned](../../Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md)
- [Marker design connects the ledger to later implementation](../../Development%20Studies/Animation%20and%20rigging/Animation%20markers%20as%20semantic%20production%20cues.md)
- [Curve representation can change the intended exposure](../../Development%20Encyclopedia/Animation%20Research/07%20Preserve%20anime%20timing%20through%20curve%20representation%20changes.md)
- [Owner timing and support requirements require explicit units](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Track index](INDEX.md)
