from author import add

add(47,'Separate perspective assistance from competitive truth',['S49'],r'''
## Primary anchor and inspected evidence

Nintendo's Kirby developers describe camera-aware attack assistance, forgiving landing interpretation and coordinated camera/environment adjustments for a single-player-oriented 3D experience. The interview body was read. One official still was inspected: a pink character sits centrally over a metal platform, bright green edge strips contrast with blue-gray surfaces, and a dark gap separates foreground and distant ledges. A still cannot establish landing timing or collision behavior. [Interview](https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-4-kirby-and-the-forgotten-land-part-2/) · [Inspected still](Records/References/Kirby-Height-Cues-Official.jpg).

## Original production distinction

A player can correctly press an input while misunderstanding depth. That is different from an unavailable action, a delayed response or a deliberately missed attack. In a competitive arena, correcting one player's perception by silently enlarging a hit can create a contradictory result for the defender. The useful lesson is to inspect perspective errors before prescribing assistance, then define which game modes and observers may receive any proposed change.

Start with three representations: the world-space action contract, the image seen by each participant and the player's interpretation. Keep them separate in the review packet. A screen overlap is evidence about appearance; it is not automatically evidence that the world-space volumes intersected. Conversely, a correct intersection can still be communicated badly through the camera or animation.

## A proposed SMASH investigation

Use an approved ground attack near a ledge in a private future test. Capture attacker, defender and observer views of the same event, together with the current authoritative outcome and relevant state. Include a hit, a narrow miss and a target above the attack. Do not change hitboxes, movement, recovery or camera during the baseline capture.

Ask reviewers to identify the apparent direction, target and contact moment without seeing the result first. Then reveal the trace. A disagreement can direct further work: a limb silhouette may imply a larger reach; the camera may flatten a height difference; a bright effect may suggest contact before the active window. These causes require different revisions. Increasing reach indiscriminately may conceal the initial visual defect while creating a balance defect.

For a separate noncompetitive platformer prototype, the acceptance contract might intentionally permit a forgiving input interpretation. That would still require precise boundaries, held-input behavior, repeated-input behavior and tests near invalid surfaces. This study proposes no such change to BZ1 locomotion or approved flying profiles. Genre transfer is a question to evaluate, not permission to copy a mechanic across games.

## Environment cues before mechanic changes

The inspected still supports a narrow observation: contrasting marks make several platform edges visually distinct from surrounding surfaces. It does not prove that players understood those marks or that every marked surface is reachable. For an original experiment, compare a candidate ledge with and without a restrained boundary cue while preserving geometry and camera. Record whether observers identify the same safe surface and height relationship.

Do not turn every surface into a glowing objective. A cue system needs consistent meanings and a hierarchy: traversable edge, decorative seam and hazard boundary should not all compete with identical emphasis. Review at the actual gameplay distance, including low contrast backgrounds and active effects. A beautiful close-up texture can remain unreadable from the camera used for decisions.

## Failure signatures and acceptance

Fail the diagnosis if it treats camera overlap as authoritative contact, hides a defender contradiction, or revises mechanics before comparing the delivered views. Fail the proposed art revision if it introduces a new false affordance. Leave timing untested if only stills were available. A pass requires a bounded explanation connecting the observed disagreement to a specific revision and the views that must be checked afterward.

For Claude, use: “Compare these three views and the event contract. List apparent contact separately from actual contact. Identify the first perspective ambiguity and one visual revision that preserves approved mechanics. Explain what would remain unknown until playback and participant review.” This is an unexecuted evaluation task; reading the source does not demonstrate that Claude can reliably judge competitive fairness.
''',[1,13,31,48])

add(48,'Budget simultaneous threats without flattening combat mastery',['S50'],r'''
## Primary anchor

Sloclap's combat account describes Sifu's intention to surround and challenge the player without overwhelming them with simultaneous aggression. It discusses defensive choices, positioning and environmental options within its single-player combat design. The full main article was read; the embedded clip and audio were not reviewed. This is developer intent, not a measured claim about our players. [Sloclap account](https://blog.playstation.com/2021/11/18/how-sifus-kung-fu-combat-works/).

## Original production problem

An encounter can contain many enemies but only a few meaningful decisions at a time. Counting enemies alone misses whether their attacks require compatible responses. Two individually fair threats can become impossible together if one demands staying still and the other demands moving during the same committed interval. Conversely, threats that always wait politely may make the crowd feel decorative.

Build a threat-overlap ledger before adding more effects or enemies. Each threat gets an observable cue, decision deadline, viable response set, commitment interval, consequence and recovery opportunity. Use actual authored timing only when available; otherwise label the values unknown. The ledger is an analytical aid, not a universal combat formula.

## Proposed crowd exercise

For a hypothetical PvE arena, place a close attacker, a distant projectile attacker and an environmental hazard around one player. First evaluate each separately. Then evaluate pairs and finally the full arrangement. Record whether the player can perceive the incoming demand and whether a legal response exists under the current state. Do not assume a death proves unfairness or survival proves clarity.

Consider a deliberately simple example without numerical claims: a close attack can be avoided by moving outward, while the hazard is about to occupy that outward route. The useful question is whether another route remains visible and available. If the only escape is already blocked by an unseen enemy, the failure may be encounter composition. If a clear route exists but the cue is masked, the failure may be presentation. If the player used the correct response but remained locked in a previous action, inspect transition ownership and the current action contract.

## Preserve mastery and genre boundaries

A threat budget need not mean a fixed rule that only one enemy can attack. Designers can sequence compatible demands, create moments of compression, or give players meaningful ways to interrupt or reposition. Every such proposal needs clear consequences. Do not make enemies secretly harmless whenever the player struggles without considering whether that undermines learning or misrepresents the challenge.

SMASH's human opponents cannot simply be scheduled like PvE actors. In PvP, overlapping threats require map, information, spawn and mode-design analysis, not invisible control over other players. Approved stun, grab, recovery and movement rules remain fixed in this research exercise. A cinematic crowd shot also has a different purpose: it may stage readable action for the viewer, but that staged timing does not establish a fair multiplayer encounter.

## Production and performance implications

Separate perceptual overload from computational load. A scene may run smoothly but present incompatible demands, or be easy to understand while stuttering on a target device. Create independent review rows for decision readability and measured workload. Reducing particle counts can help cost without solving a blocked response; reducing enemy aggression can change difficulty without fixing a performance spike.

The practical handoff is one annotated encounter timeline, not a request for “more intense combat.” Mark which actors own the foreground at each beat and which cues must remain perceptible. For future audio review, include simultaneous threats rather than judging favorite sounds in isolation. No audio listening or runtime test occurred here.

## Failure checks and Claude task

Reject a review that gives every threat an independent pass without checking their combination. Reject a claim of fair counterplay that ignores action locks, camera state or an unavailable route. Reject numerical success targets invented without player or build evidence. Accept a proposed revision when it names the conflict, preserves the intended mastery demand and specifies the combination test needed next.

Prompt: “Given these threat contracts and actual encounter captures, identify conflicting response demands and masked cues. Separate PvE scheduling options from PvP rule changes. Propose the smallest encounter revision, preserve current SMASH timings, and state the scenarios that could disprove your diagnosis.” The intended output is a testable decision, not certification of fun.
''',[2,14,16,47])

add(49,'Design shared resources for cooperation under disagreement',['S51','C03'],r'''
## Primary and community evidence

In a Ghost Ship Games Reddit AMA, accounts presented as studio staff discuss keeping traversal tools stable because of their cooperative role and preferring deeper existing classes over new ones at that time. Separately, one participant reports teammates consuming supplies and triggering extraction against others' wishes. Selected relevant exchanges were read, not the entire thread. Staff testimony and an unverified player anecdote are distinct evidence classes; neither establishes current behavior or prevalence. [AMA](https://www.reddit.com/r/DeepRockGalactic/comments/fas22v/ama_we_are_ghost_ship_games_we_made_a_game_with/).

## Original design problem

Cooperation is not only the happy path where everyone communicates and agrees. A shared resource can produce conflict because participants have different needs, knowledge or session goals. Calling every disagreement griefing prevents a useful diagnosis. Conversely, assuming every harmful action is innocent can leave a serious abuse opportunity unexamined.

For any proposed co-op mode, inventory the actions that change another player's options: spending a shared reserve, starting an irreversible stage, closing a route, taking a unique item or ending a session. Record who may initiate the action, who receives notice, whether it can be reversed and what happens when someone disconnects. This is a rights-and-consequences review, not a mandate to add voting everywhere.

## Hypothetical shared-supply test

Imagine a team with one supply cache. Player A has little ammunition; player B wants to leave quickly; player C is exploring. Create three paper scenarios: all agree, nobody uses voice chat, and one person intentionally consumes more than their apparent need. The exercise does not assume the live game has such a cache.

Compare candidate rules by consequences. A personal allocation may protect minimum access but reduce generosity. A fully shared pool may allow flexible help while exposing conflict. A confirmation prompt may communicate intent but also interrupt urgent play. A vote may protect agreement yet let absent or hostile participants stall the group. Write these tradeoffs before selecting a rule, and do not present one as universally cooperative.

The key observation is whether each participant can understand what is happening and recover from ordinary mistakes. Include a late joiner who missed earlier communication. Include an experienced player who assumes the group wants a speedrun. Include an accessibility context where voice communication is unavailable. These cases test the design's information assumptions without labeling any player type as inherently problematic.

## Role absence and replacement

A team ability can be valuable without making its owner an unpaid servant. Test whether an absent role makes the objective impossible, merely slower or differently approached. If a role is mandatory, the matchmaking and session contract must make that dependency clear. If it is optional, do not advertise it as essential and then silently bypass it.

For a hypothetical SMASH cooperative challenge, character selection should not accidentally make a mission unwinnable unless that constraint is explicit and intended. Preserve current roster and movesets. A paper capability matrix can reveal dependencies before anyone changes a hero. Review transport, rescue, area control and information separately rather than treating all support actions as interchangeable.

## Evidence and acceptance boundaries

The AMA player's report is a useful adversarial scenario, not proof that a particular voting system is needed. No reported incident was reproduced. No staff identity was independently audited beyond the AMA's presented roles. Historical comments about planned content are not current roadmap promises.

Pass a proposal only when it handles ordinary disagreement, accidental activation, unavailable communication and departure without hiding who bears the cost. Fail it if it rewards one player by silently exhausting another's essential resource, or requires endless consensus for routine actions. Actual playtests must observe both the initiator and affected participants.

Claude prompt: “Map the shared actions in this proposed mode. For each, show authority, notice, reversibility and departure behavior. Compare two policies under accidental and intentional misuse. Preserve player autonomy and explain what must be observed before choosing. Treat the community report as a scenario, not population evidence.” This produces a bounded design review, not a social-success forecast.
''',[17,24,35,53])

add(50,'Make challenge variants reproducible before calling them replayable',['S52'],r'''
## Primary anchor

Frictional's October 2023 Bunker update lists custom settings, altered resource and save constraints, randomized elements and a training area. Its patch record also documents fixes to state persistence, transitions and presentation. The main announcement and patch list were read. No mode, trailer or client was played; the record establishes historical changes, not their present correctness or effect on retention. [Official update](https://frictionalgames.com/2023-10-amnesia-the-bunker-halloween-update-launch/).

## Original production distinction

A challenge variant changes the decision problem. A random variant changes some inputs. Neither automatically creates meaningful replay value. Before comparing variants, preserve enough configuration to know what was actually experienced. Otherwise a designer may attribute difficulty to enemy behavior when the resource distribution or save policy changed too.

Define a scenario receipt with build revision, mode, relevant options, starting resources, known random seed if the implementation exposes one, party composition and device context. Mark unavailable fields unknown. A seed alone is not a full replay guarantee: changed code, timing, player actions or external state may alter outcomes. This document proposes a receipt format and does not assert determinism in Roblox or another game.

## A hypothetical horror variant exercise

Start with a baseline route containing a resource decision and a safe return opportunity. Create one variant that changes resource availability and another that changes the safety of pausing. Keep unrelated variables stable as far as the prototype permits. Ask what decision each variant is intended to create. “Harder” is insufficient: is the player planning farther ahead, choosing a riskier route or deciding when to stop and recover?

Then combine the variants. A resource constraint that was interesting alone may become tedious when the player cannot inspect inventory safely. A save constraint can make failure more costly without making the underlying choices richer. Review the combined experience for comprehension, recoverability and desired tension. No real player response is assumed.

Include an early-exit case. If the player needs to stop, distinguish an intentional in-world risk from an unnecessary real-world penalty. A proposed challenge mode should state what it changes and let the player make an informed choice. Do not use uncertainty about saving or lost progress as an engagement tactic.

## Training and comparison

A practice environment should isolate the skill the variant tests while retaining the relevant cue and consequence relationships. If training removes every source of uncertainty, success there may not transfer. If it repeats the full punishment cost, it may discourage useful experimentation. The correct compromise requires observing learning and transfer, not copying a famous game's mode labels.

For SMASH, this applies to optional private challenge scenarios or future PvE experiments, not unauthorized edits to competitive timings. Keep approved movement, R6 structure and current stun/grab exceptions. A test variant that changes a hero's recovery is a rule change and must not be smuggled into a content experiment.

## Release and regression cases

Configuration testing should include entering a mode, retrying, returning to a menu, reconnecting where supported and loading an existing save if applicable. A mode can look correct at entry yet retain a previous option after restart. A difficulty label can update while behavior does not. These are candidate failure cases, not findings about the live game.

Distinguish authored randomization from broken persistence. An item relocating because a new run intentionally regenerated it is different from an item unexpectedly changing during an intended continuation. The receipt should state which boundary permits regeneration. That gives QA a concrete expectation instead of an argument about whether unpredictability is atmospheric.

## Acceptance and Claude prompt

Pass a proposed variant when its intended decision, changed variables, continuation policy and comparison cases are explicit. Fail it when replayability is inferred from option count, when several variables move without documentation, or when a random result cannot be attributed to a versioned scenario. Retention remains a separate future question requiring appropriate evidence.

Prompt: “Design two bounded challenge variants from this baseline. Explain the new decision, record all changed variables and identify interactions when combined. Provide a scenario receipt and restart/continuation cases. Do not invent seeds, measured difficulty or player enjoyment. Preserve the approved competitive rules.”
''',[14,23,30,51])
