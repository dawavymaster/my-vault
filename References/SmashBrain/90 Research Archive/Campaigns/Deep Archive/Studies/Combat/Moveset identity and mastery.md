---
title: Moveset identity and mastery
tags: [research, combat, movesets, balance, counterplay, fighting-games, arena, design]
date: 2026-10-14
---

# Moveset identity and mastery

Related: [Responsive combat states](Responsive%20combat%20states%20and%20fair%20network%20feedback.md) · [Combat readability and camera feedback](Combat%20readability%20and%20camera%20feedback.md) · [Character research index](../../../Quality%20Expansion/Character%20index.md) · [Owner preferences](../../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Media candidates](../../Records/combat_craft_media_candidates.json)

This is an original design study for future authorized arena-combat work. It does not change the roster, current ability assignments, damage values, balance, or animations. Proposed examples are intentionally separated from current implementation and from character canon. The project's governing constraint is **only G may stun or knock down**. Ordinary abilities cannot gain hitstun, forced stagger, immobilization, forced recovery, or a compulsory juggle sequence through the wording of a design exercise.

## Primary developer context

Riot's published 2XKO balance philosophy describes cross-disciplinary champion teams and early involvement from specialized high-skill QA. It considers play across skill levels using matchups, pick and win rates, team combinations, and move usage alongside player experience. Its discussion of movement and disengagement shows why changes to one strong pattern can affect a game's broader identity. These are useful questions for research; 2XKO's tag systems, hitstun, blockstun, frame data, and historical balance thresholds are not SMASH requirements. [Primary developer article](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/)

The official GDC description of id Software's DOOM talk identifies aggression, speed, and taking resources from adversaries as elements of its combat philosophy. That single-player example can help frame a study of incentives, but it does not establish that the same rewards or enemy behavior belong in a multiplayer arena. The complete talk has not been watched in this pass. [GDC session record](https://www.gdcvault.com/play/1024940/Embracing-Push-Forward-)

The official GDC video descriptions also verify developer presentations about God of War's combat perspective and Ghost of Tsushima's melee combat. They are candidates for later close study, not evidence that their complete systems have been analyzed here. The following framework is independent production analysis, with its own hypothetical exercises and acceptance criteria.

## Give a character a repeatable decision identity

A character's gameplay identity is more useful when expressed as a recurring decision than as a list of powers. Powerful, fast, magical, or technical can describe appearance without explaining how the player approaches a fight. A stronger design statement identifies what the character tries to create: a clean approach lane, a precise range advantage, a predictable opponent commitment, or a temporary spatial arrangement. This gives the kit a purpose beyond four visually different damage events.

Write the desired decision in ordinary language. For a hypothetical speedster, the question might be when to commit to a clear travel direction and where to finish. For a hypothetical construct user, it might be how to place a readable shape that improves the next exchange. These are design proposals, not claims about the roster's current abilities. The wording should be specific enough to reject a move that looks attractive but does not support the intended interaction.

Then write the opponent's corresponding decision. If the attacker chooses an approach lane, the opponent should have relevant information about that commitment and a meaningful available response under the existing rules. If the kit controls space, the opponent should be able to recognize which region is contested and what remains open. Identity becomes compelling when both players understand the contest, not when one player performs an elaborate animation while the other can only wait.

## Describe options before choosing numbers

An ability has several dimensions: useful range, directional coverage, commitment, mobility, targeting demands, resource cost, reliability, and information provided to the opponent. Damage is only one dimension. Two moves with identical damage can serve very different purposes if one requires a narrow read and the other covers several escape directions. Conversely, four distinct visual effects may still be redundant if all solve the same situation at the same cost.

For a proposed kit review, make a compact option map. Describe what each move is good at, what it struggles against, what the player gives up by choosing it, and which other action becomes attractive afterward. Do not force every move into a rigid rock-paper-scissors chart. The map should reveal real decisions and overlaps, not invent weaknesses to fill a template. Some overlap is helpful for accessibility; complete overlap makes selection cosmetic.

Evaluate mobility and offense together. An action that approaches, tracks, attacks a wide area, and exits safely may carry more practical power than its damage suggests. A long cooldown alone does not explain what the defender can do during its use. Ask which benefits are essential to the character fantasy and which are accidental conveniences. Any proposed tuning still requires authorized gameplay testing; this note does not prescribe a nerf or a universal formula.

## Preserve an understandable skill floor

A welcoming skill floor means a new player can perform a recognizable action, understand its result, and discover a useful next choice. It does not require every attack to aim itself, every input to cancel everything, or every mistake to be harmless. The player should be able to explain why a move missed or why a chosen range was poor without first learning undocumented timing exceptions.

Use a simple first-session learning route in a future prototype: one reliable close-range action, one distinct range or movement choice, one clearly communicated defensive option already supported by the game, and an understandable G condition. This is a teaching sequence, not an instruction to replace the existing control layout or add mechanics. Teach the purpose of a move before asking the player to reproduce a complicated sequence of inputs.

Look for accidental execution barriers. A move may appear difficult because its input buffer is inconsistent, its camera hides the target, or its effect does not distinguish a miss from a hit. Those are quality problems, not meaningful mastery. Remove uncertainty in the interface and feedback before deciding that a character needs simplified strategic choices. The player should spend effort reading the fight rather than deciphering unreliable controls.

## Build a ceiling from judgment and expression

Higher mastery can come from spacing, anticipation, path selection, cooldown awareness, terrain use, and choosing between plausible options. It can also come from precise execution when the rules make that precision meaningful and consistent. The ceiling should reward something the player can practice and recognize. Hidden state bugs, unreliable animation cancellation, and unexpected camera displacement should not become the unofficial advanced technique.

For a proposed mastery ladder, identify three increasingly demanding uses of the same move. The beginner uses it at an obvious safe opportunity. An intermediate player selects the right distance or angle. An advanced player predicts an opponent's commitment and positions early enough to exploit it. The move remains understandable at each level; the sophistication comes from the decision and setup rather than adding invisible exceptions.

Check that advanced expression leaves room for response. A technically demanding sequence is not automatically healthy if its reward removes the opponent's participation for an excessive period. In this project, ordinary attacks must not generate compulsory stun chains at all. Mastery should therefore be evaluated through controllable exchanges, positioning, and successful reads rather than importing a traditional fighter's hitstun combo assumptions.

## Distinguish a sequence from a guaranteed combo

A stylish sequence can be a series of related decisions while the opponent remains active. The attacker approaches, changes angle, reads an escape, and chooses the next attack. The defender can move, redirect, or use eligible actions between those decisions. Calling that a combo in promotional language should not cause engineering to create a forced reaction state that makes the sequence unavoidable.

When writing production requirements, state whether each continuation is guaranteed, conditional, or merely visually compatible. Under the current owner constraint, ordinary move chaining must not rely on newly added stun or knockdown. A follow-up can be attractive because of spacing, the opponent's voluntarily committed action, or an existing approved rule. It must not be guaranteed by silently disabling the target's next input.

G is a distinct category with explicit permission for stun or knockdown, but that permission is not an unlimited design budget. A G concept still needs a clear trigger, target scope, finite duration, interruption handling, and return to play. Its spectacle should communicate a decisive moment without rewriting ordinary combat rules. A visually impressive G cannot compensate for a kit whose regular movement and choices feel unresponsive.

## Make commitment legible from both sides

The attacker should know when a chosen action has committed and when another request is eligible. The defender should see enough to understand the threat's direction, range, and phase. These needs can conflict: an instantaneous-looking attack may feel sharp for its user while providing little information to everyone else. The solution is not automatically to slow every move. Examine earlier body preparation, sound, trajectory, and predictable range before selecting timing changes.

A useful design review separates a read from a reaction. Some situations are meant to reward anticipating an opponent's choice before the active moment. Others should provide enough visible warning for an available response. Do not describe every theoretically avoidable attack as reactable. Record which kind of decision is intended and test whether players actually receive the information needed for it under relevant latency and camera conditions.

An impressive flourish can also obscure commitment. If a character spins after the dangerous part has ended, the opponent may misjudge when space becomes safe. If a pose seems finished while the attack remains active, the defender may enter a misleadingly quiet area. Align the most important visual phase transitions with the gameplay contract, and make any residual flourish clearly secondary.

## Design for the arena rather than an isolated duel

A move can be fair in a one-on-one test and oppressive when several participants overlap. Long-range coverage, persistent effects, off-screen pressure, and escape denial combine differently in a crowded space. Review the kit at the intended encounter scale. A beautiful duel recording cannot establish that the same effect, camera, and targeting behavior remain readable in a multi-character fight.

For a proposed arena test, record whether a threatened player can identify the source and direction of the most important attack. Separate failures caused by visual clutter, map occlusion, target selection, and the number of simultaneous demands. Do not solve every problem by adding more arrows, outlines, or warning sounds; those can create a second layer of clutter. Reduce redundant information before introducing a new channel.

Treat forced camera sequences with particular care. A G participant may enter an authored cinematic, but uninvolved players still need their own view and current world information. Define what happens to nearby interactions without assuming the whole server should freeze. This note does not authorize a new invulnerability rule, damage immunity, or global pause. Such choices are gameplay decisions that must be explicit in any later implementation brief.

## Four original identity exercises

For **Superman**, explore a visual and decision language of clear commitment and concentrated force. A study could compare a direct, readable approach with a more patient ranged threat, asking when each becomes the better choice. Ordinary contact stays compatible with defender control. Earth-to-space spectacle belongs in the separately specified G cinematic rather than being smuggled into a normal attack as a forced launch. These are proposals, not current moveset facts.

For **Flash**, explore route choice and decisive direction changes. The player should feel fast because motion starts cleanly and the path is coherent, not because the opponent loses input while afterimages fill the screen. A practice exercise can reward finishing in a useful position after a committed pass. A world-circling cinematic and a Mawarikomi-inspired camera orbit can enrich G presentation, while ordinary arena play still needs a stable readable viewpoint.

For **Green Lantern**, explore deliberate construction rather than a collection of unrelated green explosions. Compare how a narrow projected shape, a broad visible plane, and a curved path communicate different intentions. Any proposed interaction must respect current gameplay permissions; a visually solid construct does not automatically authorize trapping, stunning, or changing collision. Mogo, Corps members, and a giant battery are cinematic scale references that should not erase the local fight's information hierarchy.

For **Batman**, explore preparation, controlled approach, and economical movement. The character can feel calculated through readable equipment deployment and efficient transitions without requiring ordinary stun gadgets. A Batmobile sequence and a composed Gotham overlook can serve a G cinematic's identity, while regular attacks retain grounded contact and control. The design exercise is to make choices feel deliberate before relying on darkness, smoke, or a dramatic camera to imply sophistication.

## Diagnose balance with evidence and experience

Begin with a concrete question: is an option too reliable at several ranges, is a matchup confusing for beginners, or does a mobility tool remove too much commitment? Select evidence that can answer that question. Aggregate win rate is useful context, but it cannot by itself explain whether the problem is damage, unclear feedback, player familiarity, team composition, or an implementation defect.

Stratify observations by relevant experience and conditions. A kit that dominates first-time players may depend on an unfamiliar cue; a kit that dominates experts may combine safe options in a way beginners have not discovered. Investigate both. Do not assume teaching alone fixes a genuinely oppressive interaction, or that a low beginner win rate proves the kit lacks advanced power. Keep sample size, selection bias, and uncertainty visible in the review.

Combine records with focused interviews. Ask a player what they expected, what they saw, and what response they attempted. Then compare their account with the event trace and footage. A technically correct result can still expose poor communication, while a widely repeated complaint may reveal a rare state bug. Treat neither telemetry nor frustration as a complete explanation on its own.

## Make iteration small enough to learn from

Batch related changes around one hypothesis. If a mobility move is too safe, evaluate its coverage, commitment, and exit behavior together as one design issue, but avoid simultaneously rewriting the entire roster's damage and camera feedback. Otherwise the team cannot tell what improved the experience. The objective is a clear causal test, not the smallest possible edit or the largest possible patch.

Protect identity while testing a correction. If a speedster's distinctive movement is the problem, reducing all speed may remove the reason to choose the character. A better research question asks which situation makes the tool too reliable and which cost or information is missing. The answer may still involve speed, but it should emerge from the interaction rather than a generic balance instinct. No particular numerical change is prescribed here.

Finish a future review with an evidence record: the original problem, the proposed explanation, the changed design variable, the gameplay conditions tested, the observed result, and the remaining uncertainty. Include whether ordinary defender control was preserved and whether G cleanup remained correct. Until those tests happen, the examples in this note remain proposals. Their purpose is to help the team make sharper decisions without treating another game's successful mechanics as permission to override this project's rules.

## Long-form study questions

Watch [Evolving Combat in God of War](https://www.youtube.com/watch?v=hE5tWF-Ou2k), 59:52, to investigate how a developer explains combat choices in relation to perspective. Watch [Master of the Katana](https://www.youtube.com/watch?v=1ih5BxnJu2I), 49:30, to identify its actual melee-design goals and constraints. Watch [Embracing Push Forward Combat in DOOM](https://www.youtube.com/watch?v=2KQNpQD8Ayo), 49:22, to investigate how rewards support a specific play style. These questions are original viewing prompts; full viewing and timestamped findings remain pending.
