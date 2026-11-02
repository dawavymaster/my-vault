---
title: "Teaching skill and measuring battlegrounds game feel"
tags: [research, deep-archive, battlegrounds, combat-design, roblox]
date: 2026-10-14
status: research-proposal
implementation: false
---
# Teaching skill and measuring battlegrounds game feel

## Why an arena needs a learning design

A large hero roster can make the first minute feel exciting and the second minute feel incomprehensible. The player recognizes a favorite character, presses several abilities, becomes trapped in an unfamiliar exchange, and cannot explain why the next action failed. A proposed onboarding system should teach the smallest set of concepts that unlocks useful play: movement, range, attack commitment, defense, confirmation, recovery, and one character-specific distinction. It should leave room for discovery without hiding the basic rules of participation.

The training proposals must teach SMASH's actual constraint: only G abilities may stun or knock down. An attacker's own move commitment is distinct from forcing a defender into hitstun. Ordinary visual flinches stay cosmetic with controls intact. Existing approved knockback and slowdown are not changed or blanket-prohibited here, and examples from other fighters do not authorize broader forced reactions.

This note extends the archive's RIVALS presentation study into learning and combat evaluation. It does not duplicate that trailer analysis or claim that a shooter and a battlegrounds fighter need identical interfaces. The new [RIVALS Ranked trailer](https://www.youtube.com/watch?v=RZqg9_snViY) is a verified publisher reference with metadata reviewed only. It is a candidate for studying how a competitive mode is communicated. No retention, conversion, skill improvement, or player satisfaction result is inferred from its existence.

## Teach a successful exchange, not a control dictionary

Propose an opening exercise in which a training opponent performs one readable attack. The learner first moves out of range, then guards it, then attacks the recovery. This demonstrates three different solutions to one problem. The player sees why movement and defense exist before being asked to memorize a full move list. An optional free practice area should remain available for people who already understand the genre, and the lesson should resume gracefully after interruption.

The opponent should respond to what the learner does rather than continuing an inflexible script. If the learner accidentally finds a valid alternative, acknowledge it. A tutorial that demands a particular button despite a sensible solution teaches compliance with the tutorial, not the combat system. At the same time, avoid granting success for an outcome that depended on an unexplained exploit or random behavior. The exercise should have an explicit learning objective and a small set of accepted demonstrations.

Use the same combat definitions as the actual game. A practice dummy that ignores guard direction or uses generous recovery timing can teach the wrong intuition. If training introduces a slower demonstration, label it and provide a normal-speed follow-up. The learner should understand whether difficulty changed because the opponent accelerated, because a new mechanic appeared, or because a previous explanation was incomplete.

## Make failure specific and immediately useful

After a failed exchange, describe one cause the player can act on. Examples of proposed feedback include attacking outside range, pressing during committed recovery, facing away while guarding, or spending an escape before the important threat. Do not show all possible causes at once. The feedback should follow the accepted game state and should not blame timing when the real reason was a network rejection or unavailable resource.

Provide a replay or brief training visualization only where it answers a question. A displayed contact region can clarify range. A simple phase strip can clarify when the attacker's own move commitment ends or, for a permitted G restriction, when defender control returns. It must not imply that ordinary hits disable defender controls. A ghosted path can clarify the difference between a dash direction and the current camera direction. These should be optional learning tools. They do not need to cover the live fight with debug information, and they should not expose competitive information that the normal rules deliberately hide.

Treat ambiguous feedback as a design defect rather than a player defect. If someone repeatedly presses an unavailable action, inspect the availability cue and the reason for the restriction. If a successful block looks like damage, inspect the pose, sound, and health presentation. More explanatory text is not automatically the best solution. A distinct reaction may teach the rule faster than a paragraph.

## A roster should teach identity through decisions

Character selection can explain a playstyle in one concrete situation. A bruiser might be described through the opportunity created by a blocked heavy attack; a mobile character through choosing an angle; a zoner through maintaining a useful distance. These are proposal examples, not assignments to the current roster. Avoid describing every hero only through adjectives such as powerful, fast, or unique. Show what a player chooses differently when using that character.

An introductory character trial can contain one basic exchange and one special interaction. The point is not to reveal every combo. It is to establish the character's tactical personality and one weakness. Showing only the strongest cinematic encourages selection based on spectacle while concealing how the character actually feels between ultimates. A clear weakness can increase appeal because the player understands what mastery will involve.

Keep common verbs stable where possible. If most characters share a dash input, a specialist variation should explain its difference rather than quietly changing every expectation. Shared controls do not require identical animations or identical tactical value. They provide a dependable starting point from which character-specific choices can become meaningful.

## Input differences belong in the design review

The official [Strongest Battlegrounds page](https://www.roblox.com/games/10449761463/The-Strongest-Battlegrounds) advertises console, PC, and mobile support. That is a useful comparison target, not proof of equal experience across those devices. SMASH should evaluate the actual simultaneous demands of movement, camera, guard, and abilities for each supported input method. A sequence that is comfortable with a mouse and keyboard may require more fingers than a phone layout realistically allows.

Roblox's [input documentation](https://create.roblox.com/docs/input) describes an action-oriented input system and detecting preferred input. For this proposal, describe actions independently of their physical bindings, then review each device mapping. A tutorial prompt should follow the active input method. A player switching from touch to a controller should not be left with obsolete instructions. This is a proposed usability requirement; no current SMASH input mapping was audited here.

Test camera movement while holding guard, selecting a target while dashing, and using an ability immediately after a movement change. These combinations expose problems that isolated button tests miss. Touch controls need a stable relationship to the player's thumbs, while controller focus must not unexpectedly move into a menu during combat. Review left-handed or remapped controls if supported. The objective is dependable intent, not visually identical layouts across screens.

## Measure a loop that produces evidence

Propose a small set of learning events: selecting a hero, entering practice, attempting a defense, succeeding at it, surviving a complete exchange, and entering a real match. These are definitions for future measurement, not current analytics. Avoid collecting every possible button press merely because it is available. Each event should answer a design question, and its interpretation should be checked with actual observation.

For example, repeated defense failures may indicate poor timing, unclear instructions, a difficult input combination, or an unreadable attack. An aggregate success rate cannot distinguish those explanations alone. Pair a small number of observed sessions with event data. Ask players to describe what they thought happened before explaining the intended rule. Their account often reveals a mistaken mental model that no additional dashboard chart would identify.

The selected metadata chapters of [Paraxa's JJS guide](https://www.youtube.com/watch?v=elWBcNDLNEg) include evasive baiting, defensive resource use, and character interactions. Caption retrieval was rate-limited, so the contents were not treated as verified mechanics. It remains a useful review candidate because those chapter topics suggest decisions that experienced players consider worth teaching. Future review should ask whether the examples are current and whether the advice depends on a particular opponent, character, or control method.

## Separate cinematic appeal from repeated-play quality

Use two different review sessions. In the first, a viewer sees a character introduction or ultimate once and describes its personality, scale, and clarity. In the second, players use the same character for repeated ordinary exchanges and explain where control feels reliable or frustrating. Do not assume that enthusiasm in the first session predicts enjoyment in the second. A long impressive cinematic may lose value if it repeatedly interrupts a crowded match.

Propose recording the time spent choosing actions, controlling movement, waiting through permitted G stun or knockdown, and watching G cinematic sequences. Ordinary cosmetic hit reactions should not add a forced wait. These observations should be interpreted in context rather than converted into a universal maximum. A major ultimate can justify more ceremony than a common strike. The design question is whether the permitted G waiting period expresses a meaningful earned event and whether both participants can still understand what follows.

## A practical review cadence

Begin with one hero and one opponent archetype. Test the neutral exchange, defense, one combo, one escape, and one ultimate as a connected experience. Batch changes that solve the same underlying confusion, then repeat that scenario once. Keep an issue record with the player's description, the observed event, the likely cause, and the next evidence needed. This avoids repeatedly polishing screenshots while the basic combat conversation remains unresolved.

The proposed exit criterion is that a new player can intentionally produce one success, recognize one mistake, and explain one counterplay option, while an experienced player can identify additional choices worth exploring. No such test has been executed in this research pass. The notes and video queue prepare that evaluation; they do not claim that reading references alone has made the game more responsive, balanced, or enjoyable.

## Related

[Battlegrounds study curriculum](Battlegrounds%20combat%20curriculum%20INDEX.md) · [Video candidates and review scopes](../Records/battlegrounds_media_candidates.json) · [Animation and production curriculum](Animation%20and%20production%20curriculum%20INDEX.md)
