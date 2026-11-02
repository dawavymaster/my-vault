---
title: Puzzle rules clues and fair discovery
date: 2026-10-24
tags: [smash, professional-library, genre-puzzle, learning, qa]
type: applied-study
implementation: false
---

# Puzzle rules clues and fair discovery

Evidence context: [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text); [Microsoft XAG 117](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117) (primary accessibility guideline text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A puzzle should challenge reasoning within understandable rules. Difficulty created by an unnoticed interaction, inconsistent feedback, or an unavailable clue is different from difficulty created by a meaningful deduction. Define the rule, the evidence that reveals it, and the inference the player must make. This study proposes a small puzzle-design exercise rather than a universal formula for puzzle enjoyment.

Start with one mechanic and several situations that teach different aspects of it. The first can establish a basic relationship, the next can require applying it differently, and a later case can combine it with another understood rule. Avoid introducing several unknown rules in the same moment and then interpreting confusion as satisfying difficulty. A player should be able to form a hypothesis and test it through the game's response.

For a hypothetical light-routing puzzle, define what blocks, reflects, or receives the beam and how each state is communicated. A visual style can be mysterious while the interaction feedback remains consistent. Do not rely on color alone if shape or position can support the same distinction. If the puzzle uses sound, provide a considered alternative for essential information where appropriate.

Playtest without explaining the intended solution. Record hypotheses, attempts, feedback interpretation, and moments when the player stops exploring. Ask what they believe the rule is after a meaningful attempt. Do not treat a long solve time as automatic success; it may reflect engagement, confusion, or an inaccessible clue. The research question should distinguish those possibilities.

QA needs state coverage. Test undo or reset if provided, partial solutions, repeated interactions, leaving and returning, and an action performed in an unexpected order. Ensure the puzzle cannot enter an unwinnable state unless that is explicitly intended and recoverable. A correct solution path is only one branch. Document the tested state transitions rather than claiming completeness from a single successful solve.

Optimization should preserve feedback responsiveness and state clarity. A small puzzle may have modest rendering cost but still waste work by recomputing everything on every frame. Profile the actual interaction, then simplify the relevant computation without delaying or obscuring feedback. Do not sacrifice the cue that explains a rule merely because it is animated.

Pass when players can discover and apply the intended rule through available evidence and when recovery paths remain valid. Fail when the solution requires guessing the author's hidden intention, when feedback contradicts the rule, or when a missed cue permanently blocks progress. Keep hints focused on reasoning support rather than simply revealing the answer immediately.

**Prompt:** State the rule, clue, and intended inference. Build a sequence that changes one reasoning demand at a time, observe uncoached hypotheses, and test reset and unexpected order. Distinguish productive difficulty from missing information before adding hints.

Related:
- [[29 Test oracles for visual systems]]
- [[32 Recruitment blind spots in player research]]
- [[27 Modal interfaces and focus recovery]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
