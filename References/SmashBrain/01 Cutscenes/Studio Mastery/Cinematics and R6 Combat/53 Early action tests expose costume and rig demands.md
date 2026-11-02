---
title: "Early action tests expose costume and rig demands"
date: 2026-10-25
tags: [smash-universe, cinematics, r6-animation, source-study]
---

# Early action tests expose costume and rig demands

## A production test with a clear purpose

Guenoden's Kung Fu Panda 2 interview describes thumbnail notes and some 2D action tests for animators. For Shen's tail, an early drawn test was translated into CG to help rigging understand the intended use. The relevant lesson is to test a required action before assuming a costume or rig can support it. No Shen footage, production rig or tail simulation was inspected in this session.

## Specify the action before requesting a feature

When a cinematic needs a cape, coat, weapon assembly or other physical accessory to move, describe the event it must communicate. Does it reveal a silhouette, clear an arm path, cover a transition or become an intentional obstacle? A vague request for more dynamic cloth gives technical art no useful acceptance target.

For SMASH, begin with the existing approved body and accessory rules. Do not treat an outside production's flexible anatomy as permission to change rigid R6. Matching catalog or UGC hair remains required. A physical costume element is different from an energy effect, and neither category automatically permits a new rig system.

Draw or pose the few extreme configurations that expose the demand. Include the action's widest silhouette, its closest contact with another body and its return state. The test should reveal collisions and visibility problems while revisions are still cheap. A beautiful idle preview is insufficient if the accessory fails during the actual shot.

## Separate three kinds of dependency

An accessory can be essential to the action, essential only to a particular camera composition, or decorative. Mark which applies. If it is essential to the action, its behavior must be available before final body animation. If it is a composition aid, verify whether a camera change would remove the dependency. If it is decorative, it should not delay proving the core performance.

For example, a coat that must clear a striking arm needs a defined pose relation. A coat that merely broadens the entrance silhouette needs a different test. A glow that hides a coat intersection is not a repair to either problem. Classifying the dependency prevents expensive polish from disguising an unresolved structural issue.

Keep the intended actor route fixed while testing the accessory. If every collision is solved by moving the actor somewhere else, the resulting scene may no longer satisfy the director's plan. Conversely, if the plan itself requires impossible geometry, revise it openly instead of insisting that the technical artist somehow make it work.

## An original early-test packet

Prepare three still poses and one rough continuous interval. Annotate the required silhouette, forbidden intersections, intended visible surface and end state. Include a diagnostic camera that reveals the parts hidden by the beauty shot. Clearly identify any stand-in geometry and any behavior that remains unimplemented.

Ask the reviewer to answer whether the existing asset can perform the action, whether a small approved adjustment is enough, or whether the shot needs redesign. Record the reason in terms of the demonstrated motion. Do not request a new tool or rig feature merely because it might be useful someday.

For a nonmesh effect, use the same discipline with formation, direction, visibility and cleanup as the test targets. A Forge preview must eventually be checked with the actual actor and camera. A successful isolated sparkle does not prove that the effect supports the cinematic action.

## Acceptance and handoff

The early test passes when it answers the specific dependency question and exposes remaining constraints. It does not need final materials or a polished environment. Its value is that body animation, camera and technical art can proceed with the same assumption.

This study proposes that packet; it does not claim to have built an accessory, tested Eclipse export or changed a game rig. Keep physical costume work, ordinary nonmesh energy and the explicit construct exception separately scoped. The final handoff should state what was demonstrated, what remains a placeholder and which current approved assets must remain unchanged.

## Sources and local evidence

- [Rodolphe Guenoden interviewed by Vincent Frei — Kung Fu Panda 2](https://www.artofvfx.com/kung-fu-panda-2-rodolphe-guenoden-superviseur-des-animateurs-choregraphe-des-combats-dreamworks/) — Primary participant interview body read, lines48–79; no associated footage reviewed.

Related:

- [Direct nonmesh VFX around the body performance](08%20Direct%20nonmesh%20VFX%20around%20the%20body%20performance.md)
- [One timing contract across Eclipse Blender and Forge](10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
- [A director packet Claude can execute and falsify](14%20A%20director%20packet%20Claude%20can%20execute%20and%20falsify.md)
- [Keep animation in charge of a graphic transition](42%20Keep%20animation%20in%20charge%20of%20a%20graphic%20transition.md)
- [Lord Shen borrows coordination instead of a generic attack list](52%20Lord%20Shen%20borrows%20coordination%20instead%20of%20a%20generic%20attack%20list.md)
- [Lane index](INDEX.md)
