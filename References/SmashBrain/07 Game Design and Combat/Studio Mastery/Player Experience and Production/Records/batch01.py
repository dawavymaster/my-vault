from author import *
add(1,'Separate a correct hit from an understandable hit',['S01'],'''
## Primary anchor

Kevin Lee’s [2020 VALORANT hit-registration article](https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/) separates incorrect outcomes from misleading presentation. It describes how delayed confirmation and moving targets can make a valid result appear wrong. The article body was read; its embedded clips were not viewed. This historical explanation is not evidence that Roblox uses the same implementation.

## Original production experiment

A player saying “that punch missed but damaged me” has supplied a valuable symptom, not a completed diagnosis. There are at least four possibilities: the accepted contact was incorrect; the contact was correct but the visible limb was elsewhere; the effect implied a contact that never occurred; or the player misunderstood which attack caused the result. The repair depends on which explanation survives inspection. Increasing hitbox size or adding a brighter impact can worsen the actual problem.

Build a hypothetical test packet around one arena exchange. Record attacker and defender views, the current source revision, input sequence and a small event timeline containing request, accepted action, contact decision, result and presentation event. Do not assume all clocks share an origin. If the recording cannot align them reliably, label that limitation instead of assigning frame-perfect causality. Use native evidence for the actual game; a web trace cannot resolve a Roblox contact dispute.

Run the review in two passes. In the first, observers see normal-speed footage without logs and explain what they believe happened. Ask concrete questions: who initiated, what connected, which direction was dangerous and when could the defender act again? In the second, compare those accounts with the authoritative result and the authored motion. This separates comprehension from implementation. An explanation that only becomes clear after reading a debug log is insufficient presentation for a normal player.

For SMASH, use a proposed Spider-Man haymaker review without editing the move. The current owner correction demands a high jump and spin into the punch, with whole-body coil and unwind. A low lunge is a reference-fidelity failure even if its contact code works. Conversely, a visually faithful spin does not prove the accepted target or control duration is correct. Retain the move-specific carry exception and latest approved combat values rather than applying an older blanket rule.

## Competing repairs and failure signatures

If the motion fails to show the attack’s actual path, revise the choreography or presentation alignment. If a confirmation effect appears on the wrong spatial relationship, examine event attachment and timing. If the server accepts a target outside the intended contract, investigate the contact decision. These are proposals to discriminate among causes, not instructions to change a live system blindly.

Watch for effects that persist long enough to overlap a later miss, identical feedback for blocked and damaging contacts, camera cuts that conceal the relevant separation, and multiple attackers whose cues are indistinguishable. Also inspect the no-hit case. A player should not hear or see a success cue simply because an animation reached its impact pose. A beautiful miss must still communicate that it missed.

## Acceptance and Claude prompt

Pass the presentation review when observers can identify the outcome and intended response from the delivered experience under the tested conditions. Pass correctness separately when the accepted outcomes match the current contract. A small study supports a bounded conclusion, not a universal percentage of clarity. Report participant experience and ambiguous cases instead of inventing representative player data.

**Prompt:** “Investigate this contact complaint without assuming whether it is logic or presentation. Build competing explanations, inspect both player views and the current event contract, and run a normal-speed comprehension review before revealing debug evidence. Propose the smallest repair supported by the comparison. Report correctness, readability, reference fidelity and untested conditions separately.”
''',[2,3,10,12])
add(2,'Make counterplay visible at the moment it matters',['S02'],'''
## Primary anchor

Riot Scruffy’s [2021 counterplay discussion](https://www.leagueoflegends.com/en-gb/news/dev/quick-gameplay-thoughts-may-14/) distinguishes tactical responses from broader strategic weaknesses. It argues for understandable responses and warns that excessive counterplay can make a kit unreliable. The whole article was read. Its examples concern League, so the following arena-fighter procedure is an original adaptation rather than a copied balance prescription.

## Original production experiment

Write a response map for one move before judging its spectacle. For each meaningful phase, state what the opponent can perceive, what choice remains, what input or position enables that choice and what the cost of a wrong decision is. A response that exists only in source code is not useful counterplay if the player cannot recognize when to use it. Equally, making every phase trivially interruptible can destroy the attacker’s identity.

Use a hypothetical heavy ground attack. Before commitment, the defender might reposition. During a readable preparation, they may choose to evade or challenge according to the approved system. After a miss, recovery might create an opportunity. These are design possibilities to test, not assumed current SMASH mechanics. The response map must be derived from the actual move contract before implementation. Do not invent a universal parry or immunity just to fill a checklist.

Create three test conditions: a novice sees the move without instruction, the same player receives a short explanation, and an experienced player faces varied timing. If explanation dramatically changes success, distinguish a communication problem from a physically demanding response. If neither group can act despite recognizing the tell, examine available time, movement constraints and view conditions. If experts always neutralize the move with little risk, the response may be too strong or the attack too predictable.

Observe choices, not only wins. A defender who deliberately gives ground has exercised agency even if they did not counterattack. A player who survives by accidental movement has not necessarily learned the move. Ask what they noticed and expected, then compare that explanation with the recording. Avoid coaching during the trial unless the condition explicitly calls for instruction.

## SMASH application and constraints

The current 1.1-second post-M1 recovery is a project approval, not a number this research can freely rebalance. Treat it as an existing boundary to understand. Similarly, the Spider-Man haymaker has a scoped carry exception; general grab guidance does not erase it. A candidate review can reveal a problem and propose a separate change, but it cannot silently rewrite approved timing to make the test easier.

Build a matchup coverage table around common defensive capabilities rather than only favorite heroes. Include close-range and ranged opponents, different screen positions and multi-attacker pressure. A move may appear fair in a clean duel while becoming unreadable when another effect obscures its preparation. The goal is a reasonable opportunity to understand and respond, not identical outcomes in every matchup.

## Failure signatures and acceptance

Fail on a response requiring an unavailable ability, a tell hidden by the attacker’s own effects, or a recovery window whose visual pose suggests continued danger after the threat ended. Also fail on “counterplay” that amounts to never interacting with the character. Record the tradeoff when a signature strength intentionally demands preparation rather than a last-moment reaction.

Pass a bounded trial when observers can describe at least one intended response and the tested system lets them attempt it with a meaningful consequence. Do not certify balance from a few matches. The artifact should be a response map, test conditions, observed misunderstandings and next experiment.

**Prompt:** “Map this move’s perceivable phases and opponent choices. Preserve current project approvals. Test whether failures come from comprehension, execution demand or unavailable options. Show the attacker’s intended strength alongside the defender’s realistic response, and propose changes only where evidence identifies a defect.”
''',[1,3,7,11])
add(3,'Protect character identity with a small set of playable promises',['S03'],'''
## Primary anchor

Riot’s [Sett development article](https://www.leagueoflegends.com/en-sg/news/dev/champion-insights-sett/) describes narrowing a grappler concept after clarity, frustration and animation-cost concerns, while retaining distinctive combat hooks. It also connects silhouette choices to the revised kit. The text was read; artwork and gameplay were not visually analyzed. The lesson below is an original method for controlling character scope.

## Original production experiment

A character becomes distinct through the decisions they invite, not through the number of effects attached to them. Begin with three playable promises: what situation the character seeks, what satisfying action they perform there and what vulnerability makes pursuing it interesting. Then identify which existing moves express those promises. If every move is a different unrelated spectacle, the kit may be expensive without teaching a coherent style.

For a hypothetical Wolverine review, the promise might involve committed pursuit and close-range pressure. For a hypothetical Hulk review, it might involve dominating a useful space through force and weight. These are proposed interpretive directions, not verified canon analyses or current game mechanics. Retrieve the relevant character dossier and actual reference footage before asserting signature behavior. The same “dash forward, explode, knock away” template should not be accepted merely because it has a new color.

Use a blind-description exercise. Give a reviewer the move purposes and decision patterns without names or cosmetic descriptions. Ask which archetype emerges and where the moves contradict each other. Then restore the character references and inspect whether the interpretation fits. This exposes kits whose identity exists only in their model, voice line or ability title.

Next perform a substitution test. Replace one move in the written plan with another roster member’s move. If the kit loses nothing meaningful, either the move is intentionally generic utility or the character’s design hook is weak. Generic utility is not automatically bad; it needs a clear role and should leave expressive space for the signature actions. Do not force every button to carry the entire character fantasy.

## Production consequences

Every paired grab, prop transformation and unique camera sequence creates obligations: target compatibility, contact alignment, interruption, cleanup, view readability and export/runtime verification. Put those obligations beside the move’s value. This makes scope review concrete. A sequence that adds little new decision-making but requires many exceptional handoffs is a candidate for simplification, not because quality should be lower but because effort should reinforce the intended identity.

For SMASH, current tool and rig rules matter. R6 body constraints apply to all heroes, including female heroes. Catalog/UGC hair must be real catalog content. Physical props may be meshes, while general effects follow spatial non-mesh rules with existing exceptions. None of these constraints excuses inaccurate silhouettes or unreadable attacks; they define the design space in which the team must solve them.

## Failure signatures and acceptance

Watch for a character whose optimal play contradicts their fantasy, a signature animation that never appears during effective play, or four moves that all solve the same spacing problem. Also watch for cosmetic exaggeration that hides important opponent information. A skin may change materials and details without destroying recognition of the underlying threat.

Accept the kit direction when its key decisions are explainable, its moves have complementary jobs and its production obligations are understood. This does not prove balance, reference accuracy or animation quality; those require their own evidence. Keep a short rejected-options record so future prompts do not repeatedly resurrect the same unfocused ideas.

**Prompt:** “Describe this character through three playable promises, grounded in the retrieved character packet. Map each current move to a job and identify redundant or contradictory decisions. Run the substitution test, list production obligations and preserve the smallest set of distinctive hooks. Do not invent canon or alter the live roster.”
''',[2,8,12])
add(4,'Budget uncertainty in horror without hiding the controls',['S04'],'''
## Primary anchor

Thomas Grip’s [2019 horror-design essay](https://frictionalgames.blogspot.com/2019/10/9-years-9-lessons-on-horror.html) discusses tension, narrative context, player agency and uncertainty, including cases where conventional engaging mechanics displaced fear. The complete article body was read; comments and linked media were not treated as evidence. This is a practitioner account, not a universal empirical law or a Roblox performance study.

## Original production experiment

Separate two kinds of uncertainty. Dramatic uncertainty concerns what might happen, what a sound means or whether a route is safe. Operational uncertainty concerns whether an interaction worked, which button is required or whether progress was saved. A horror game may deliberately cultivate the first while still needing to resolve the second. Hiding controls does not automatically create suspense; it can make the player distrust the interface.

Build a hypothetical maintenance-room scene. The player understands how to pick up a fuse and where it can fit. They do not know whether restoring power will expose a threat. The scene’s question is a choice with anticipated consequences, not a search for an invisible interaction hotspot. Record which facts must be clear, which are intentionally incomplete and which are left for later revelation.

Test two versions of the written encounter before expensive art. One gives an explicit objective but uncertain consequences; another uses vague directions and the same threat. In an authorized playtest, observe whether hesitation comes from considering danger or simply failing to understand the task. Ask for the player’s immediate interpretation after the moment rather than demanding that they narrate continuously and disrupt the atmosphere.

## Pacing and agency

Create a tension ledger with expectation, commitment, consequence and recovery. A sequence of constant loud events may leave no contrast or room for interpretation. Conversely, a long quiet interval without a meaningful concern can become empty travel. The ledger should state what the player is thinking about during each beat and why they choose to continue.

Give the player a coherent role. A technician might notice power routing; a rescuer might prioritize signs of another person. That role informs available actions and the meaning of props. It should not become an excuse for a wall of exposition. A small interaction can establish competence and responsibility more effectively than a long introductory monologue.

## Reliability beneath the illusion

Use a separate consistency audit for doors, sound sources, hiding spaces and pursuit rules. If a threat cannot reach an obviously reachable place, the player may discover a safe exploit that dissolves the intended tension. That finding does not justify making the monster unfairly teleport. Diagnose the mismatch between the world’s promise and its implemented behavior, then choose a deliberate correction.

Accessibility and comfort remain part of this review. Preserve essential information when a player reduces motion or plays at low volume. An alternative cue can communicate an actionable threat without revealing every narrative secret. Do not transfer a single-player horror allowance into SMASH’s competitive rules; this study is a separate genre exercise.

## Acceptance and Claude prompt

Pass when players understand what they can attempt while remaining meaningfully uncertain about the situation. Fail when confusion about controls, collision or progress is misreported as successful fear. Record actual observations and distinguish intended unease from frustration. No scene or player test was executed for this note.

**Prompt:** “For this horror encounter, list necessary operational facts and deliberately uncertain dramatic facts. Design a choice with readable controls and uncertain consequences. Propose a test that separates suspense from confusion, audit world consistency, and retain equivalent actionable information under supported accessibility settings.”
''',[5,7,10,11])
