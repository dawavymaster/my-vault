from author import add

add(59,'Make environmental clues explain the action before enriching the fiction',['S60'],r'''
## Source capsule

[Mikael Hedberg's account of writing at Frictional](https://frictionalgames.com/2014-03-mikael-hedberg-writer/) describes writing alongside level production. He first makes the player's task intelligible, then uses that functional explanation to reveal character and world information. He also describes adapting narrative information when the game's structure changes. This is a historical practitioner's workflow, not a universal rule that narrative must always follow level design. The article body was read; its illustrations and recorded performances were not reviewed.

## Original design distinction

A clue can do three different jobs: identify an actionable problem, explain a possible response, and make the fictional world more meaningful. A production failure occurs when a clue succeeds at the third job while leaving the first two obscure. Another occurs when it bluntly exposes the solution and removes the intended inference. The reviewer must specify which parts of understanding the player is supposed to supply.

Write the intended inference as a chain: observed condition, plausible interpretation, available action, expected consequence, and confirmation. Mark which link is supplied by environment, interface, dialogue or prior learning. Do not require a collectible paragraph to repair an essential interaction that appears broken. Optional lore can deepen understanding without being the only way to discover a required control.

## Worked horror exercise

Consider an original abandoned transit station with a sealed maintenance gate. A player sees that the gate's counterweight is jammed. An adjacent damaged mechanism shows a missing removable pin. A maintenance note can explain why someone removed it and suggest where equipment was taken. The design should decide whether the player is solving a mechanical inference, following a location clue, or choosing between risky routes. Combining all three without staging them can create confusion that looks like sophisticated mystery.

Make two clue variants. One supplies a direct destination; the other supplies a recognizable object relationship. Do not declare either superior before testing the intended experience. Ask a reviewer to explain the next action in their own words and state why they expect it to help. Record mistaken but reasonable interpretations. If several interpretations fit the scene but only an arbitrary one works, the issue may be world consistency rather than insufficient hint volume.

For SMASH, the analogous use is environmental setup for an optional training encounter or character-themed space. A scorched practice target and a repeated impact pattern might explain what challenge the room offers. This does not authorize adding new lore, powers or live roster changes. Character understanding must remain tied to approved references and the actual activity, not generic dramatic text.

## Change management for clues

Create an information dependency list when an encounter changes. If a door moves, a line saying to look behind the generator may become misleading. If a shortcut removes a compulsory room, a later character reaction may refer to information the player never encountered. If an animation changes the apparent mechanism, the written instruction can remain technically correct yet feel nonsensical.

Review dependencies by knowledge state, not just by asset filename. A clue can survive unchanged while its prerequisite disappears. Conversely, an important story fact may be delivered through a different route without requiring a new cutscene. Record the minimum information needed, allowed alternatives, and the later moment that depends on it. This keeps revisions precise and helps Claude avoid rewriting the entire narrative after a small map change.

## Failure signatures and review gates

- The player can repeat the objective but cannot identify any plausible action: the clue describes a destination rather than a usable relationship.
- The player performs the correct action but cannot tell whether it worked: confirmation is missing or detached from the mechanism.
- Optional flavor text becomes a compulsory memory test: inspect whether essential meaning exists elsewhere.
- The explanation fits the old layout but contradicts the new one: reopen the information dependency review.

Pass the paper review when every required inference has an intentional evidence source and an understandable confirmation. Pass player comprehension only after an uncoached session with the relevant knowledge state. Narrative preference and task comprehension are separate findings.

Prompt: Review this encounter's clues as a chain from observed problem to expected consequence. Identify what the player must infer and what the scene must explain. Check changes against later information dependencies. Propose one bounded clue revision that preserves mystery and current character rules. Distinguish your proposed interpretation from actual player evidence, and do not add a cutscene merely to compensate for an unreadable interaction.
''',[4,7,33,34,62])

add(60,'Read spatial test coverage with opportunity and state attached',['S61'],r'''
## Primary source capsule

[Guerrilla's 2018 open-world QA presentation](https://www.guerrilla-games.com/read/horizon-zero-dawn-an-open-world-qa-case-study) and its official deck describe specialized ownership, exploratory sessions, risk-led testing and tools that connect spatial information to investigation. Focused speaker notes explain using visit information to identify underexplored areas. All extracted slide text and selected speaker notes were read; embedded videos were not played. The large original container was discarded after retaining small evidence extracts, so its unviewed videos are not counted as research footage.

## Original measurement problem

A map showing where testers walked answers a narrower question than where the game was tested. Standing beside a door does not prove the door was opened, approached during combat, revisited after a checkpoint, or observed by a second player. A dense route trace can conceal untested state transitions. A sparse region can be intentionally optional rather than defective. Spatial telemetry is useful when joined to the decision or failure under investigation.

Define coverage units as location plus relevant state. A hypothetical arena unit might be the north ramp while airborne, under a named ability state, with the camera facing the retreat route. A horror unit might be a service corridor before and after the lighting event. A racing unit might be a bend during normal travel versus a reset near its entry. Do not create an enormous Cartesian product without prioritization; the purpose is to expose important omissions, not to generate an impressive spreadsheet.

## Worked synthetic interpretation

Suppose a paper dataset contains forty visits to a plaza and three visits to a balcony. No actual game analytics are asserted. Before concluding that the balcony is unappealing, determine how many sessions had it available, how many players saw its entrance, and how many had a reason to go there. If only three sessions exposed the entrance, three visits mean something different from three visits among forty informed opportunities.

Now suppose the plaza's forty visits all occurred before the arena's state change. The map appears well covered, but the changed geometry is untested. Split the coverage by revision and state. Likewise, ten revisits by one specialist are useful repeated observations but not ten independent new-player interpretations. Preserve both kinds of value without merging them into a misleading total.

For a planned SMASH review, start with a small evidence schema: build revision, scenario identifier, region identifier, relevant player state, intended task, whether the opportunity existed, observation mode, outcome and unresolved question. Add coordinates only when they help reproduce the issue. Collect the least identifying information needed; do not copy an external studio's account identifiers into the design by habit.

## Connect maps to investigation

Every highlighted region should route to a question or artifact. A red cluster of reports could mean a shared defect, a busy area, repeated reports from one session, or a misleading grouping rule. Attach reproduction evidence and classify the hypothesized failure. Conversely, an empty region may mean no issue, no exposure, failed instrumentation or missing reports. Empty is not automatically green.

Use a two-stage review. First audit the instrumentation meaning with deliberately known examples; confirm that a visit and a state change are recorded as intended. Then use collected observations to choose the next exploratory charter. If the event definition is unstable, historical maps cannot be compared casually. Record schema changes beside build changes so later Claude work does not treat incompatible datasets as a trend.

## Acceptance and prompt

Accept the measurement plan when its units, opportunity denominator and unknown states are explicit, and when a reviewer can trace one map marker to the underlying observation. Do not certify a map as thoroughly tested from path density. Runtime instrumentation, player visits and any resulting improvements remain untested in this study.

Prompt: Interpret this spatial evidence without equating visits with completed tests. Separate revision, opportunity, player state and repeated observations. Name one plausible reason for each sparse or dense region and the smallest follow-up that distinguishes them. Produce a bounded exploratory charter. Do not infer fun, retention, fairness or absence of defects from the heatmap alone, and do not invent missing telemetry.
''',[26,28,37,61])

add(61,'Give exploratory encounter tests a question result and follow-up owner',['S61'],r'''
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
''',[12,28,29,37,52,60])

add(62,'Design exploration around a revisable plan rather than compulsory room clearing',['S62'],r'''
## Narrow source capsule

[Thomas Grip's planning essay](https://frictionalgames.com/2017-05-planning-the-core-reason-why-gameplay-feels-good/) includes a retrospective comparison of Amnesia and SOMA. In the focused game-design section read here, he argues that connected puzzles and resources can give exploration a larger purpose beyond visiting locations. This is a developer's interpretation. The essay's broader evolutionary and psychological claims were not independently validated and are not adopted as scientific findings. No embedded images, gameplay or audio were reviewed.

## Original design distinction

An exploration space can contain many rooms while offering only one practical procedure: search every container and clear every icon. The player is busy, but the route may carry little intentional choice. A revisable plan requires a goal, partial knowledge, meaningful alternatives and feedback that can change what the player intends next. More collectible objects do not automatically supply those conditions.

The important unit is the plan revision. Ask what new information made the player change route, postpone an action, conserve a resource or abandon a mistaken interpretation. A change caused by an arbitrary surprise is different from a change caused by a world relationship the player could learn. Both can exist in a game, but they should not be confused in a review.

## Worked original exploration exercise

Imagine a small research outpost with a powerless lift, an accessible maintenance room and an exposed rooftop relay. The player knows the lift is the current goal but does not initially know whether the relay or an internal fault prevents operation. A useful first observation could distinguish the two possibilities. The choice then becomes whether to inspect a safer diagnostic station or risk the direct rooftop route. This is a proposed puzzle structure, not a recommendation to copy another game's machinery.

Create a knowledge-state table. Before inspection, list what each route plausibly promises. After the first clue, list which hypothesis is weakened and what remains possible. After a failed attempt, list what the player can learn without repeating an uninformative loop. Do not use a hidden random switch to invalidate every reasonable plan; uncertainty should remain connected to evidence unless deliberate disorientation is the clearly scoped goal.

For SMASH, adapt the method to optional arena exploration or training choices. A player might choose a vantage point to learn an opponent's approach, then revise their route when the opponent changes position. The same method does not imply adding an inventory or puzzle system to the live fighter. The adaptation concerns useful information and commitments within the existing game.

## Testing the difference from completion chores

Ask a participant to state what they intend to do next and why, without demanding a constant verbal monologue during combat. At selected safe pauses, record the current hypothesis. Compare it with observed movement afterward. If players always choose every room because any room might contain mandatory loot, the apparent freedom may be a disguised completion obligation.

A designer can compare two paper variants before building: one spreads compulsory collectibles across all branches; the other gives each branch different information or a distinct optional advantage. This comparison identifies structural possibilities, not proof of fun. Actual preference and comprehension require appropriate player sessions. Keep rewards, threat level and presentation assumptions visible so the comparison does not secretly change several variables at once.

## Failure signatures and review gates

Repeated backtracking may be meaningful reconsideration, forgotten directions, unclear confirmation or forced busywork. Ask which new fact justified the return. A fast completion may reflect clear planning or a trivial route. A long session may reflect fascination or confusion. Do not use duration alone to choose between these explanations.

Pass the design stage when at least one meaningful plan can be described, challenged by information and revised coherently. Fail the stage if every route must be exhausted and no observation changes the next decision, unless exhaustive collection is explicitly the intended experience. Preserve ambiguity where it serves the genre; avoid converting every uncertainty into a UI marker.

Prompt: Review this exploration segment by goal, known facts, competing plans, information gained and plan revision. Identify whether backtracking teaches anything or merely repeats collection. Propose one bounded information or route change while preserving current game scope. Distinguish developer testimony, your hypothesis and actual player behavior. Do not claim that longer sessions prove better exploration.
''',[7,30,34,54,59])
