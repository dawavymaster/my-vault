---
title: "Test replay variation without confusing it with fairness or fun"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Test replay variation without confusing it with fairness or fun

## Evidence boundary

Michael Booth's Valve presentation explains Left 4 Dead's controlled encounter variation and an estimated intensity signal used for pacing. It distinguishes changing encounter frequency from changing difficulty. The replayability and pacing sections were studied as extracted slide text, including the stated limitations of the estimate. No presentation video, gameplay or audio was viewed. This historical production account is not proof of an appropriate Roblox algorithm. [Primary Valve presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf).

## Original experiment: three explanations for the same complaint

When a player says a mode feels repetitive, several different failures may be present. The decisions may repeat without new consequences. The pace may remain flat. The available strategy may collapse to one obvious answer. Adding random events addresses none of these automatically. Start by asking the player to describe the repeated moment, then inspect the relevant sequence rather than changing the whole mode.

Prepare a hypothetical cooperative training encounter with a fixed objective and several authored encounter opportunities. Keep a stable control version. In one alternative, vary where the next challenge is approached. In another, keep the location stable but vary the time available between challenges. In a third, change the required team coordination. Treat these as separate experiments first, so a positive response can be connected to an actual design variable.

Do not secretly add a director to competitive SMASH matches. Opponent agency and the information contract need their own review, and the project has not authorized a new live mode here. The cooperative fixture is a production exercise that could also inform survival, horror or a practice mode. In a competitive arena, much of the variation may come from players and roster interactions rather than externally generated threats.

## Make a repeated test reproducible

Record the scenario version, initial state, participant group, event selection and any random seed if the implementation exposes one. A seed alone is not a guarantee of identical results in a networked simulation, so log important actual events as well. Maintain one repeatable case for debugging and a separate set of varied cases for coverage. Reproducibility and variety solve different problems.

After each run, ask what changed the participant's plan, where they had time to reassess, and whether the result felt explainable. Compare those answers with the event timeline. An unexpected event can be exciting, confusing or unfair; the same surprise should not be credited as a success merely because the player reacted strongly. Likewise, a quiet interval can support planning or become empty waiting. Its value depends on the decisions available during it.

Use behavioral indicators as imperfect clues, not a direct emotional measurement. Repeated damage, delayed movement or frantic input can have competing explanations: challenge, unfamiliar controls, confusion, distraction or technical problems. Review qualitative observations alongside the trace. If an automated rule reacts to a noisy proxy, test its failure cases before interpreting the output as player understanding.

## Preserve authorship and operational limits

Define invariants that variation may not break. Examples for the hypothetical fixture include a traversable exit, reachable objective, understandable warning, valid participant state and an opportunity to recover from a failed attempt. A generated sequence that violates an invariant is defective even if some runs are entertaining. Keep the authored dramatic purpose visible: why this challenge exists and what it lets the player practice.

Also define a workload envelope and measure representative worst cases. Randomness can accidentally align expensive effects, enemies and sounds. A successful quiet run says little about that case. Performance measurement belongs to the eventual implementation; this document proposes the scenarios and does not report frame rates or memory results.

## Failure signatures and acceptance

- **Randomness as content:** events differ but the player's decision remains identical. Change the decision structure.
- **Unexplained punishment:** variation removes an expected response without a readable signal. Review the invariant and warning contract.
- **Proxy overconfidence:** a numerical intensity value is presented as a verified emotion. Restore the uncertainty label.
- **One lucky run:** a favorable sequence is used to approve the generator. Review adverse and repeated sequences.
- **Debugging loss:** a failure cannot be reconstructed because only an aggregate score was saved. Improve event evidence before more tuning.

Accept a prototype when it produces distinct, understandable decisions across recorded cases while preserving invariants. Fun, long-term replayability and fairness require player evidence beyond this proposed experiment. Do not claim they have been achieved by adding procedural logic.

## Compact Claude review prompt

“Identify whether repetition comes from decisions, pacing or dominant strategy. Propose one controlled variation experiment with a stable baseline, invariants and event evidence. Explain competing interpretations of any player-state proxy. Keep cooperative experiments separate from competitive rule changes. Report what was tested and what remains a hypothesis.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Budget uncertainty in horror without hiding the controls](04%20Budget%20uncertainty%20in%20horror%20without%20hiding%20the%20controls.md), [Turn a trend premise into a replayable social round](06%20Turn%20a%20trend%20premise%20into%20a%20replayable%20social%20round.md), [Design reasons to return that respect time away](08%20Design%20reasons%20to%20return%20that%20respect%20time%20away.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Evaluate arena routes as opportunities with costs](13%20Evaluate%20arena%20routes%20as%20opportunities%20with%20costs.md)
