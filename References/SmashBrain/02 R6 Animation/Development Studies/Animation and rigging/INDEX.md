---
title: "Animation and rigging production research"
tags: [development, art, index]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Animation and rigging production research

Use these notes when an approved animation must survive rig constraints, export, playback blending and a changing combat context. The focus is evidence at contacts and transitions, not a replacement locomotion style.

These notes distinguish documented capabilities from original SMASH production proposals. They are research, not runtime tests or approval to modify the game. Approved locomotion and Theme089/Inked Steel UI remain protected; only G may stun or knock down. No new footage was viewed in this pass. Blender documentation versions are source versions, not a claim about the installed application.

## Production questions

- [R6 crouches and kicks: owner standard](R6%20crouches%20and%20kicks%20owner%20standard.md): owner hard rule (2026-10-17): tucked-leg crouches, whole-body kicks with anticipation
- [Movement pack 322](Movement%20pack%20322.md): implemented (2026-10-21): the purchased BZ1 movement pack is the default walk/run, stylised heroes are rebased on it, fliers are unchanged, with a kill switch
- [Constraint baking without changing the pose](Constraint%20baking%20without%20changing%20the%20pose.md)
- [A contact ledger for changing support](A%20contact%20ledger%20for%20changing%20support.md)
- [Prop release and handoff without a jump](Prop%20release%20and%20handoff%20without%20a%20jump.md)
- [Preventing elbow and knee pole flips](Preventing%20elbow%20and%20knee%20pole%20flips.md)
- [Rest-pose axes as a rig compatibility contract](Rest-pose%20axes%20as%20a%20rig%20compatibility%20contract.md)
- [Separating body motion from travel distance](Separating%20body%20motion%20from%20travel%20distance.md)
- [Animation markers as semantic production cues](Animation%20markers%20as%20semantic%20production%20cues.md)
- [Blend windows that preserve contact poses](Blend%20windows%20that%20preserve%20contact%20poses.md)
- [Reducing animation keys by contact error](Reducing%20animation%20keys%20by%20contact%20error.md)
- [Rotation continuity through turns and spins](Rotation%20continuity%20through%20turns%20and%20spins.md)
- [Secondary motion with an explicit settling deadline](Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md)
- [Two-actor contact as a shared spatial solve](Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)
- [Preserving snap when smoothing noisy motion](Preserving%20snap%20when%20smoothing%20noisy%20motion.md)
- [Loop boundaries beyond matching the first pose](Loop%20boundaries%20beyond%20matching%20the%20first%20pose.md)
- [Retiming an action without moving its meaning](Retiming%20an%20action%20without%20moving%20its%20meaning.md)
- [Comparing world arcs with camera-space arcs](Comparing%20world%20arcs%20with%20camera-space%20arcs.md)
- [Scale variants without stretching contact logic](Scale%20variants%20without%20stretching%20contact%20logic.md)
- [A minimal animation round-trip witness scene](A%20minimal%20animation%20round-trip%20witness%20scene.md)

Related: [Development home](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md) · [Existing concept foundation](../../../14%20Studio%20Production/Knowledge/Concepts/Support%20contacts%20and%20root%20motion.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

<!-- development:specialist -->
## Specialist and cross-discipline work

[Animation and Rigging Specialist](../../../14%20Studio%20Production/Agents/Animation%20and%20Rigging%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->

<!-- motion-atlas-topic-routes -->
## Related source and production routes

- [Real motion](../../Motion%20Atlas/Real%20Motion/INDEX.md)
- [Animation manual](../../../05%20Models%20and%20Materials/Motion%20Atlas/Blender%20Production%20Reference/Routes/Animation%20and%20Timing.md)
- [Rigging manual](../../../05%20Models%20and%20Materials/Motion%20Atlas/Blender%20Production%20Reference/Routes/Rigging%20and%20Deformation.md)
<!-- /motion-atlas-topic-routes -->

<!-- eclipse-forge-20261017 -->
[Eclipse Animator and VFX Forge training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md): owner-selected workflows, R6/contact/curve diagnosis, camera/export contracts, current Forge compatibility, tutorial study and twelve unrun proficiency exercises.
<!-- /eclipse-forge-20261017 -->

<!-- studio-mastery-session012 -->
[R6 twelve-principle checks](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/55%20Twelve%20animation%20principles%20as%20R6%20acceptance%20checks.md) · [Effect ownership](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/50%20Moving%20nonmesh%20VFX%20needs%20a%20spatial%20contract.md) · [Measured optimization](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/56%20Optimize%20VFX%20with%20matched%20evidence%20and%20readability%20guardrails.md) · [Claude task packet](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/57%20Claude%20packet%20for%20R6%20motion%20effects%20and%20optimization.md)
