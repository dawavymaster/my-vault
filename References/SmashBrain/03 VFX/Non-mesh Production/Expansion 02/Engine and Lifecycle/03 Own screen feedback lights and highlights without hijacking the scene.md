---
title: "Own screen feedback lights and highlights without hijacking the scene"
date: 2026-10-16
tags: [vfx, non-mesh, post-processing, highlights, screen-feedback, ownership]
status: researched-production-guidance
implementation: false
---

# Own screen feedback lights and highlights without hijacking the scene

## Evidence and boundaries

Non-mesh presentation includes more than emitters. A short outline, local light, color change, or screen accent can sell impact without filling the arena with geometry. These layers also affect more of the player's view than their apparent simplicity suggests. This note proposes ownership and composition rules; it does not add a ScreenGui, change lighting, alter the camera, or modify the approved Theme089/Inked Steel interface.

Roblox documents post-processing under Lighting or Camera, with camera-local use suitable for individual player presentation. [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects) describes bloom, blur, color correction, depth of field, and related effects. The engine's [PostEffect source documentation](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/PostEffect.yaml) explicitly excludes GuiObjects from those effects and warns that low graphics quality can change or remove some results. Therefore world bloom is not a reliable way to bloom a ScreenGui image, and an important cue cannot depend solely on post-processing.

## Give each presentation layer a job

Begin with a hierarchy: the world-space cue communicates where the action happens; the actor pose communicates what the fighter is doing; optional screen feedback communicates personal emphasis. If screen feedback is required to locate a hit, the spatial cue is incomplete. If a dramatic white overlay hides the opponent's next action, the emphasis has displaced essential information. An arena camera needs playable continuity even when an individual ability deserves strong visual punctuation.

Separate a cosmetic accent from interface information. A damage vignette, an objective indicator, and a character's colored burst have different lifetimes and priorities. A VFX routine should not search PlayerGui for anything resembling an overlay and reuse it opportunistically. It needs a named owned layer or an approved presentation service. The service should know which objects it created and which existing UI elements it is forbidden to rewrite. This protects the existing interface and makes teardown predictable.

An R6 attack's strength should first come from a legible pose and timed contact. Post-processing may reinforce the accent, but it must not be the repair for a twitching root or sliding support leg. A full-screen tint can momentarily hide bad motion and make the edit look improved in isolated frames. Continuous review exposes the original defect. Require the clean animation pass and a world-only VFX pass before allowing screen treatment into the comparison.

## Use one owner for shared properties

Concurrent effects should submit requests rather than directly tween a shared brightness or camera property independently. Otherwise attack A can restore the baseline while attack B is still active, and B can later restore a stale value captured during A. The resulting flicker is an ownership bug, not intentional anime timing. A proposed coordinator can combine requests according to explicit rules such as highest-priority active request or a bounded blend, then perform the single final write.

Treat those combination rules as art decisions. Adding every request may overexpose the scene under ordinary multiplayer concurrency. Selecting the strongest request can make a weaker but gameplay-important cue disappear. A good contract reserves critical information through another channel and limits optional emphasis. Log which requests were active and which rule won during a problematic frame. This makes the visual review actionable instead of asking the model to guess from a single screenshot.

If a property is shared with an existing game system, integration must go through that system or an agreed interface. Capturing a baseline once is insufficient when the environment legitimately changes during play. Prefer owned effect instances where appropriate, and remove only those instances. Do not destroy every ColorCorrectionEffect or set every light to a presumed default. A canceled move should release its own contribution while preserving other active abilities and environmental presentation.

## Respect camera replacement and audience

Ownership must survive camera replacement, character respawn, spectating, and cutscene exit. A post-effect attached to an old camera may remain unreachable by the current cleanup code, while a newly created camera has no corresponding effect. Keep the camera binding explicit, release old references, and decide which active requests should migrate. Do not assume changing CurrentCamera is authorized merely because a VFX needs a closer view. This research defines behavior for future integration and leaves current camerawork untouched.

Choose the intended audience for every layer. A hit accent shown to the attacker may differ from a defensive cue shown to the target and a distant observer's simpler world effect. Parenting alone does not determine network replication: who creates the instance and where it replicates also matter. A local instance under Lighting is not automatically a server-authored global change. Document execution side as well as parent, and verify each observer rather than assuming the Studio editor preview represents every player.

Highlights deserve particular scrutiny because depth treatment can change information access. Roblox's [HighlightDepthMode reference](https://create.roblox.com/docs/reference/engine/enums/HighlightDepthMode) defines the relevant enum; the intended occlusion behavior must be selected deliberately. An outline that remains visible through a wall can reveal an opponent who should be concealed. A purely aesthetic pass must not silently add that capability. Check front-facing, occluded, partially occluded, and offscreen cases against the existing game rules.

## Light, glow, and image treatment are different

A local light illuminates nearby surfaces; a bright particle image and bloom create a different perceptual effect. Use an actual light only when the brief requires a pool of illumination and the cost is justified. A small flash near a wall may benefit from illumination, while dozens of continuous lights attached to every spark create a different performance problem. Test the light contribution independently by comparing the same world effect with the light layer disabled.

The production question is not whether more layers look impressive in an empty scene. It is whether each layer adds a recognizable improvement during representative play. Check whether a local light destroys material contrast, whether bloom erases the fighter's silhouette, whether blur hides the next threat, and whether a screen image collides with mobile controls or existing health information. These failures can exist even when the particle count is extremely low.

## Claude review and cleanup requirements

Require a layer ledger with owner, execution side, parent, audience, compositing rule, start/end conditions, and restoration behavior. Ask Claude to explain how two simultaneous abilities resolve without resetting one another. Demand cancellation during entry, at peak emphasis, and during recovery; include respawn and camera replacement. Do not accept “cleanup added” without identifying what was created and what remains owned elsewhere.

Negative instructions should forbid editing approved UI assets, permanently changing environmental lighting, hiding control denial in camera treatment, or making ordinary attacks anchor or freeze players. The G-only rule still applies. Reduced-flash and reduced-motion preferences must be consulted before a screen treatment begins, not only after a peak has already appeared. A completed report should distinguish documentation review, proposed coordinator logic, and actual multi-client evidence. No such engine evidence has been produced by this note.

## Related

- [Accessible impact and evidence](07%20Design%20accessible%20impact%20and%20record%20quality%20evidence.md) constrains aggregate screen treatment.
- [Approved intent replication](05%20Replicate%20approved%20effect%20intent%20without%20trusting%20cosmetic%20claims.md) defines audience and authority.
- [Texture alpha preparation](01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md) separates bloom from source correction.
- [Asset readiness](04%20Prepare%20assets%20and%20streamed%20targets%20before%20the%20effect%20deadline.md) ensures optional images cannot block gameplay.
- [Existing lifecycle states](../../Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) governs request cancellation.
- [Existing cost measurement](../../Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) tests light and screen layers independently.
- [Charge aura with readable fighter](../../Design%20Recipes/02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md) provides a silhouette-focused comparison.
