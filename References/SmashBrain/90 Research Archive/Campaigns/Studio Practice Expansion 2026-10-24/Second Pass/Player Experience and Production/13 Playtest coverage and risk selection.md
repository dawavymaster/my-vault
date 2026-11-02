---
title: Playtest coverage and risk selection
date: 2026-10-24
tags: [smash, studio-methods, playtest, coverage, evidence]
type: applied-study
source_mode: primary-presentation-text
implementation: false
---

# Playtest coverage and risk selection

The professional research reference is [Mike Ambinder's Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf), previously read in this expansion. The bounded source capsule is linked from [Sources](SOURCES.md). This note adds an original scenario-selection method. It does not recreate the presentation, claim Valve uses this exact matrix, or report any new participant results.

More test sessions do not automatically produce better coverage. If every session uses the same two heroes on open ground with experienced keyboard players, the team may repeatedly confirm a narrow slice. Start by naming a decision that the test should inform. Then list conditions that could change that decision: range, map geometry, actor count, input device, prior knowledge, visual quality, or interruption. Select scenarios because they challenge the design's assumptions, not because they are easy to stage or produce attractive footage.

Separate functional tests, comprehension tests, and preference studies. A deterministic action trace can check whether a rejected ability cleans up. It cannot establish whether a new player understands the rejection. An interview can reveal confusion but cannot prove a server state transition is correct. A preference rating can guide aesthetics but cannot override a demonstrated collision mismatch. Each question needs an appropriate evidence type. Claude should not combine all results into one quality score that hides contradictory findings.

For a hypothetical Spider-Man pull, define a small risk matrix. The baseline uses one eligible target in open space. A geometry case adds a corner. A multiplayer case adds a crossing actor. A lifecycle case removes the target during startup. A comprehension case shows the rejection without explanation. A device case asks for aim and cancel under touch input. These six cases answer different questions. They are not a complete combinatorial proof, but they expose more meaningful risk than six repetitions of the baseline.

Prioritize by consequence, uncertainty, and likelihood of being missed. A rare stuck-camera failure may deserve attention because it prevents continued play. A common decorative clipping issue may matter less during an early mechanics review. Record the reasoning instead of using an unexplained numerical risk score. Include one deliberately ordinary session so the team does not optimize only pathological cases. The game must remain enjoyable in common play as well as recover safely from unusual events.

Control learning and ordering effects. If the same participant tries every variant in the same order, later success may reflect practice rather than a better design. Where practical, vary order and record prior exposure. Avoid explaining the intended solution before observing behavior. A moderator can clarify the task without teaching the answer. For expert stress tests, coaching and repeated practice may be appropriate, but label that mode separately from novice comprehension. Both are valuable; they answer different questions.

Write the record while the evidence is fresh. Capture build, rules version, scenario, participant context relevant to the question, observed action, interpretation, alternative explanation, and next test. Use consent-appropriate records and avoid collecting unnecessary personal data. If a video exists, record its timestamp and perspective. A retrospective memory of a chaotic fight is weaker evidence than a reproducible sequence. Do not invent exact timings from an unsynchronized clip or treat a single participant's comment as a population rate.

Failure signatures include identical scenarios masquerading as broad coverage, testers coached through the intended behavior, missing build versions, and findings phrased as conclusions without alternatives. Pass when each important assumption has a targeted case and each conclusion names its evidence limits. Fail if a test plan contains only a list of features to try. The deliverable should state what remains unknown and which next test would most efficiently reduce that uncertainty.

**Claude production prompt:** Turn this design question into a compact risk-based test matrix. Separate functional correctness, comprehension, and preference. Include one ordinary case, one likely interaction failure, one lifecycle failure, and one unsupported audience or device question. State the decision each case informs. Report observations and hypotheses separately, and do not manufacture participant data.

## Related

- [Whiff recovery](02%20Whiff%20punishment%20and%20reachable%20recovery.md) provides a spatial test question.
- [Report triage](14%20Player%20reports%20to%20reproducible%20defects.md) turns field problems into new scenarios.
- [First-pass playtesting](../../../../../14%20Studio%20Production/Studio%20Practice/Player%20Experience%20and%20Production/06%20Learning%20transfer%20and%20unbiased%20playtests.md) covers research conduct.
- [Index](INDEX.md)
