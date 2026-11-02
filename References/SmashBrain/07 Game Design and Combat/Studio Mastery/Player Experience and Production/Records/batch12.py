from author import add

add(39,'Make reversible actions explain their complete scope',['S39'],r'''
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
''',[9,12,27,28,37])

add(40,'Turn alerts into an actionable incident view',['S40'],r'''
## Primary anchor and inspected still

Wube's Friday Facts 400 describes search, personal pins and an alert overview grouped by location. The full body was read. The [official alert still](Records/References/Factorio-Alert-Overview.png) visibly groups rows beneath Nauvis and Fulgora, uses counts and warning symbols, and highlights one row with a matching detail tooltip. The screenshot demonstrates presentation, not player comprehension or live issue resolution. [Primary account](https://www.factorio.com/blog/post/fff-400).

The five visible row counts are 12, 144, 101, 3 and 2. Their sum is 262, matching the visible aggregate badge. That arithmetic was checked locally. It establishes consistency within this illustration, not current incident totals, correct grouping logic or the behavior of the actual game.

## Original production problem

An alert should help a player decide whether to act, where to act and what remains unresolved. Repeatedly flashing the same icon can attract attention without answering any of these questions. In a management or survival game, the difference between a current condition and a historical event is especially important: one describes what is wrong now, while the other records what happened.

Define a proposed incident with an identity, category, affected context, onset, current state and available response. Then distinguish the incident from its notifications. Several notifications may refer to the same unresolved problem; one broad event may produce several distinct problems. This is an original information model, not a description of Wube's internal implementation.

## A hypothetical colony scenario

Imagine a power shortage that disables several workshops while a remote storage room is also damaged. A candidate UI lists every workshop as equally urgent and repeatedly replays a warning sound. Another groups related consequences while preserving access to each affected location. Neither is automatically correct. The reviewer must check whether grouping hides a materially different risk or helps the player understand a shared cause.

Give a future test participant the same scenario with clear task context: they are trying to keep one essential process running. Observe which information they seek and what they believe an acknowledgement means. Do not invent participant behavior or infer a preference from click counts alone. A quick dismissal may mean understanding, irritation or accidental input.

For SMASH, a match-state notice, an ability rejection and a persistent account or loadout issue have different lifetimes. Do not funnel all of them into a universal flashing panel. Preserve the approved interface and voice-subtitle treatment. Any proposed issue history should serve a specific player decision and avoid leaking information that the gameplay contract intentionally hides.

## Resolve three different endings

Acknowledged means the player has addressed the notification according to the interface's rules. Resolved means the underlying condition has ended. Expired means the notification is no longer presented. These states should not be silently conflated. If a player hides a reminder, the underlying problem may still exist; if a condition resolves itself, a stale warning should not continue to imply immediate danger.

Review what happens when a selected incident changes while its detail view is open. The destination may disappear, the count may change or the problem may move to a different state. The interface should preserve a coherent explanation rather than jumping to an unrelated item. Actual behavior requires implementation tests; this note only defines the cases.

## Audio and attention policy

Give the notification sound a narrow job: announce a new relevant condition, escalate an unresolved one under an explicit policy, or confirm a requested action. Replaying a sound on every visual refresh can make one incident seem like many. Sound ownership and repetition should therefore be reviewed with the incident state, not selected independently by an audio decorator.

Use optional filters carefully. A player who suppresses one category needs to understand the consequence and how to restore it. A hidden category should not mysteriously reappear because another screen rebuilt the list. Conversely, a global mute must not be falsely described as fixing the underlying issue. No audio was listened to or implemented here.

## Failure signatures and review gate

- **Event-condition confusion:** an old event appears to be a current failure.
- **Acknowledgement masquerades as repair:** dismissing a notice implies the system is healthy.
- **Context collapse:** a click takes the player to a different issue than the selected row.
- **Aggregation hides a decision:** a count replaces the location or type needed to respond.

Pass the proposed incident model when each state and transition has a player-facing meaning and a bounded test. Actual acceptance needs the delivered interface under concurrent updates and relevant devices. A still can establish hierarchy and visible labels only.

**Claude exercise:** “Trace this incident from onset to notification, acknowledgement and resolution. Identify where the player could confuse those states. Propose the smallest information change that resolves the confusion, then specify the event sequence that would verify it without redesigning Theme089.”
''',[9,10,22,26,35,37])
