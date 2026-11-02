---
title: "Prove the ordinary fight is worth repeating"
date: 2026-10-17
verified_utc: 2026-10-18
tags: [studio-playbook, player-experience, game-design, combat, playtesting]
status: researched-decision-guide
implementation: false
evidence: official-documentation-and-original-proposed-protocol
---

# Prove the ordinary fight is worth repeating

Related: [Player experience index](INDEX.md)

## Decide what the player should enjoy

The design question is whether an ordinary exchange creates a satisfying decision that a player wants to try again. A spectacular finisher can make a strong first impression while the movement, approach, miss and recovery between finishers remain unpleasant. Conversely, a modest exchange can be compelling when both players understand their options and notice themselves improving. Write a short promise before changing anything: “I can recognize a threat, choose a response, understand the result and attempt a different answer.” Treat this as a hypothesis for this game, not a definition of every enjoyable game.

Roblox’s core-loop guide distinguishes immediate interactions, repeated actions and longer progression. This is a useful planning separation; it does not establish that rewards can repair an unsatisfying interaction, or that every successful game needs the same progression structure. [Official core-loop guide](https://create.roblox.com/docs/production/game-design/core-loops).

For SMASH Universe, examine four questions separately. Does the player have a meaningful choice? Does execution feel responsive and intentional? Can the player understand what happened? Is sharing the space with other people enjoyable? Do not average these into a fictional “fun score.” A technical failure can invalidate the choice; excellent responsiveness can coexist with repetitive decisions; a fair duel can become unreadable when several attackers overlap. Keep the evidence for each question visible.

## Diagnose the exchange before adding spectacle

Describe approach, commitment, threat, accepted contact, escape or recovery and reset. Record both participants’ interpretations. An attacker who believes a fist connected and a defender who believes they were already outside range have different evidence; neither viewpoint alone identifies a server bug. Compare current hit rules, accepted timestamps and paired recordings before choosing between animation, networking, geometry or feedback work.

Use three deliberate outcomes: a clean hit, an intentional miss and a defender response that succeeds. A design that feels good only on a clean hit is incomplete. A miss should explain what failed without concealing the opportunity to recover. A successful defense should provide readable evidence of the player’s decision, rather than simply making the attacker’s effect disappear. This does not authorize adding a new block, dodge or invulnerability mechanic. Work with the currently approved actions and identify missing information first.

Preserve the owner’s control rules. Ordinary attacks must not secretly anchor, drag, launch, freeze input or knock down opponents to manufacture impact. Only G may create those forms of control denial. The documented short-tail punch slowdown is a specific approved exception to inspect and preserve, not permission to create indefinite slowdown by repeatedly refreshing it. Approved locomotion stays intact. A complaint about weak impact should first trigger review of anticipation, contact alignment, sound, non-mesh VFX and recovery, not an automatic mechanical buff.

## Ask whether there is an answer before contact

For each threat, identify what information arrives before commitment, what response remains available and what makes that response difficult. Difficulty can come from positioning, attention, timing or competing threats. It need not come from hiding the information. If the only “counterplay” is owning a different character, returning next week or hoping the attacker misses, record that limitation explicitly.

Counterplay also exists before an attack begins: choosing distance, cover, facing or when to enter a crowded fight. Do not demand that every move be reactable after its final visible frame. Instead, state which phase contains the decision and test whether players can recognize it. An apparent reaction problem may actually be an approach-space problem or an unreadable commitment. Avoid changing startup time until those alternatives have been checked.

Tom Cadwell’s 2013 GDC slides frame counterplay around whether responses are possible, clear and interesting. These are useful review questions, not measured thresholds or an instruction to import League’s control effects into SMASH. This review used the slide text, not a recording of the talk. [Primary presentation](https://media.gdcvault.com/gdc2013/slides/822829%20Cadwell_Thomas_Counterplay%20and%20Teamplay.pdf).

Riot’s production article describes clarity through recognizable characters, attention hierarchy and restrained visual noise. Its examples belong to League of Legends; they are comparative craft evidence, not Roblox performance measurements or proof of a SMASH mechanic. [Clarity in League, Riot, March 12, 2021](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/).

An original application here is to review a normal attack beside G and then inside a crowded exchange. Ordinary dust must not obscure the next threat more strongly than the ultimate’s warning. Non-mesh construction alone does not guarantee readability: large transparent particles can still cover the defender, and an attractive beam can imply a wider hit region than the server accepts.

## Conduct a human test that can change the decision

Use a small, purposeful roster slice from the documented public sixty: for example Batman for gadgets, Captain America for a readable physical prop and Spider-Man for highly mobile identity. This is a proposed diagnostic sample, not evidence that these heroes represent the whole roster or that their historical move tables are current. Verify the build and approved move configuration before the session.

Start with the unchanged build. Give participants an objective such as landing an attack while avoiding one, without explaining the intended solution. Record input device, familiarity with arena fighters, hero familiarity and whether the opponent is human or a bot. Observe a short exchange from both perspectives. Ask afterward: “What were you trying to do?”, “What told you it was safe?”, “What surprised you?”, and “What would you try differently?” Avoid asking whether the new effect feels more professional; that invites agreement with the designer’s framing.

Then compare one candidate change with the baseline. Alternate which version participants encounter first where practical. Keep the arena, opponent task and other settings stable. Do not claim statistical proof from a few friends, but do preserve disagreements: a familiar player may exploit a cue that a newcomer never notices. The useful output is a specific explanation and a reproducible failure, not an unsupported percentage labeled fun.

Repeat the important scenario with a third attacker, a different approach angle and the relevant mobile layout. This catches an improvement that only works in an empty staged duel. A spectator may help locate confusing events, but spectator comprehension does not replace the defender’s experience under input and camera demands.

## Instrument only the uncertainty you need to resolve

For a proposed investigation, distinguish local attempt, server acceptance, outcome and recovery availability. Include a stable move identifier, build/config revision, coarse context such as human-versus-bot and a bounded rejection reason. Do not emit an event every rendered frame, store raw chat or treat client-reported contact as confirmed damage. A server can establish an accepted outcome; it cannot establish that the player understood or enjoyed it.

Define denominators before collecting data. “Misses per accepted activation” differs from “misses per button press.” A mobile player repeatedly tapping during cooldown can inflate the latter without any change to aiming. Link a few consented playtest recordings to event timelines locally where appropriate; use minimal identifiers and a retention plan rather than accumulating unnecessary personal data. Proposed instrumentation requires later implementation and delivery validation.

## Acceptance, rejection and efficient handoff

A candidate fails if its apparent improvement depends on prohibited control denial, removes a previously available response without approval, hides the defender during the next relevant decision, or changes hit promises inconsistently across quality settings. It also fails review if the author cannot show the unchanged comparison. A candidate remains uncertain when evidence is too small or the test changes several variables together; uncertainty is a valid result.

Positive evidence is narrower: participants can explain the tested threat and their chosen response; paired recordings agree with the documented outcome; the intended miss and recovery are understandable; and no protected behavior regresses in the tested scenarios. Set quantitative tolerances against the actual build and target devices before testing. There is no universal retention percentage or animation speed that proves this.

To reduce Claude usage, hand off one question, the relevant current rule excerpts, two precise reference moments, a baseline capture and a single candidate difference. Ask for a prediction and disconfirming scenario before implementation. Retrieve specialist depth only when that uncertainty requires it. Save the result and failed alternatives so the next task starts from evidence rather than repeating the whole debate. Less repeated context is useful; skipping defender review is not.

## Related

- [Player experience index](INDEX.md)
- [Character identity and ability tradeoffs](02%20Preserve%20character%20identity%20with%20explicit%20ability%20tradeoffs.md)
- [Enjoyment and retention evidence](04%20Measure%20enjoyment%20without%20confusing%20it%20with%20retention.md)
- [Repeatable fight decision loop](../../Development%20Studies/Game%20design/The%20repeatable%20fight%20decision%20loop.md)
- [Control denial audit](../../Development%20Studies/Combat%20design/Control%20denial%20audit%20for%20regular%20attacks.md)
- [Attack evidence table](../../Development%20Studies/Combat%20design/Attack%20timelines%20as%20an%20evidence%20table.md)
- [Roster slices](../../Development%20Studies/Game%20design/Roster%20slices%20for%20useful%20playtests.md)
- [Public release snapshot](../../SMASH%20Systems/Public%20release.md)
- [Batman](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Batman.md) · [Captain America](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Captain%20America.md) · [Spider-Man](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md)
