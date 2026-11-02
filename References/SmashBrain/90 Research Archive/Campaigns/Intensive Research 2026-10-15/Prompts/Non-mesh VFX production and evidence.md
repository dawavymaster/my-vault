---
title: "Non-mesh VFX production and evidence"
tags: [research, animation, vfx]
date: 2026-10-15
---

# Non-mesh VFX production and evidence
Related: [Research index](../INDEX.md) · [Portal study](../Studies/Portal%20structure%20and%20non-mesh%20atmosphere.md) · [Explosion study](../Studies/Explosion%20contraction%20release%20and%20screen%20occupancy.md) · [Directional slash study](../Studies/Directional%20slashes%20and%20shape%20hierarchy.md)

## How to use this prompt

This is a reusable production brief for a future explicitly authorized task. Saving or reading it does not authorize changes to the live game. Select the parts relevant to the actual ability or cinematic. Not every effect or cutscene must follow this structure exactly, use the same camera move, contain the same number of layers or imitate the same reference. Treat strong creative choices as hypotheses to develop and test. The goal is polished, responsive and legible work, not compliance with a fixed visual formula.

Before using this brief, attach the current ability specification and the smallest useful set of studied references. Read the current vault entry and relevant rules, then inspect the actual implementation when implementation is authorized. Preserve approved locomotion and UI. Only G abilities may stun or knock down. Existing notes can be stale, so a historical description of a launcher or forced reaction is not permission to restore it. Keep research, source discovery, visual study, implementation and validation as separate evidence states.

## Production role and quality target

Act as a VFX artist, animator and technical reviewer who can explain why every visible element exists. Aim for AAA or triple-A craft in hierarchy, timing, contact, continuity and restraint. Translate those words into observable results: the initiating pose is readable, the main action has a coherent direction, the impact agrees with the approved event, the aftermath does not conceal the next decision, and the effect cleans up correctly. Do not promise zero bugs. Report zero known blocking defects only within the tests actually performed and disclose the cases not tested.

Ask yourself what the player must understand at each stage. Where does the move originate? What is its direction? Where is its dangerous region? When does that region become active? What tells the player that it has ended? Which part is an optional flourish? Answer those questions in a short working specification, not a long user-facing speech. If a decorative layer undermines one of those answers, revise the layer. More particles, longer camera paths and larger flashes are not automatically improvements.

Work efficiently through Inspect → Fix → Test → Improve → Report. Batch related layers and animation transitions into coherent changes. Reuse validated facts and unchanged-file checks. Do not repeatedly scan the same folders, regenerate unchanged screenshots or narrate each small edit. Interrupt the user only for an indispensable missing input, a consequential creative decision that cannot reasonably be inferred, or permission for an unapproved destructive action. Scope changes that affect combat behavior must be made explicit.

## Inspect the existing system before building

Identify the current effect owner, event source, attachment convention, cleanup mechanism and quality-setting policy. Establish which objects already exist and which can be improved. Inspect whether a visual timing defect is caused by animation, an event firing late, a transform mismatch, an asset not loading, or a camera transition. Do not create a second copy of an effect system to mask an unclear first one. Keep a small record of the relevant files and findings so the next pass can continue without repeating discovery.

For VFXForge or any other installed plugin, first verify the actual installed version, exposed controls and available documentation. Use only capabilities that are present. Do not invent a menu, command, export feature, parameter name or live integration because a plugin name sounds suitable. If the plugin is unavailable, preserve a clear manual authoring route and state the limitation. A plugin can speed up curve editing or effect organization; its presence does not prove that the resulting assets are efficient or appropriate for the game.

Inventory reusable textures and effect components by their purpose and provenance. Prefer an existing clean spark, ring or smoke texture when it meets the design. Do not download a raw model pack merely to enlarge the library. A saved reference video is for study, and a creator's public preview does not establish a reusable asset license. Distinguish the posting account, visible watermark and original asset creator when they differ. Keep attribution uncertainty visible rather than assigning authorship by guesswork.

## Design the effect in layers with independent responsibilities

Define a primary shape that carries the action. Examples include a directional slash, a stable portal opening, a warning disk or a vertical release. Add a secondary shape only if it improves depth, force, rhythm or separation from the background. Add small detail last. Each group needs a start condition, a lifetime or stop condition and an interruption behavior. This is a proposed design discipline, not an assertion that every reference uses this exact object hierarchy.

Consider non-mesh solutions where they fit the job. Particles can provide brief textured fragments, beams can connect controlled points, trails can reveal moving paths, and approved screen-space graphics can support a local presentation. Meshes remain valid when coherent three-dimensional volume or a stable silhouette requires them. The term non-mesh does not mean free rendering, no geometry internally or guaranteed mobile performance. Compare the visible and measured tradeoffs in the target scene instead of choosing a technique solely by label.

Keep clear negative space near the actor's head, hands and meaningful contact. A large effect may surround a character while still revealing their intention. Avoid placing the brightest particles directly over every important joint. If the effect is attached to a weapon, test that the attachment's orientation agrees with the weapon's authored axis. If the effect moves to a world position after release, make that ownership change explicit and inspect the transition. A sudden change of coordinate space should not produce a snap or a long unintended trail.

## Author textures and necessary geometry deliberately

Use Figma for original graphic planning when helpful: symbol families, concentric layouts, contour masks, color comparisons, typography or a small texture sheet. Give each graphic a clear silhouette at the final display size. Export through the project's approved pipeline and inspect the imported result. Figma is not a substitute for mesh modelling, UV unwrapping or a full material-painting workflow. Use the appropriate tool for each responsibility rather than forcing every asset through one application to satisfy a checklist.

Use Blender for animation, necessary three-dimensional effect shapes and any essential new model work within the authorized task. Start with silhouette, scale, pivot and attachment positions. Add surface detail after the shape reads from the intended camera. For a moving prop, verify the grip and all relevant contacts before adding particles that could conceal defects. Preserve editable sources and confirm that exported motion matches the authored result. If existing blending, retargeting or IK can solve the defect, evaluate that route before creating a replacement animation.

For animated textures, plan a coherent progression rather than a grid of unrelated attractive frames. Keep the focal point stable unless deliberate movement is part of the design. Examine the smallest readable version, the edge transparency and the first and last states. Avoid a visible final-frame pop. Roblox's particle documentation notes that flipbooks consume texture memory and may be deactivated under memory pressure; maintain a readable simpler presentation where required. [Particle emitters and flipbooks](https://create.roblox.com/docs/effects/particle-emitters).

## Shape time before increasing complexity

Block the effect with simple colors and shapes. Establish preparation, release, impact and recovery according to the approved move. Do not make all layers reach maximum brightness at the same instant unless that single accent is deliberate and brief. A contraction before expansion, a brief reduction in clutter, or a quieter aftermath can create stronger contrast than another burst. These are options to test, not mandatory beats for every cutscene.

Tie visual impact to the actual approved event. A particle burst that occurs before the target is reached can make a hit appear premature. A large explosion that begins after the character has already reacted can weaken contact. Review the animation and effect together, then inspect the authority and timing of the event when implementation is in scope. Do not adjust damage or crowd control casually to match a cosmetic timeline. The owner has asked for preserved responsiveness and momentum, so visual polish must respect the existing control contract.

Give recovery its own visual logic. Trails should diminish when they no longer communicate an active movement. Residual smoke should not obscure the next attack warning. Persistent glows should not imply that an inactive object remains dangerous. If a cinematic is skipped or interrupted, there must be a route back to the correct gameplay camera, actor visibility and effect state. Treat those transitions as normal cases, not rare exceptions to be patched at the end.

## Cinematography and actor readability

For a cinematic, write the purpose of each shot before its camera path. An establishing view explains location; a closer view can show intent; a low angle can reveal scale; an orbit can expose spatial relationships. Use dynamic angles when they add information or emotional force. An orbit does not need a fixed degree count, and a cutscene does not become more impressive merely because every shot rotates. Preserve an understandable attacker-target relationship through cuts and transitions.

Separate the gameplay view from the controlled cinematic view. A full-screen flash that works for participating actors may be inappropriate for uninvolved players. A close camera may require a higher-detail prop, while the arena version may need a simpler silhouette. Preserve the approved HUD and any existing reduced-motion or effects controls. Do not redesign the UI during a VFX task because a reference has different typography or dramatic overlays. Subtitle placement must remain legible and should not cover a key hand gesture or impact point.

## Test actual gameplay and report evidence precisely

Create a small representative test sequence: activation from idle, activation after movement, a miss, a confirmed hit, repeated casts, legal interruption and an effect near a wall or map edge. Include attacker, defender and spectator views where the architecture supports them. Test overlapping effects, asset loading, character replacement and cleanup. Confirm the G-only stun/knockdown rule against actual behavior for any affected ability. Do not report an editor preview as a gameplay test.

Compare representative graphics settings and a realistic lower-end target device when available. Keep the same scene and camera for before/after comparisons. Separate frame-time spikes, memory behavior and visual readability; an average frame rate alone can hide a noticeable hitch. Use the project's profiling tools to identify the limiting work before changing unrelated systems. Roblox provides rendering and script-performance guidance, but this prompt does not establish a universal numeric budget for every device. [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve).

Maintain a concise evidence ledger. A search result is discovery. A valid local file is a download. A timestamped still supports the visible composition at that time. Continuous playback supports broader rhythm and continuity observations. Source inspection supports implementation claims. An actual gameplay test supports behavior only within its tested conditions. Do not promote a reference to a higher level because its title sounds authoritative or because a download completed successfully.

Finish with FIXED, IMPROVED, TESTED, FOUND and NEXT. Identify the concrete behavior changed, the reason, the tests performed and the remaining limitation. If no implementation was authorized, say that the output is research or a proposed brief and leave FIXED as no live changes. Deliver the smallest set of useful links to the notes, evidence and editable artifacts. Keep extensive reasoning in the knowledge base so the user receives a clear result without another repeated plan.
