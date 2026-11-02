---
title: "Give exploratory encounter tests a question result and follow-up owner"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-official-static-image-review-with-original-exercise
implementation_tested: false
---
# Give exploratory encounter tests a question result and follow-up owner

## Evidence anchor and actual still

The Guerrilla presentation's shared source capsule is in study 60. Its [official deck landing page](https://www.guerrilla-games.com/read/horizon-zero-dawn-an-open-world-qa-case-study) links the presentation used here. One [embedded charter screenshot](Records/References/Guerrilla-Session-Charter-Embedded.png) was inspected. Red annotations separate a question, attached results and follow-up discussion. The pictured historical issue includes a specific property and a set of variants. It does not prove anything about SMASH or expose a currently accessible issue tracker.

## Original production method

Exploration should leave a useful decision even when it finds no defect. A charter defines the uncertain behavior, why it matters, the boundaries of the session, and the evidence that will be collected. It also distinguishes an expected result from an assumption still requiring confirmation. A vague instruction to test everything produces inconsistent coverage and gives an AI many opportunities to claim completion from superficial activity.

Use five fields: question, risk, scope, observation method and follow-up owner. The owner may be the same person who performs the test; the distinction matters because an observation can require design clarification rather than a code fix. A test that produces a new question is not wasted, but it is also not a pass for the unresolved behavior.

## Worked SMASH charter

Proposed question: after an approved airborne action ends near a ledge, does the character return to the correct locomotion state without an unexplained facing snap or persistent effect? The charter preserves the existing movement package, flying exceptions and current action contract. It does not authorize adjusting those systems merely to make the case look clean.

The risk is a transition defect that is invisible in an isolated animation preview. Scope includes one named action revision, a level-ground case, an edge case, interruption if allowed by the contract, and a second observer. The observation method needs actual playback plus the relevant state or event trace. If only stills are available, the charter remains partially unevaluated. Record pose continuity, control return, effect cleanup and observer agreement as separate findings.

Imagine the normal case shows no issue, but interruption exposes a question about which state should own the facing direction. The right output is a scoped result plus a design or engineering follow-up. It is not a blanket animation pass, and it is not necessarily a demand for more keyframes. Assign the unresolved ownership question, attach the smallest reproducing case, and preserve the successful normal-case evidence for regression review.

## Genre variants and stopping rules

For horror, a charter can ask whether a changing door state preserves a comprehensible return route without accidentally revealing the threat. For FPS, it can ask whether a reset leaves the player vulnerable before controls and view are restored. For simulation, it can ask whether an interaction changed by a world update still gives truthful feedback. These are proposed variants, not tested results or universal requirements.

Stop a session when the bounded question has sufficient evidence, a blocking unknown prevents interpretation, or a more important discovered risk justifies a documented redirect. Do not silently expand scope until a large amount of activity resembles certainty. Preserve what was attempted, what was observed, and what remains. This makes subsequent AI work cheaper because it can resume from the actual uncertainty rather than repeat the entire exploration.

## Failure signatures and acceptance

Bad records say tested with no issue but omit the revision and scenario. Bad follow-ups say improve polish without naming the failed obligation. Bad automation creates many events while checking no meaningful outcome. Bad ownership sends an unclear design contract to an animator who can only conceal the symptom visually.

Accept the research-to-test handoff when the question is answerable with supplied evidence, pass and unresolved outcomes are distinguishable, and a new question has a responsible next action. Accept actual behavior only after execution. A small charter with honest limits is more useful than an unverified studio-quality certificate.

Prompt: Turn this complaint into one exploratory charter. State the uncertain behavior, relevant current rules, risk, bounded scenarios, observation method and follow-up owner. Separate a defect from an unresolved design contract. After execution, report only attempted cases and actual results, preserving unresolved questions. Do not treat a successful isolated preview as an integrated transition test.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md), [Route Claude by the missing evidence rather than by a grand role title](29%20Route%20Claude%20by%20the%20missing%20evidence%20rather%20than%20by%20a%20grand%20role%20title.md), [Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md), [Converge a release around completion obligations](52%20Converge%20a%20release%20around%20completion%20obligations.md), [Read spatial test coverage with opportunity and state attached](60%20Read%20spatial%20test%20coverage%20with%20opportunity%20and%20state%20attached.md)
