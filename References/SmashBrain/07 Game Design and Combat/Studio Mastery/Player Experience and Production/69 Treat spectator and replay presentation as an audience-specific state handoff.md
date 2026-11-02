---
title: "Treat spectator and replay presentation as an audience-specific state handoff"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Treat spectator and replay presentation as an audience-specific state handoff

## Evidence anchor

The shared [Riot 10.07 release record](https://playvalorant.com/en-gb/news/valorant-patch-notes-10-07/) includes an observer/spectator duration correction, lingering presentation fixes and a console match timeline feature. Its relevant text was read, but no replay, spectator session or screenshot from that article was viewed. These historical records motivate an original review method; they do not establish how SMASH currently replicates state.

## Original production distinction

An acting player may initiate an event and see it from its beginning. A spectator, a newly arrived player or a player returning from another perspective may enter halfway through it. A replay viewer may jump backward or forward. Those audiences need different ways to reconstruct the same relevant state. Simply replaying the original start effect on every viewpoint change can make an ability seem to restart, double a sound or report the wrong remaining duration.

Define the audience contract before designing a shared HUD. What information may an active player see? What may a teammate, eliminated player, free camera or replay viewer see? Which facts are intentionally hidden? A clear spectator view is not permission to reveal that information to every active player. Treat role and mode as part of the presentation input.

## Worked ability handoff

Consider a hypothetical timed ability already in progress when an observer selects its owner. The observer needs a truthful current state, not necessarily the same entrance animation the player saw earlier. The design record should distinguish start history, current status, remaining condition and ending behavior. Do not infer the remaining duration from the length of a decorative animation; use the actual authoritative contract in a future implementation.

Create cases for entering the view before activation, during the ability, after cancellation and after the actor is removed. Add rapid viewpoint switching. Ask whether old HUD elements, sound loops, targeting overlays or camera modifiers persist across the switch. A clean static screenshot cannot establish that cleanup occurred; actual transitions and relevant state evidence are required.

In a replay, jumping to a later point introduces another distinction. Some presentation can be reconstructed from current state, while a past impact may belong only in event history. Repeating every historical sound after seeking would be misleading. The appropriate behavior depends on the replay's purpose; a coaching timeline, cinematic capture tool and live broadcast do not need identical interfaces.

## SMASH and other genre adaptations

For SMASH, begin with the approved player presentation and current ability rules. A spectator tool, if later requested, should report those rules faithfully. It should not become a reason to change ability durations, accepted locomotion or the visual theme. Character-specific cinematic presentation remains the art track's responsibility; this study concerns what state an audience receives when its perspective changes.

For a strategy game, selected armies and hidden information require explicit audience rules. For a racing replay, camera changes should not imply that a vehicle's actual control state changed. For a horror broadcast, developer diagnostic overlays should not accidentally become part of the intended audience experience. Each genre needs a deliberate distinction between helpful explanation and exposure of information the design withholds.

## Failure signatures and acceptance

Repeated activation on viewpoint changes suggests replayed event triggers, but could also be an intentional entrance treatment that needs clearer meaning. Incorrect timers may come from stale state, local clock assumptions or a wrong source field. Effects remaining after a switch may reflect missing cleanup or shared ownership. Record alternatives before prescribing a specific architecture.

Accept the design stage when audience permissions, state reconstruction and cleanup obligations are explicit. Accept delivery only after viewpoint changes, seeking if supported, and interrupted actions are actually tested. Do not certify spectator fidelity from the normal player view alone.

Prompt: Review this perspective change as a state handoff. Separate historical events, current state, audience permissions and cleanup. Identify which presentation should reconstruct and which should not replay. Preserve gameplay rules and approved styling. Request actual viewpoint-switch evidence, and report any unknown replication or timing behavior instead of inventing it.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Separate a correct hit from an understandable hit](01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md), [Synchronize weapon readiness with animation and sensory feedback](16%20Synchronize%20weapon%20readiness%20with%20animation%20and%20sensory%20feedback.md), [Deliver sound assets with behavioral contracts and reviewable variants](22%20Deliver%20sound%20assets%20with%20behavioral%20contracts%20and%20reviewable%20variants.md), [Keep predicted feedback from becoming duplicate feedback](41%20Keep%20predicted%20feedback%20from%20becoming%20duplicate%20feedback.md), [Make tactical forecasts state exactly what is known](44%20Make%20tactical%20forecasts%20state%20exactly%20what%20is%20known.md), [Keep accessible cues truthful about what the player may know](64%20Keep%20accessible%20cues%20truthful%20about%20what%20the%20player%20may%20know.md)
