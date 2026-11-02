---
title: "Design shared resources for cooperation under disagreement"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: presented-staff-testimony-plus-unverified-community-report
implementation_tested: false
---
# Design shared resources for cooperation under disagreement

## Primary and community evidence

In a Ghost Ship Games Reddit AMA, accounts presented as studio staff discuss keeping traversal tools stable because of their cooperative role and preferring deeper existing classes over new ones at that time. Separately, one participant reports teammates consuming supplies and triggering extraction against others' wishes. The presented staff reply emphasizes teaching and cautions that extra exploration rewards can make exhaustive clearing feel compulsory. Selected relevant exchanges were read, not the entire thread. Staff testimony and an unverified player anecdote are distinct evidence classes; neither establishes current behavior or prevalence. [AMA](https://www.reddit.com/r/DeepRockGalactic/comments/fas22v/ama_we_are_ghost_ship_games_we_made_a_game_with/).

## Original design problem

Cooperation is not only the happy path where everyone communicates and agrees. A shared resource can produce conflict because participants have different needs, knowledge or session goals. Calling every disagreement griefing prevents a useful diagnosis. Conversely, assuming every harmful action is innocent can leave a serious abuse opportunity unexamined.

For any proposed co-op mode, inventory the actions that change another player's options: spending a shared reserve, starting an irreversible stage, closing a route, taking a unique item or ending a session. Record who may initiate the action, who receives notice, whether it can be reversed and what happens when someone disconnects. This is a rights-and-consequences review, not a mandate to add voting everywhere.

## Hypothetical shared-supply test

Imagine a team with one supply cache. Player A has little ammunition; player B wants to leave quickly; player C is exploring. Create three paper scenarios: all agree, nobody uses voice chat, and one person intentionally consumes more than their apparent need. The exercise does not assume the live game has such a cache.

Compare candidate rules by consequences. A personal allocation may protect minimum access but reduce generosity. A fully shared pool may allow flexible help while exposing conflict. A confirmation prompt may communicate intent but also interrupt urgent play. A vote may protect agreement yet let absent or hostile participants stall the group. Write these tradeoffs before selecting a rule, and do not present one as universally cooperative.

The key observation is whether each participant can understand what is happening and recover from ordinary mistakes. Include a late joiner who missed earlier communication. Include an experienced player who assumes the group wants a speedrun. Include an accessibility context where voice communication is unavailable. These cases test the design's information assumptions without labeling any player type as inherently problematic.

## Worked policy comparison

| Proposed policy | Potential benefit | Failure case to investigate |
|---|---|---|
| Anyone can spend the whole cache | Fast response and flexible generosity | One person consumes another's needed reserve before they understand the choice |
| Each player has a protected share | Predictable minimum access | An absent player leaves useful supplies unavailable while the group struggles |
| Host approves each withdrawal | One clear decision owner | An inattentive or hostile host stalls routine play |
| Everyone approves each withdrawal | Explicit group agreement | Urgent action becomes a negotiation; one unavailable participant blocks progress |

These are hypothetical tradeoffs, not tested findings. A hybrid proposal should name which failure it addresses and what new complexity it introduces. For example, a protected minimum with voluntary transfer still needs an understandable transfer action and a departure policy. Do not quietly select a hybrid merely because it sounds balanced. The actual group's goals, encounter urgency and supported communication channels determine what needs testing.

## Role absence and replacement

A team ability can be valuable without making its owner an unpaid servant. Test whether an absent role makes the objective impossible, merely slower or differently approached. If a role is mandatory, the matchmaking and session contract must make that dependency clear. If it is optional, do not advertise it as essential and then silently bypass it.

For a hypothetical SMASH cooperative challenge, character selection should not accidentally make a mission unwinnable unless that constraint is explicit and intended. Preserve current roster and movesets. A paper capability matrix can reveal dependencies before anyone changes a hero. Review transport, rescue, area control and information separately rather than treating all support actions as interchangeable.

## Evidence and acceptance boundaries

The AMA player's report is a useful adversarial scenario, not proof that a particular voting system is needed. No reported incident was reproduced. No staff identity was independently audited beyond the AMA's presented roles. Historical comments about planned content are not current roadmap promises.

Pass a proposal only when it handles ordinary disagreement, accidental activation, unavailable communication and departure without hiding who bears the cost. Fail it if it rewards one player by silently exhausting another's essential resource, or requires endless consensus for routine actions. Actual playtests must observe both the initiator and affected participants.

Claude prompt: “Map the shared actions in this proposed mode. For each, show authority, notice, reversibility and departure behavior. Compare two policies under accidental and intentional misuse. Preserve player autonomy and explain what must be observed before choosing. Treat the community report as a scenario, not population evidence.” This produces a bounded design review, not a social-success forecast.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Teach cooperation through reciprocal responsibilities](17%20Teach%20cooperation%20through%20reciprocal%20responsibilities.md), [Define what social presence is allowed to change](24%20Define%20what%20social%20presence%20is%20allowed%20to%20change.md), [Design social hubs around purposeful adjacency and voluntary lingering](35%20Design%20social%20hubs%20around%20purposeful%20adjacency%20and%20voluntary%20lingering.md), [Re-teach inference when social game rules change](53%20Re-teach%20inference%20when%20social%20game%20rules%20change.md)
