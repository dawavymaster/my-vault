---
title: "Define what social presence is allowed to change"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Define what social presence is allowed to change

## Primary anchor

Nintendo's Wonder interview describes online presence designed around low-pressure contact: other players can assist without attacking or obstructing, and connection occurs alongside solo play. The article separately describes local cooperation. The body was read; no multiplayer session was played. This is evidence of an intentional interaction boundary, not a universal recipe for competitive games. [Primary interview](https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-11-super-mario-bros-wonder-part-4/).

## Original production problem

A social feature can increase the number of people visible while making the player's activity less comfortable. Another person's arrival may alter collision, available resources, camera behavior, task ownership or the ability to leave. Design those rights explicitly. “More social” does not specify which changes are welcome or what happens when the players want different things.

For a hypothetical shared practice space, make an interaction-rights table. Rows are actions such as observing, greeting, inviting, helping, moving a shared object and starting a challenge. Columns identify the actor, affected players, required agreement, visible consequence and reversal or exit. The table should expose accidental powers: for example, an observer who can restart another person's attempt merely by interacting with the same object.

Separate presence, invitation and commitment. Seeing someone nearby should not silently place both players in a shared task. Accepting an invitation should explain what changes and how to return. Joining a cooperative challenge can reasonably create obligations, but those obligations should be intelligible before the commitment. This is a design exercise, not a new account or messaging feature implementation.

## An arrival and departure test

Review a small state sequence: alone, another person arrives, invitation offered, accepted or declined, activity in progress, one person leaves, and the remaining person continues or recovers. For every transition, describe what each participant sees and controls. Include an invitation received while a settings screen is open and a departure during a shared action.

Ask two reviewers to explain the state independently from the presented evidence. If one thinks a task is shared and the other thinks it is private, investigate the invitation and ownership cues. A successful network connection does not settle this comprehension problem. Likewise, a clean disconnect log does not prove that the remaining player has a useful route forward.

Test decline and silence without treating them as failures. A player may enjoy social presence while preferring to practice alone. Repeated prompts, attention-grabbing notifications or rewards conditional on accepting every invitation can undermine that choice. Consider a quiet, understandable way to express availability rather than demanding constant responses.

## Genre boundaries

In a competitive SMASH match, opponents must be able to affect one another according to the approved combat rules. The Nintendo precedent therefore cannot justify removing damage or collision indiscriminately. Its useful lesson is to define the social contract for each context: competitive combat, observation, a lobby, or a possible future practice area. A change of context must make the change of rights clear.

In a cooperative survival game, shared resources may deliberately create interdependence. In a casual collection game, an interaction may be purely expressive. Review the intended relationship instead of imposing the same assistance model everywhere. A system that is friendly in one genre can erase important decisions in another.

## Failure signatures and acceptance

- **Presence becomes commitment:** arrival silently starts a shared task. Separate the states.
- **Unclear ownership:** one participant can reset or consume something the other believes is private. Review interaction rights.
- **Departure strands the partner:** a shared action has no understandable recovery. Add a defined continuation or exit.
- **Declining is punished:** ordinary solo preference creates repeated friction or hidden loss. Review the consent boundary.
- **Genre mismatch:** a friendly-presence precedent is applied to competitive rules without approval. Restore the contextual contract.

Accept a design when joining, declining, cooperating and leaving have clear consequences for every affected participant. Actual social comfort and reliability require appropriate player and runtime evidence. Neither was tested in this research.

## Claude prompt

“Map presence, invitation and commitment separately. Define who may change each shared state and how affected players understand or reverse it. Test arrival, decline, silence and mid-action departure. Preserve competitive rules; do not assume a low-pressure social precedent belongs unchanged in every mode.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Turn a trend premise into a replayable social round](06%20Turn%20a%20trend%20premise%20into%20a%20replayable%20social%20round.md), [Design reasons to return that respect time away](08%20Design%20reasons%20to%20return%20that%20respect%20time%20away.md), [Teach cooperation through reciprocal responsibilities](17%20Teach%20cooperation%20through%20reciprocal%20responsibilities.md), [Plan a social games growth without spending its reliability](20%20Plan%20a%20social%20games%20growth%20without%20spending%20its%20reliability.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md), [Make a setback preserve a useful next decision](30%20Make%20a%20setback%20preserve%20a%20useful%20next%20decision.md)
