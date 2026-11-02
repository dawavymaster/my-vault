---
title: Loss review and respectful retry
date: 2026-10-24
tags: [smash, studio-methods, player-experience, learning, session-flow]
type: applied-study
source_mode: primary-article-and-report-text
implementation: false
---

# Loss review and respectful retry

Professional context comes from [Capcom's Street Fighter 6 development account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf) and [Riot's learning article](https://2xko.riotgames.com/en-us/news/announcements/how-to-learn-2xko/), summarized in [Sources](SOURCES.md). This is an original SMASH workflow for making a loss understandable. It does not promise retention gains or introduce an unapproved ranked, replay, or rematch system.

The moment after a defeat should answer a small number of questions: what ended the encounter, what option was available, and what can the player do next? These questions do not require a long statistical dashboard. They require trustworthy evidence. If the game cannot reconstruct the decisive sequence reliably, it should provide a modest event description rather than fabricate an authoritative coaching claim. A misleading explanation can teach the wrong habit and undermine trust in correct combat behavior.

Separate explanation from judgment. A statement that a player was hit during an attack's recovery describes a rule interaction. Calling them too slow evaluates skill without enough context. Even a correct event record may omit camera obstruction, input loss, or another player's interference. The proposed review should distinguish observed events from inferred advice. Claude should write advice as a hypothesis when it depends on missing information: practicing spacing may help is different from declaring spacing the proven cause of this loss.

For a hypothetical Wolverine player repeatedly losing to a long-range attack, construct three possible stories. They may approach along a predictable lane, spend mobility before the warning, or be unable to see the warning behind unrelated effects. Only the first two are primarily learning opportunities. The third may be a presentation defect. A review flow that always directs the player to practice can hide a game problem. The team needs a route from recurring player confusion into a reproducible issue report, with the relevant build and encounter context.

Design next actions around player intent. A player who wants another attempt should not pass through several unrelated reward screens. A player who wants understanding should be able to inspect the relevant move or open a short practice exercise. A player who wants to stop should be able to leave without guilt language or artificial loss of earned rewards. These are proposed principles for a flow review, not instructions to replace the existing UI. Preserve approved visual design and current economy rules while identifying friction.

If a replay-like feature exists, review its honesty carefully. Is the sequence authoritative, reconstructed, or just a locally captured perspective? Can it reproduce the actual camera and timing? Does it display information the player could not originally see? The answer changes what advice is appropriate. Never use a polished cinematic reconstruction as proof of what a defender perceived in real time. A simple sequence of confirmed events can be more reliable than a visually persuasive recreation with incorrect spacing.

Use a small comprehension test. Show participants the proposed explanation without coaching, ask what happened, and ask what they would try next. Then present an example where the apparent cause differs from the real one. This checks whether the language encourages useful reasoning or overconfident conclusions. Record which phrases cause confusion. Do not ask only whether the screen looks professional. A beautiful result panel can still fail its primary purpose if the player leaves believing an unavailable response was possible.

Failure signatures include repeated advice unrelated to the encounter, blame language, forced replay viewing, rematch friction, and an exit path obscured by promotional prompts. Pass when the explanation is supported by available evidence, next actions match distinct intentions, and uncertainty is visible where necessary. Fail if the system implies every loss is the player's fault or if the fastest path back to play requires dismissing unrelated content. A fair retry flow supports enjoyment, but its actual effect on return behavior must be measured rather than asserted.

**Claude production prompt:** Review the post-defeat flow using three intentions: retry, understand, and leave. Separate recorded facts from coaching hypotheses. Draft one evidence-bounded explanation, identify an alternative cause, and propose the shortest route to an appropriate practice task. Preserve existing UI and avoid guilt, false urgency, or invented performance data.

## Related

- [Practice drills](05%20Practice%20drills%20that%20teach%20diagnosis.md) provides a targeted next step.
- [Report triage](14%20Player%20reports%20to%20reproducible%20defects.md) handles suspected defects.
- [Hero exploration](12%20Hero%20trials%20and%20fair%20exploration.md) supports changing approach without pressure.
- [Index](INDEX.md)
