---
title: Counterplay as a defender contract
date: 2026-10-24
tags: [studio-practice, combat, counterplay, movesets]
status: researched-proposed-method
implementation: false
---

# Counterplay as a defender contract

Related: [Study index](INDEX.md) · [Identity](01%20Roster%20opportunity%20and%20identity%20contracts.md) · [Hit clarity](03%20Separate%20contact%20clarity%20from%20correctness.md)

## Primary evidence and its limits

Riot's 2021 counterplay discussion distinguishes immediate tactical responses, strategic preparation and broader character weaknesses. It argues for understandable responses to important threats while noting that excessive response opportunities can make low-impact actions unreliable or clumsy. The source supports examining where a response exists, rather than demanding identical reaction windows for everything. [Riot Scruffy, Quick Gameplay Thoughts: May 14, 2021](https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-may-14/). This is historical design rationale, not current SMASH balancing data.

## Original defender contract

An ability brief should describe both the exciting action and the opponent's information. Write a six-part contract: precondition, warning, response opportunity, commitment, result and return of agency. Identify the last moment when a useful choice can occur. That choice might precede the final strike; some fast attacks are answered through spacing or recognizing the approach rather than reacting to the last frame.

Avoid equating fairness with slowness. Slowing every attack can erase expressive animation without creating better decisions. Instead, ask whether the player can connect an earlier cue with a relevant response and whether an intentional successful response visibly matters. An attack that is theoretically escapable but visually indistinguishable from an unrelated harmless flourish has an information failure.

Use the current approved mechanics as boundaries. The dated rules permit limited X/C/V pull or grab freezes, M1 hitstun and parry stun under their specific caps, alongside the fourth-hit M1 finisher. These exceptions do not authorize arbitrary extension, repeated refresh or alternating-attacker imprisonment. Consult the current owner preferences for exact approved values and superseding changes rather than copying an old global G-only summary.

## Worked example: approaching a heavy strike

Consider a proposed heavy punch presentation over an existing approved move. Before authoring, identify the server's actual start, accepted-contact region and recovery. The animation's preparation can compress the torso and settle the support leg. A defender should be able to see the shoulder line or body commitment from normal gameplay distance. Add the strongest contact flash at the accepted event, with the warning still readable before it.

Now test four cases. The defender stays inside the accepted region. The defender exits before commitment. The attacker swings past a nearby target. A third character attacks during recovery. These are different contracts, not four alternate camera angles of the same success. In each case record what the defender believed, what they attempted, and the outcome shown by the authoritative game state.

If the move lacks a legitimate response in crowded play, first determine whether overlapping warnings, camera occlusion or repeated control denial caused the problem. A blanket damage reduction might hide the symptom while leaving the interaction incomprehensible. A bigger warning might also fail if the camera cannot see the attacker. A useful review proposes a specific change and predicts which case improves and which might worsen.

## Response budget worksheet

For each move, write the response in ordinary language: create distance, alter approach, wait out commitment, use an existing defensive option, or avoid a known setup. Mark whether that response is broadly available or character-specific. Do not count an unaffordable unlock or a hypothetical future ability as present counterplay. Do not count an action that the current control state makes impossible.

Specify visual, audio and spatial channels independently. If sound is the only warning, muted play can change the information contract. If color is the only warning, palette changes can destroy it. If the cue disappears at lower quality, the optimization has altered gameplay communication. Effects may simplify, but the actionable message needs a preserved representation.

## Failure signatures and review gate

Fail the review when a defender must already know an undocumented exception, when warning and impact share the same unreadable instant, or when repeated attackers can renew a state without an escape opportunity. Also fail a proposal that beautifies an attack by moving the apparent body far outside accepted geometry without explaining the difference.

A pass requires a documented answer in each tested scenario, readable cue timing, and no unauthorized mechanics changes. A pass does not mean every player succeeds or every move is reactable at every distance. It means the designed decision exists and can be tested. Sparse playtest observations justify a specific revision, not a claim of global balance.

## Useful connections

- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
- [Outnumbered pressure](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Outnumbered%20fights%20and%20stacked%20pressure.md)
- [Actionable recovery](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Recovery%20windows%20that%20remain%20actionable.md)
- [Cohort-aware balance](04%20Balance%20interventions%20without%20erasing%20identity.md)
