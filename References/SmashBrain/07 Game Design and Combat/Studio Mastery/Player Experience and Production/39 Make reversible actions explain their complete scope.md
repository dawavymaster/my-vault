---
title: "Make reversible actions explain their complete scope"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment
implementation_tested: false
---
# Make reversible actions explain their complete scope

## Primary anchor and inspected still

Wube's Friday Facts 412 describes undo previews, context labels and improvements to reversing blueprint side effects. The article body was read. Its [official tooltip still](Records/References/Factorio-Undo-Tooltip.png) was inspected: the panel names Nauvis, lists two object types and counts, gives the shortcut, and marks affected objects in a contextual view. This is a documented production example, not a tested Roblox undo system. [Primary account](https://www.factorio.com/blog/post/fff-412).

## Original production problem

An undo button communicates a promise about a previous action. If that action changed an object, its configuration and its connections, removing only the object may violate the player's expectation even when the software performed exactly its specified operation. Define the promise before designing the button or animation.

For a management, construction or loadout interface, make an action ledger with the initiating intent, affected items, secondary changes, context and reversal boundary. Distinguish a reversible edit from a committed transaction or a live multiplayer outcome. The existence of undo in a construction game does not justify undoing an arena attack or reversing another player's result.

## A hypothetical building exercise

Suppose a player places a small production group containing three machines, connections and recipe choices. Compare a candidate that reverses only construction with one that restores all explicitly included changes. Ask which contract the interface actually communicated. A partial reversal may be legitimate, but its scope needs a truthful name and preview; it cannot silently borrow the stronger promise.

Now change the context between action and reversal. The player visits another area, changes their selection and forgets the previous action. The undo preview should answer what will change and where, not merely repeat the word Undo. If the target no longer exists or another system has changed it, the interface needs an explicit resolution policy. This is a proposed design case, not a claim about Factorio's conflict behavior.

For an original SMASH training or customization proposal, reversible local selections can be reviewed without touching competitive state. A cancelled preview should not accidentally equip an item, spend currency or alter an approved moveset. The live game's actual authority and persistence rules would need inspection before implementation. No such functionality is introduced here.

## Confirmation should address a real ambiguity

A confirmation dialog is useful only when it helps the player understand a consequential choice. Requiring confirmation for every small edit can teach automatic dismissal. Instead, identify what makes the action surprising: age, distance, affected count, changed context or an irreversible consequence. Choose a response that explains that distinction.

Keep preview and commitment separate. A hover or focus state may expose the target without executing the reversal. A controller or touch interaction needs an equivalent intentional route if preview is part of the safety contract. Do not rely on a mouse-only affordance and then claim the feature is usable on every device. The approved Theme089 structure remains the visual baseline.

## A precise review sequence

Prepare one simple action, one compound action and one stale-context action. For each, retain the before state, intended result, actual result and attempted reversal. Ask whether the whole promised state is restored, whether the feedback identifies the right context and whether the player can recover from reversing the wrong action. These checks belong to an authorized test build, not a still-image assessment.

Review redo separately. A later edit may change what can be repeated, and repeating an old action may no longer be meaningful. Describe the expected invalidation and conflict behavior rather than assuming every history item is permanently executable. If implementation deliberately excludes an operation, show that boundary in the interaction contract and test the explanation.

## Failure signatures and acceptance

- **Partial restoration disguised as complete undo:** the visible object returns but a setting or connection remains changed.
- **Context-free confirmation:** the player is asked to approve an action without seeing its target or location.
- **Preview mutation:** merely inspecting the history changes persistent state.
- **Unavailable alternative:** an essential preview exists only on hover.

Accept a design packet when reversal scope, side effects and conflict questions are explicit. Runtime acceptance requires state comparisons, while usability acceptance requires appropriate interaction evidence. A polished icon proves neither. No current game state was reversed or edited for this study.

**Claude exercise:** “Given the action ledger and supplied states, identify exactly which changes are promised to reverse. Find one omitted side effect or state why none is evidenced. Propose one clear preview and one conflict test. Preserve the existing UI and do not add undo to competitive actions without a separate approved design.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md), [Review input burden across a complete play sequence](27%20Review%20input%20burden%20across%20a%20complete%20play%20sequence.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md), [Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md)
