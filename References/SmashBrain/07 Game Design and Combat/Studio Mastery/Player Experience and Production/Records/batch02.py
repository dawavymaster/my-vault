from author import *
add(5,'Realism as a consistent promise rather than a texture count',['S04'],'''
## Primary anchor

The world-consistency section of Thomas Grip’s [horror-design essay](https://frictionalgames.blogspot.com/2019/10/9-years-9-lessons-on-horror.html) describes how an exposed behavioral contradiction can break belief in a world. This note extends that narrow observation into an original review method for realistic environments and simulations. It does not claim that the source prescribes these Roblox procedures or that any new map was built.

## Original production experiment

Create a promise table for a small environment. Each row contains a visible affordance, the expectation it creates and the actual supported behavior. A waist-high barrier invites a different expectation from a sealed wall. A flexible hanging object implies motion. A door with a handle and an illuminated access panel suggests an interaction, while a distant facade may function as scenery. The purpose is not to make everything interactive; it is to make the distinction coherent.

Choose one hypothetical realistic training yard. Include a ramp, a short stair, a narrow doorway, a wet-looking floor patch and a movable prop. Ask reviewers to predict movement and interaction before testing them. Then compare predictions with the delivered behavior. If the floor visually promises low traction but behaves exactly like dry concrete, decide whether that is a harmless art convention, a misleading gameplay cue or an unnecessary simulation obligation. Document the choice rather than adding physics indiscriminately.

## Selective fidelity

Rank details by their effect on decisions. Collision continuity, camera clearance, contact surfaces and readable route boundaries may matter more than tiny surface scratches during movement. Close inspection reverses some priorities: a hero prop shown in a cinematic may need accurate proportions and material transitions. A single global label such as “realistic” does not tell the artist which view or interaction is decisive.

Build a viewing contract: normal gameplay distance, close presentation view and worst-case camera angle. For each, identify the features that carry the intended material or structure. Review the same asset under representative lighting rather than only its flattering render. If a shape reads correctly only when bloom hides it, the modeling and presentation problems remain unresolved.

For a proposed SMASH skin review, preserve blocky R6 bodies while assessing added suit pieces. Bulky shells can distort the intended silhouette even when they contain many polygons. Seams, shaded fabric and material transitions should explain construction without covering the character in unrelated detail. Hair must remain a verified catalog/UGC choice; this research cannot authorize modeled hair to solve a likeness problem.

## Physics and performance checks

Do not infer physical correctness from a visual render. A convincing heavy object still needs deliberate mass, movement and contact behavior when interaction is in scope. Equally, physical complexity should not be increased solely because the model looks expensive. Decide which objects are decorative, which affect navigation and which enter simulation. That classification reduces ambiguous behavior and makes performance testing meaningful.

Measure cost in representative scenes. An isolated prop test cannot establish that a crowded map will perform well. Record visible instance density, camera route and relevant state. If a lower-detail version is proposed, compare whether it preserves the silhouette and affordance at the intended distance, not merely whether a numerical budget fell.

## Acceptance and Claude prompt

Pass when important visual promises agree with supported behavior and the object reads at its intended viewing conditions. Fail on false doorways, snagging collision, inconsistent step response or a skin whose detail destroys reference proportions. Keep aesthetic, interaction and performance findings separate so one passing dimension does not conceal another failure.

**Prompt:** “Audit this environment or asset by the expectations it creates. Build a visible-promise versus supported-behavior table, choose decisive viewing conditions and identify the highest-value fidelity gaps. Preserve project body and hair rules. Require actual runtime evidence for physics claims and comparable views for visual acceptance.”
''',[4,9,12])
add(6,'Turn a trend premise into a replayable social round',['S06'],'''
## Primary anchor

The [2023 Xbox Wire interview with Fall Guys Creative lead Miguel Rafael](https://news.xbox.com/en-us/2023/05/10/fall-guys-creative-mode/) describes an obstacle-based creation tool used by the internal team and opened to players. The interview body was read; linked demonstrations were not watched. This is a historical production example, not proof that user-generated content or novelty guarantees retention.

## Original production experiment

A trend game often begins with a premise that can be understood from a thumbnail: steal an absurd object, survive a ridiculous event or transform into something unexpected. That may earn the first attempt. The second and tenth attempts need a repeatable decision structure. Write the premise in one sentence, then temporarily remove its meme skin. What does the player choose, what changes because of that choice and what creates a story they can share with another person?

Build a hypothetical social round where players carry unstable cargo through a changing route. The comic appearance is optional during the first prototype. The important choices are route risk, timing, helping or competing and recovering after a mistake. If the unskinned version contains no meaningful decisions, adding louder effects or more rare items may prolong novelty without creating a durable activity.

## Three-round review

Propose a test with three consecutive rounds and record a different question each time. Round one examines comprehension: can players explain the objective and identify their own contribution? Round two examines learning: do they try a different strategy based on what happened? Round three examines variation: does a changed situation create a fresh decision rather than merely rearranging decoration?

Keep the participant group and social context visible in the record. Friends can make a weak activity enjoyable through their own conversation, while strangers may reveal unclear cooperation rules. Neither result should be generalized without context. Observe moments where players choose to interact, not just whether they remain in the server. Avoid inventing a retention percentage from a small informal session.

## Content pipeline and moderation boundaries

If community creation is later considered, define what a valid round must provide: reachable completion, understandable start, recoverable failure, reasonable duration and bounded resource use. These are proposed acceptance requirements, not claims about Fall Guys’ current validation. A creative tool needs a review process that protects playability without forcing every level into the same template.

For a Roblox project, also separate public-facing content rules from internal research. A funny reference caption is not automatically appropriate on an in-game sign. Reuse the project’s actual content constraints and review generated text before import. No account, publishing or user-generated-content system is created by this study.

## Failure signatures and acceptance

Watch for rounds decided before the player has understood the rules, long spectator downtime, rewards that overwhelm the activity’s purpose and a dominant strategy that removes the social interaction. Another warning sign is a content plan that depends entirely on producing new memes faster than players tire of them. Variation should alter useful decisions, not only visual noise.

Pass the concept gate when players can learn, choose and recount an event caused partly by their decisions. The production gate asks whether the team can add a new round without breaking the shared rules. Ethical retention means giving players a reason to return and a clear stopping point, not punishing absence or hiding the exit behind a reward countdown.

**Prompt:** “Strip the trend premise to its playable decisions. Design three rounds that test comprehension, learning and meaningful variation. Explain where the social story comes from and how future content stays valid. Keep novelty, observed enjoyment and long-term retention as separate claims.”
''',[7,8,12])
add(7,'Test onboarding through unassisted transfer',['S05'],'''
## Primary anchor

In the [2024 Team Asobi interview](https://blog.playstation.com/2024/09/09/astro-bot-how-team-asobi-created-a-unified-vision-for-fun/), developers describe testing gameplay ideas with simple models before art refinement, and the studio head discusses responsibility toward novice players. The interview was read as text. The following transfer test is an original procedure, not a reported Astro Bot study.

## Original production experiment

An onboarding sequence has not taught an action merely because the player followed a highlighted button. The stronger question is whether they can recognize when the action is useful in a slightly changed situation. Design the teaching moment and the transfer moment together. The first introduces the relationship; the second checks whether the player understood it without repeating the same instruction.

For a hypothetical arena introduction, teach a basic attack against a clearly readable target, then present a new spacing situation where attacking immediately is not the only useful choice. Observe whether the player understands reach, commitment and recovery. Do not secretly change those rules between examples. If the transfer condition introduces several new demands at once, failure becomes hard to diagnose.

## Separate the learning layers

Distinguish control discovery, action execution, result interpretation and tactical use. A player may know the button but not see whether it connected. They may recognize a hit but misunderstand why the next input is unavailable. They may execute correctly yet have no reason to choose that action in a real fight. Each layer needs different evidence and a different repair.

Use the current SMASH post-combo recovery of 1.1 seconds as a constraint to communicate, not a value to alter for onboarding convenience. Preserve BZ1 locomotion and unchanged fliers. If a practice exercise requires a temporary controlled scenario, label it as a proposal for a test environment and ensure the real game’s rules remain clear. Do not train the player on behavior the actual match does not support.

## A small test protocol

Recruit for the question. A veteran developer can evaluate clarity details but may unconsciously fill gaps a new player cannot. Record prior genre and device experience. Give the player a goal in ordinary language, then observe without correcting every hesitation. Intervene only under a declared stopping condition, and record the intervention. A coached success is not an unassisted success.

After the transfer attempt, ask the player to explain what they believed would happen and what changed their mind. Avoid leading questions such as “Did the red flash help?” Ask what they noticed first. Compare the explanation with the recording. This can expose a misleading decorative cue that the designer did not realize carried more weight than the intended instruction.

## Failure signatures and acceptance

Fail on a tutorial that teaches button pressing without result interpretation, blocks exploration with repeated modal text or requires memorizing all four abilities before one meaningful action. Also fail when the transfer task is solved accidentally and the team counts it as learning. Record the specific misunderstanding instead of labeling the player careless.

Pass a bounded learning gate when a participant can use the concept in the changed situation and explain the relevant relationship. Do not extrapolate to every player or device. Follow with a normal match observation to see whether the lesson survives competing attention. A polished onboarding scene should shorten the distance to meaningful play, not become a separate game that hides the real one.

**Prompt:** “Define what this onboarding moment is meant to teach, then create an unassisted transfer situation that changes only one important condition. Separate control knowledge, execution, interpretation and tactical choice. Preserve current rules, record coaching and propose repairs to the specific misunderstood relationship.”
''',[1,2,6,8])
add(8,'Design reasons to return that respect time away',['S08'],'''
## Primary anchor

Nintendo’s [Splatoon 3 developer interview, part two](https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-7-splatoon-3-part-2/) describes adding expressive collections and hobby-like activities alongside battle mastery. Developers discuss lockers, cards and organizing varied contributions into a coherent world. The full interview text was read. It does not establish retention outcomes or endorse every collection mechanic; the ethical return model here is original.

## Original production experiment

Distinguish three reasons a player might return: improving at the core activity, expressing an identity and exploring new situations. A healthy plan can support more than one without forcing every player through all of them. Write the return promise in player language. “I want to try that matchup differently” is different from “I will lose something if I do not log in tonight.” Treat the difference as a design decision, not a cosmetic wording change.

For SMASH, a proposed return path could highlight a previously used hero, a clear practice goal and a genuinely changed encounter. Cosmetic collection may support identity, but it should not conceal whether an item changes gameplay. Do not infer that every researched character belongs in the released roster. New research, new skins and new playable kits have separate approval and production costs.

## The absence test

Create written scenarios for a player returning after a day, a week and a much longer break. Ask what they have forgotten, what changed and what they can do immediately. The interface should help them regain orientation without shaming them or burying the core activity under expired offers. If the game relies on a missed streak penalty to create urgency, examine whether that supports the intended player relationship.

Test a returning player with an honest summary of meaningful changes and a direct path into a familiar activity. Observe whether they can distinguish new content from required relearning. Do not label every patch “essential” or ask the player to inspect a long changelog before acting. Keep optional discovery available after they regain control.

## Collection and progression review

For each proposed reward, state what it represents, how it is earned, whether it affects power and how a player can understand the commitment. Avoid reward systems whose value depends on opaque odds or misleading scarcity. This is a design principle for the proposed project, not a legal assessment or a claim about another studio’s economy.

Evaluate the activity without the reward animation. If the player would not want to repeat it at all, a reward may be compensating for a weak loop rather than enriching it. Then evaluate the reward without a countdown. If its appeal collapses, distinguish genuine interest from urgency pressure. These thought experiments guide later playtests; they are not measured results.

## Failure signatures and acceptance

Watch for a returning player who cannot find the familiar mode, a cosmetic preview that implies unavailable abilities, or a progression system that turns old content into compulsory chores. Also watch for a calendar that demands more content than the team can review well. Sustainable production may mean fewer meaningful updates with clear purposes rather than constant shallow novelty.

Pass when the return promise is understandable, the player can resume a satisfying activity and optional goals remain transparent. Measure return behavior alongside qualitative reasons, not as a single moral verdict on the design. A short session can be successful if it delivers the intended experience and respects the player’s time.

**Prompt:** “Describe why a player would return through mastery, expression or discovery. Run the absence test for several intervals, audit reward transparency and separate genuine value from urgency. Propose a sustainable content cadence and a direct reentry path without changing the live economy or roster.”
''',[3,6,7,9])
