---
title: "Preserve character identity with explicit ability tradeoffs"
date: 2026-10-17
verified_utc: 2026-10-18
tags: [studio-playbook, player-experience, character-design, balance, canon]
status: researched-decision-guide
implementation: false
evidence: primary-production-source-vault-rules-and-proposed-protocol
---

# Preserve character identity with explicit ability tradeoffs

Related: [Player experience index](INDEX.md)

## Separate the character promise from unlimited power

A famous character brings expectations about attitude, movement, tools and signature moments. Those expectations do not automatically specify damage, invulnerability or how long another player should lose control. Begin a moveset review with a sentence about decisions: what does this hero ask its player to notice, set up or risk? Follow with a sentence about expression: what physical or visual behavior makes the hero recognizable? If every answer is “large area damage with a different color,” more effects will not create meaningful identity.

Use the vault-documented public sixty as the starting scope. The larger research roster includes candidates and historical material; discovery in the vault does not release a hero into the game. The Public release note is a dated snapshot, not a fresh live audit performed for this guide. Before implementation, compare the current release configuration and actual move scripts with the relevant hero note. Research may propose an improvement while explicitly leaving roster access, unlocks and live balance unchanged.

Greg Street’s 2017 Riot presentation considers balance across skill levels, execution cost, player feedback and quantitative evidence. It also distinguishes balanced results from an enjoyable experience: a character can remain frustrating despite apparently acceptable balance. This guide read the presentation text; it does not claim to have watched the full talk or to transfer League’s balance targets into Roblox. [Primary GDC presentation](https://media.gdcvault.com/gdc2017/Presentations/Street_Greg_BalancingLeagueOf.pdf).

## Maintain a four-column identity record

For each proposed move, separate source observation, chosen character version, owner requirement and game proposal. A film shot showing a grapple is an observation. Selecting that film’s suit or temperament is a version decision. The owner’s Q movement rule is a requirement. Reusing the shot’s line of action for an R6 anticipation is an adaptation proposal. Keep the source, timestamp or page and observation limits beside the observation. A sampled still does not establish exact continuous timing.

Do not merge several versions into a supposed canon fact. A Batman gadget seen in one adaptation does not prove that every Batman version uses it. A costume inspired by one series and choreography inspired by another can be an intentional game adaptation, but label the combination. Character notes, official media and production studies serve different purposes. A source establishes what it depicts; the owner determines the game’s chosen interpretation; a designer proposes how that interpretation becomes fair interaction.

For example, Batman’s historical gadget entries support asking whether preparation, direction and follow-through communicate his identity. Captain America’s shield suggests reviewing prop continuity, facing and return readability. Spider-Man invites an examination of spatial awareness and expressive travel. These are questions derived from the project’s existing character records, not newly verified comic claims or authorization to replace their movesets. Open the relevant saved visual evidence when making animation, instead of treating these short descriptions as reference substitutes.

## Budget strengths across several dimensions

Create an ability card with range, threatened area, availability, commitment, mobility, information, execution burden and recovery. These dimensions are not interchangeable points in a universal equation. A wide attack with frequent availability and little commitment can suppress space even if its damage is modest. A precise attack can be difficult to execute without being interesting to defend against. A long cooldown may reduce repetition while doing nothing to improve the experience of receiving the move.

Write the intended strength and the intended limitation in observable language. “Strong at contesting this lane while the attacker commits to this facing” is testable. “Balanced because cooldown is high” is not enough. Identify the phase where the opponent can act and what the attacker gives up. Compare a clean use, a failed use and overlapping use by multiple players. In FFA, an ability’s practical pressure can change when unrelated players contribute damage or obstruct escape.

Do not use paid access, rarity or acquisition effort as a justification for superior combat power. Cosmetic value can come from expression, craft and collection without changing hit promises or hiding threats. Existing pack and ownership systems are historical project facts to inspect, not a request to redesign monetization. Any future catalog or entitlement change needs its own owner-authorized scope and current platform policy check.

## Quarantine old moves that violate current rules

The Captain America note still contains an RMB Tactical Tumble entry and a V launch description. Spider-Man’s historical C/V text includes drag, yank or lift behavior. Those entries conflict with the newer no-RMB ability direction and G-only control-denial rule. They are evidence of earlier design, not authority to restore those mechanics. Mark the conflict in the task brief and inspect the present implementation before deciding what actually requires repair.

Only G may stun, knock down, anchor, drag, freeze input or force opponent movement. Preserve the specifically approved short-tail punch slowdown while checking that overlapping refreshes do not create sustained denial. Do not solve an ordinary move’s identity problem by quietly moving G’s privileges into it. A cinematic can depict forceful action without creating unauthorized runtime displacement; distinguish presentation planning from the live combat contract.

All effect work follows the current non-mesh rule, except Green Lantern’s constructs. A physical shield, batarang, sword, costume or set remains a mesh object; its glow, impact sparks, energy wake or dust are effects. Classic R6 has rigid limbs. Whole-body posing and the approved upper-leg/torso crouch overlap can convey compression, but an assistant must not invent knee or elbow articulation. These constraints shape the adaptation rather than excuse twitching or weak footwork.

## Test identity without relying on branding alone

Propose a comparison using the same approach, obstacle and recovery problem for three selected heroes. Keep camera and task comparable, then ask observers what each fighter appears to value: preparation, direct commitment, mobility, reach or another explicit trait. Do not remove so much costume information that the test becomes an arbitrary silhouette puzzle. The goal is to find whether movement and decisions reinforce identity beyond a nameplate.

Ask the pilot player which action felt characteristic, which felt interchangeable and what weakness they expected an opponent to exploit. Ask opponents which cue predicted the threat and which recovery gave them an opportunity. Include a player unfamiliar with the source franchise so that readability is not mistaken for fan recognition. Record conflicting interpretations instead of averaging them away. A beloved source reference can remain unsuitable for moment-to-moment play.

Use telemetry to investigate the interpretation, not to declare identity solved. Separate selection rate from opportunity to select, ownership, familiarity and recent exposure. Compare outcomes within meaningful contexts such as map, encounter density, input and experience with the hero. A high win rate among a tiny dedicated group is not automatically a universal strength estimate; a popular character can be selected because of fandom, appearance or a new release.

## Define a bounded professional handoff

The acceptance packet should contain the version decision, source receipts, current owner constraints, ability tradeoff card, paired playtest observations and a list of unresolved claims. A candidate fails if its differentiating feature requires prohibited control denial, if it removes its declared weakness without approval, or if the effect sells a threat larger or longer than the accepted mechanic. It remains unproven if only a cinematic render has been reviewed and no ordinary gameplay context was checked.

Claude should retrieve the hero record, the specific character combat profile and the relevant mechanic contract, then formulate one change with a clear predicted result. Avoid loading every hero and all research for a shield-return problem. Reuse the accepted version decision and source receipts while reopening actual media for new visual work. Record what changed and why, including rejected alternatives. This saves repeated reasoning while preserving the distinction between a source fact, a design preference and tested behavior.

## Related

- [Player experience index](INDEX.md)
- [Ordinary fight review](01%20Prove%20the%20ordinary%20fight%20is%20worth%20repeating.md)
- [Analytics interpretation](04%20Measure%20enjoyment%20without%20confusing%20it%20with%20retention.md)
- [Public release snapshot](../../SMASH%20Systems/Public%20release.md)
- [Batman](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Batman.md) · [Captain America](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Captain%20America.md) · [Spider-Man](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md)
- [Green Lantern](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Green%20Lantern.md)
- [Character combat profiles](../../../04%20Characters%20and%20Pop%20Culture/Motion%20Atlas/Character%20Combat%20Profiles/INDEX.md)
- [R6 owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Cosmetic value](../../Development%20Studies/Economy%20and%20progression/Cosmetic%20value%20without%20competitive%20pressure.md)
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
