---
title: Spider-Man cutscene prompt
tags: [spider-man, cutscene, cinematography, animation, figma, blender, claude]
date: 2026-10-11
---
# Spider-Man cutscene prompt

This is a complete production brief for a proposed 32-second version of **Web of Manhattan**. It specifies the story, staging, character performance, background, camera work, Figma texture production, Blender animation, effects, subagent responsibilities and review process. It is saved as reference material. Writing or reading it does not authorize changes to the current game.

The existing Spider-Man note describes a different 33.97-second sequence. This proposal does not claim to replace that implementation. Its timing, environment and choreography become an implementation task only when the owner asks to build this version. No current gameplay animations, approved gaits, costumes or combat balance should change as a side effect.

The detailed timings and framing below form a coherent starting design, not a rigid formula. Improve individual shots when the result better suits Spider-Man and the scene, while preserving readable geography, clear web connections, the intended dramatic progression and the owner's explicit requirements. If timing changes, update the whole shot and event schedule together.

## Prompt for Claude

Direct **Web of Manhattan** as a premium Roblox Spider-Man cinematic. Deliver the feeling that the city is a space Spider-Man understands instinctively: every ledge is an opportunity, every change of height becomes momentum, and every web has a deliberate destination. The opponent supplies aggression. Spider-Man responds with alertness, economical dodges, expressive acrobatics and a carefully prepared web finish.

The result should be exciting through choreography and direction. Do not substitute an enormous explosion, arbitrary red energy, an unexplained sky portal or nonstop camera shake for Spider-Man's actual movement language. The memorable image is Spider-Man using two structural web anchors to redirect himself into a decisive kick, followed by a huge web net catching the opponent in the service court below. His final pose is controlled, elevated and confident, with the entire route visible behind him.

Keep the unmistakable in-game Roblox avatar. Preserve the selected costume and recognizable mask silhouette. Give the existing rig impressive performance through correct posing, timing, spatial relationships and secondary motion. Do not remodel him into a realistic human or replace the approved character body to make the cinematography work.

Use the following direction at extremely high fidelity. Favor a small number of fully resolved, beautiful spaces over a vast unfinished city. The camera should make the set feel extensive while every surface it approaches holds up to close inspection.

### Assignment and production scope

Use SCRIPT ONLY when the owner asks for a script, notes or a prompt. In that mode, develop and review the production package without changing Studio, publishing assets or running an installation. Use IMPLEMENT only when the owner explicitly asks to build the cutscene. In that mode, use this document as the production brief and complete the actual tool work, integration and gameplay verification.

The proposed runtime is exactly 32.00 seconds from the first presented cinematic frame to restored gameplay presentation. Do not include an unpredictable loading delay in those 32 seconds. Prepare required assets before revealing the first shot. If loading cannot complete, use the game's validated fallback rather than showing a frozen character or an empty set.

Read the existing Spider-Man note, cinematic master prompt, video study, cutscene system note, VFX pipeline and relevant tool workflows once. Inspect current code only when implementation requires it. Preserve current game behavior and work already approved by the owner. In particular, do not reuse or reapply the reverted animation199 experiment.

### Deploy subagents with defined responsibilities

Deploy subagents for substantial execution of this brief. They should contribute concrete work and critical review, not merely repeat the brief back to the integrator. Keep one shared timeline, one coordinate convention and one asset manifest so their outputs fit together.

Assign a choreography and character specialist to Spider-Man's movement, target reactions, silhouettes, web-shot gestures and believable continuity. This specialist owns the action description and contact poses. They must catch impossible changes of direction, missing web anchors, hands that let go unintentionally and target reactions that precede a hit.

Assign a cinematography specialist to camera paths, screen direction, focal subjects, framing, transitions and the final composition. This specialist must evaluate the scene without effects first. They should be able to explain the purpose of every camera move and remove moves that compete with the action.

Assign an environment and texture specialist to set composition, close-up architecture, surface variation, Figma source frames, texture exports and material assignments. This specialist must prioritize assets by the cameras that see them, including the final wide view. Background detail needs intentional placement rather than uniform clutter.

Assign a technical animation and effects specialist to Blender export compatibility, rig-space conversion, web behavior, effect reuse, event synchronization and cleanup. Assign a separate reviewer, after a coherent preview exists, to challenge visual quality and character accuracy. The reviewer must identify defects by shot and time, explain why they matter, and propose a correction.

Respect the available concurrency limit. Run these roles in two waves if necessary; do not spawn an excessive number of agents. Each helper owns a separate local output folder or clearly separated files. The integrator alone modifies live Studio scripts and installs combined assets. No two helpers may overwrite the same script, Blender scene or Figma node without an agreed handoff. If agent tools are unavailable, perform the passes explicitly and disclose that limitation instead of inventing independent review.

### Creative direction and Spider-Man performance

Spider-Man should look observant before he looks powerful. His head locates the threat, his shoulders organize the response, and his body moves along a purposeful route. His quickness comes from anticipation and efficient redirection. Show the audience the setup just early enough that the payoff feels clever rather than random.

Keep his motion elastic without stretching the actual avatar mesh. Compress the stance before a push, extend through takeoff, tuck to clear a ledge, and reopen before landing or contact. His torso, head and limbs should not all rotate at the same rate. Use small offsets in their timing to imply coordination and weight.

Classic R6 arms and legs are single rigid pieces. Phrase poses around shoulder and hip rotation, root placement, torso attitude and hand endpoints. Do not describe or animate an elbow bend or articulated knee that the model cannot perform. A crouch can read through hip flexion and body placement; it does not require an invented joint. If a particular pose needs a rig capability that is absent, re-stage the pose first.

The white eye lenses must stay clear and recognizable. Small lens expression is optional only if the existing costume supports it safely; do not replace the mask or attach cartoon eyes as a shortcut. Let head angle, timing and shoulder attitude communicate personality. Keep web-shot hands faithful to the available Roblox hand geometry rather than adding unsupported fingers.

The opponent is a valid target represented by the game's cosmetic cinematic actor system. Their identity and costume should remain intact. Avoid a fixed villain sculpt that breaks when a different player is targeted. Adapt contact positions to measured target bounds, with reasonable limits for unusually large or small characters. The target is never casually dropped into civilians or deliberately driven through occupied rooms.

### Environment concept and geography

Set the scene at warm dusk just after rain in a dense Manhattan-inspired district. The sky retains a cool blue upper region while low sunlight creates warm edges on brick, metal and wet stone. Building interiors provide a few quiet amber rectangles. The scene should feel inhabited and maintained unevenly over decades, with repairs, grime and small traces of everyday use.

Build one coherent location: a modest roof above a service court, a neighboring taller facade, a visible fire escape, and a short street opening beyond the court. The action travels through this same place. Do not switch between unrelated rooftop, downtown and alley backdrops that cannot spatially connect.

Use the roof of a low service annex as the opening platform, with taller midrise facades surrounding it. A roof only 4.5 avatar heights above the court is not the roof of a towering skyscraper. The facade beneath it leads into the court, allowing a continuous descent that can be understood in a medium-wide shot. A second building provides opposing structural web anchors and a final elevated perch. The distant skyline extends the world but does not carry contact, shadows or web attachment points that need real geometry.

For previs, define H as the measured standing height of the actual Spider-Man cinematic actor, from sole to top of head in a neutral stance. Use a right-handed project convention only after documenting how it maps into Roblox and Blender. In the scene description, use Roblox Y as up, the long direction of the court as Z, and X across the court. All coordinates below are provisional proportions, not literal unverified import coordinates.

Place the court floor at Y = 0. Place the main roof at approximately 4.5H above it; a nearby upper facade continues higher. The court should be roughly 5H wide and 9H long, giving the capture room to bow inward without hitting the floor or walls. The opening roof should have at least 4H of usable fighting depth and 5H of readable lateral space. Adjust dimensions to the actual rig and camera clearances, not the other way around.

Build a substantial lower maintenance balcony at approximately Y = 2.8H, below and alongside the roof-edge route. It has real support brackets, a visible top surface and enough depth for both actors' brief encounter. Continue it toward a short service gantry overlooking the capture space. Design a deliberate opening at the gantry end facing the net; do not make the target pass through a solid guardrail. Give the balcony a muted green-painted structural edge to make it recognizable across shots. This is required action geometry, not decorative set dressing.

The target reaches this balcony by approximately 11.5 seconds and remains visibly supported there through the preparation and most of the approach. They recover, counterattack and pursue along its length. They do not float or fall in slow motion for ten seconds while Spider-Man completes unrelated actions. The final kick near 22.70 seconds sends them from the gantry opening into the receiving net. Author that short unsupported interval and the catch together.

The opening hero position is near the near-left section of the roof. The target enters from the opposite side. The eventual route bends along the right facade and lower balcony before descending toward the court. In primary wide views, the dominant action direction is left to right. Establish reversals through a neutral wide or a clearly visible change of body direction rather than silently flipping screen geography.

Create named anchor locators before animation. Use A for the first swing anchor on a reinforced roof beam, B for a counter-anchor on the opposite building's structural cornice, C for the wall-contact route, and N1 through N4 for the final capture net's attachment points. Use a visible masonry or metal structural feature for every anchor. Do not fasten major loads to a thin drainpipe, loose sign, decorative antenna, air-conditioning hose or glass pane.

The final web net spans the court like a tilted, yielding hammock, with its lowest loaded point safely above the floor. It does not behave like an invisible concrete wall. Its far edges remain attached, its center moves in response to the target, and the target's speed visibly decreases over a readable interval. Keep enough clearance that the camera can see the caught body and the stretch of the surrounding strands.

### Detailed rooftop dressing

Make the roof a collection of surfaces with distinct histories. The main membrane has broad, slightly uneven seams, patched rectangles, subtle aggregate and thin irregular wet areas where water has not fully drained. Keep the material calm enough that the red-and-blue avatar silhouette remains easy to read. Avoid equally spaced scratches or noisy detail covering every square inch.

Parapets should have a masonry base with capstones, believable thickness, slightly chipped corners and darker streaks below joints. Close camera passes must show actual top and side geometry. Put damp accumulation where water would collect, and lighter worn edges where hands or maintenance traffic might polish the surface. The capstone chosen for the final perch needs a clean, readable top plane and enough depth for the actual avatar support pose.

Place a compact mechanical cluster on the far roof edge: one HVAC housing with a readable grille, a low service conduit with brackets, a vent stack, a small electrical enclosure and a neatly bounded maintenance pad. These objects create foreground occlusion and scale. They must not form an obstacle maze on the action route or force the camera through machinery.

Add a weathered access door with a slightly recessed frame, chipped lower paint, a handle, hinge blocks and a small protective canopy. Use visible geometry for the frame and handle where the camera approaches. A distant door panel can be simpler. The frame should catch light differently from the door face; a single flat painted rectangle is insufficient in a hero shot.

Include a tied cable bundle, one folded maintenance tarp, a shallow puddle beside a clogged drain, several isolated leaves, a paper scrap near the parapet and a few loose gravel pieces. Place them where wind and drainage explain their presence. Give only selected small items secondary movement during the launch. Do not make every prop react to a tiny footstep.

### Detailed facade and court dressing

The main facade should combine warm brick with repaired mortar, occasional replacement bricks, stained sill edges and darker vertical runoff near drains. Model window recesses, ledges and the nearest structural trim. Vary a small number of window conditions: a dark interior, an amber room, a partially lowered blind, a closed curtain and a slightly reflective pane. Avoid a repeated checkerboard of identical illuminated windows.

The fire escape is a useful depth element: narrow landings, clear rail spacing, support brackets, cast shadows and a folded lower ladder. Use it to reveal parallax during the facade tracking shot. Keep its silhouette legible and place the action beside it, not through it. The camera must not cross a railing by accident merely because its endpoint has a clear view.

At court level, include a service door, a utility cabinet, a loading ledge, a few stacked crates, a drain channel and a small stair. Put heavier clutter at the margins. Leave a clear central volume for the web catch. Containers should have variation in scale and material, but their count should serve composition rather than fill every gap.

The floor can be worn concrete meeting patched asphalt near the street opening. Show repaired cracks, aggregate variation, a shallow runoff channel, faint wheel scuffs and local dirt accumulation around bases. The surface must remain one coherent material story; do not create a patchwork of unrelated texture tiles. Use puddles selectively as reflective-looking shape and light accents, without promising real-time planar reflections that the runtime does not implement.

The distant street opening supplies depth through a curb, a few parked vehicles, a restrained traffic-light silhouette, a lit shop window and layered building fronts beyond. Vehicles remain background elements unless the shot explicitly uses one. No random traffic crosses the target's route. If distant people are used, keep them far away and out of danger; moving silhouettes are optional and should not compete with the main action.

The skyline should have distinct building heights, rooftop tanks, occasional mechanical silhouettes and gradual atmospheric separation. Avoid one flat wall of repeated towers. Put the strongest distant silhouette behind an area of empty sky, not directly through Spider-Man's head or eye lenses. Give the final composition an identifiable landmark already seen near the opening, so the environment feels continuous.

### Figma is required for texture production

Use Figma as an actual texture-authoring and layout tool during authorized implementation. Do not merely write “Figma used” in the report. Create organized source frames, reusable vector elements, variants and export-ready atlases for this set. Preserve the editable Figma file and document which exported image belongs to which material or effect.

Before writing to Figma, load the applicable Figma skills and use the tool workflow they require. Reuse the project's existing file or an appropriate organized location when available. A new file is acceptable only through the supported creation workflow. Keep texture production separate from unrelated UI screens and existing approved game designs.

Create a texture manifest with asset name, source frame, intended mesh/material, export size, color or alpha role, UV assumptions and visual priority. Suggested working sizes are 2048 pixels for a close-up atlas and 1024 pixels for a secondary atlas, subject to the actual budget and camera tests. Distant surfaces may need less. Do not upscale low-resolution source material and call it additional detail.

Author these texture families:

1. **Brick and mortar:** a restrained base pattern, several repair regions, subtle color variation and separate runoff masks. Vary broad regions rather than placing high-contrast spots on every brick. Tile boundaries must join without a visible seam.
2. **Roof membrane:** large seams, repair patches, restrained grain, slightly different panel values and a selective wetness-color mask. Keep large shapes readable at an oblique angle.
3. **Concrete and stone:** fine aggregate, weathered capstone faces, hairline cracks, occasional chips and darker bases. Use geometry for a real missing corner seen in silhouette rather than a painted fake hole.
4. **Painted metal:** a muted base, edge wear around handles and corners, local rust below fasteners and a few shallow scrape directions. Avoid identical rust on every side regardless of exposure.
5. **Window and interior cards:** blinds, curtains, muted interior depth suggestions and a small number of light variations. Use real recess geometry in the nearest windows; these textures should support depth rather than replace it.
6. **Ground dressing:** leaf and paper variants, small grime decals, drain staining and a few low-contrast scuff masks. Crop tightly and avoid large transparent image areas that add needless overdraw.
7. **Web and impact support:** tightly controlled strand/noise textures, small impact accents and optional spider-sense marks where needed. These support three-dimensional webs and readable contact; they do not replace the physical net with a flat picture.

Use named source frames and a concrete initial export plan:

| Figma source frame | Initial export | Main use |
|---|---|---|
| SP_Court_Brick_A | 1024 × 1024 PNG | Warm main facade; upgrade only if close-camera texel density requires it. |
| SP_Court_Brick_B | 1024 × 1024 PNG | Cooler repaired adjoining facade with different broad variation. |
| SP_Roof_Membrane | 1024 × 1024 PNG | Roofing, seams and local patch patterns. |
| SP_Court_Ground | 1024 × 1024 PNG | Coherent paving and restrained wear. |
| SP_Utility_Atlas | 1024 × 1024 PNG | Door, equipment and utility panel color detail. |
| SP_Wear_Atlas | 1024 × 1024 transparent PNG | Separate runoff, grime, paint-wear and repair masks. |
| SP_Window_Atlas | 1024 × 1024 PNG | Distinct secondary-window and interior variants. |
| SP_Web_Surface | 512 or 1024 square PNG | Fine strand surface detail at the proven viewing distance. |
| SP_Impact_Detail | 1024 × 1024 transparent PNG | Selected small contact and debris accents. |
| SP_Perch_Stone_Close | 2048 × 2048 PNG if needed | Final close-view capstone and adjoining stonework. |

Use those canonical names consistently across exports, materials and handoff files. These sizes are starting budgets, not mandatory resolutions. Preview tiled materials in a repeated grid before export, and increase a texture's resolution only when the actual camera proves that it needs more detail.

Keep exports clean: deliberate alpha, adequate atlas padding, no accidental editor background, no transparent borders bleeding into neighboring islands, and consistent color treatment. Check textures on their actual meshes in Roblox at the shot distance and lighting. A beautiful Figma frame viewed straight on is not proof that the mapped material works at a grazing angle. Do not bake strong fixed sunlight into a color texture that must respond to the scene's real lighting.

Figma does not by itself create physically meaningful normal maps, roughness, metallic response or volume from arbitrary artwork. Use its authored color and mask designs appropriately. Derive or bake other maps through a validated asset pipeline where necessary, preserving the connection to the Figma source. Match file naming and import settings to the material system actually used by the game. Do not invent unsupported SurfaceAppearance behavior or claim a mask has a physical effect if it is only color.

Use decorative graphic elements sparingly and follow the project's texture moderation requirements. Prefer nonverbal architectural detail to unnecessary words or logos. Do not spend the texture budget on tiny text that will never be legible in a moving shot.

### Blender animation and asset requirements

Use Blender for newly authored character animation and the camera previs. Start from the actual compatible Roblox rig or the established project rig whose export conversion has been verified. Preserve joint names, rest pose, motor bases, character scale and the intended costume attachments. Animate the target on a compatible rig with adjustable contact offsets.

Before producing the complete scene, export a short sample containing a neutral pose, a crouched support pose, a web-shot gesture, a body turn and one camera move. Verify it in Roblox. Confirm that the rig faces the expected direction, that local translations are not multiplied by scale twice, that hands end up where they did in Blender, and that camera axes are converted correctly. Correct the export path before authoring 32 seconds of animation on top of an unverified convention.

Use a single master timeline with explicit event markers. Separate hero root travel, hero joint animation, target root travel, target joints, camera path, web attachments and effect cues. Root motion must have one owner at runtime. A baked root displacement must not be added again by a director's PivotTo path.

Create new Blender assets only when an existing appropriate asset cannot meet the shot. Likely necessities are a hero-quality parapet or structural anchor piece, selected close-up facade geometry, a dimensional web impact splat, or a net structure that cannot be achieved cleanly through the existing web system. Do not rebuild every dumpster, vent or dust emitter from scratch merely to satisfy tool usage. Conversely, do not use a low-quality placeholder for a prop the camera nearly touches.

For new geometry, inspect normals, backfaces, thickness, smoothing, silhouette, UVs and import scale. Keep intentional hard edges on architectural parts and the Roblox body. Smooth curved organic or web forms where appropriate. Do not over-smooth a block avatar or leave an accidental faceted curve in a close-up strand bundle.

### Effects acquisition and reuse

Inventory the relevant local files and existing game assets before making or downloading replacements. Start with the documented SpiderFX122, available web components, VFX181, VFXLibrary165, VFXTextures165/181 and existing Blender-created effect models. These names are inspection leads from project notes, not proof that every desired effect is present or ready to use. Check actual contents and compatibility.

Review local VFX reference videos as visual references. A showcase video is not an importable effect package and does not grant access to its source assets. Keep the distinction clear in the manifest.

Use excellent online or Toolbox assets when they genuinely fit the scene. During implementation, search for the specific missing need, inspect the actual asset, record its source and permitted use, and test it in isolation before integration. Do not guess asset IDs or choose a pack based solely on a thumbnail. Inspect imported scripts and dependencies; do not run arbitrary embedded behavior as part of a visual asset import. Retain only the intended, understood runtime components and respect provenance.

Judge an effect by the shot: scale, timing controls, transparency, color, material response, silhouette from the moving camera, performance, cleanup and whether it can follow the shared scene clock. A very elaborate effect that obscures Spider-Man or requires an incompatible controller is a poor choice.

The core palette is pale web white with a slight cool tint, warm dust and masonry, muted grey smoke and small neutral impact highlights. Spider-Man's suit supplies the strongest red and blue. Avoid unrelated colored lightning, glowing magical rings or energy beams. Reserve any comic-style impact mark for a brief readable accent with perspective and depth appropriate to the camera.

### Web behavior and attachment rules

Every visible web shot begins at the correct wrist or existing web emitter point. Show the strand traveling toward its destination before it bears load. The connection must then remain attached to the moving wrist or release deliberately. Do not leave a strand emerging from the chest, center of the palm or empty space beside the character.

Distinguish three web states. A fired strand travels with a leading tip and trailing connection. A load-bearing strand becomes taut along its force direction. A released or unloaded strand has controlled slack and secondary movement. Do not oscillate a taut line like a loose rope during the exact frame it is carrying both characters.

The swing path, body lean and apparent tension must agree. Distinguish the strand's pull from the body's travel: tension acts toward the anchor, while the actor's velocity can run tangent to the arc and point in a different direction. A convincing swing can therefore travel downward and right while its anchor is above and left. What fails is a trajectory with no relationship to strand length, tension or release. Use the root trajectory and anchor positions to guide the pose. Do not rely on unstable free physics for a precisely timed cinematic; an authored, tested trajectory with convincing tension is acceptable.

Avoid clipping thick strands through faces, torsos or walls. Keep strand density low enough to see hands and expressions. Near-camera strands need actual depth and a clean profile; distant strands can use the existing efficient representation when it holds up from that angle. Build small web splats at solid anchor points so the connection feels attached to a surface, with irregular fiber edges and subtle thickness.

The final net has thicker load-bearing perimeter strands, radial supports and a lighter interior weave. Its deformation should be broad and coherent. The target pulls a whole connected region inward, neighboring cells stretch with it, and the outer anchors stay fixed. Avoid independently wobbling every crossing or scaling the entire net uniformly like a flat rubber image.

Prepare that weave through a visible compact web bundle rather than implying that two ordinary straight strands spontaneously generate a net. Reuse or adapt the documented strand-wrapped web-bomb concept if an appropriate working asset exists. Spider-Man seats the bundle at a defined web junction, establishes the far supports with separate shots, and the bundle opens outward along those lines. This is a proposed visual mechanism, not a claim that the current asset already behaves this way. Show the opening in depth during the preparation shots; by the final approach, the net is already present and ready to receive the target.

### Shot timeline

| Shot | Time | Main purpose |
|---|---|---|
| 1 | 0.00–2.40 | Establish the detailed roof, the court below and the district. |
| 2 | 2.40–4.60 | Reveal Spider-Man and the approaching threat. |
| 3 | 4.60–6.00 | Spider-sense and a readable change of attention. |
| 4 | 6.00–8.30 | Dodge, wrist web and the first redirection. |
| 5 | 8.30–10.80 | Swing-assisted side kick and movement toward the roof edge. |
| 6 | 10.80–13.20 | Facade contact, short wall traverse and target control. |
| 7 | 13.20–15.40 | Reveal the court and begin preparing the capture. |
| 8 | 15.40–18.00 | Opponent counterattack and two-anchor slingshot preparation. |
| 9 | 18.00–21.10 | Release into a fast, readable chase through the court. |
| 10 | 21.10–23.40 | Decisive aerial kick, proposed contact at 22.70. |
| 11 | 23.40–26.00 | Elastic web-net capture and deceleration. |
| 12 | 26.00–28.40 | Show the result and let the space settle. |
| 13 | 28.40–31.00 | Dramatic elevated Spider-Man pose. |
| 14 | 31.00–32.00 | Resolve the presentation and return gameplay cleanly. |

The final kick is the proposed primary gameplay payoff. Earlier exchanges and the subsequent net arrest are cinematic choreography unless the verified existing contract explicitly requires other damage events. Do not accidentally grant damage for every authored contact. The 22.70 marker is a proposal that must be reconciled with the current per-hero timing contract before implementation.

### Shot 1 from 0.00 to 2.40

Begin close to the rooftop surface, with a low view across a shallow irregular puddle and a capstone edge. The first readable shapes should be material and light: a cool wet membrane, warm grazing light on chipped stone, a distant window and the bottom of the city skyline. Avoid beginning in total black or with a full-screen flash.

Move the camera forward and gently upward, allowing the parapet to slide down in frame and the roof to open beyond it. Aim for an approximate 58–64 degree field of view, adjusted to the actual viewport. The move should feel like a small controlled crane rather than a floating drone. Near gravel and the capstone create parallax against farther equipment and buildings.

Reveal the court's opening in the right part of the frame, enough to establish that a lower space exists before the action uses it. Keep a rooftop tank or distinctive stepped cornice in the far background as a continuity landmark. Spider-Man is initially a small red-and-blue figure near the roof's left third, not a giant close-up from the first frame.

Use a soft city ambience, a distant mechanical hum and a slight movement of wind through a loose scrap. If sound assets are unavailable, specify these cues for later sourcing without inventing IDs. No camera shake. No unnecessary title card. End with the hero and target's approach lane readable in the same geographic setup.

### Shot 2 from 2.40 to 4.60

Cut on the reveal to a lower medium shot of Spider-Man, keeping the same side of the action axis. He is already supported on the roof, with a poised stance and a slight turn toward the approaching target. Use a restrained lateral arc of roughly 20–30 degrees combined with a small push, never a full circle.

Let his head move first. His shoulders and hips follow by small, distinct amounts. The near arm is relaxed but ready; the far arm keeps a clean silhouette instead of disappearing inside the torso. Weight is visible in the position of his soles and the relationship between hips and support. Do not add random idle bobbing to every joint.

Frame him against a quieter patch of brick or sky. The eye lenses need enough edge contrast to read. Keep a blurred but recognizable access door and vent cluster behind him; depth of field should not dissolve the entire environment into featureless color. Place the target entering the far side of the frame before the next cut so their approach is motivated.

At the end of the shot, Spider-Man's attention sharpens. He does not yet make the whole dodge. The target's shoulder begins loading the attack, giving the viewer the first piece of information that the next shot will clarify.

### Shot 3 from 4.60 to 6.00

Move into a tighter mask-and-shoulder view with a field of view around 40–48 degrees. Keep the lens far enough away that the mask remains proportionate. The camera is offset slightly from his eyeline, allowing one shoulder and a slice of the incoming threat direction to stay visible.

Show spider-sense through a brief, controlled visual accent around the head or in the near surrounding space. Prefer a few thin, directional pale marks that radiate and disappear, or an existing polished effect that has a similar readable function. Do not surround him with a solid white halo that erases the mask. Respect ReducedFlashes.

His head makes a quick recognition turn, then stills for a fraction of a second. This is the audience's anticipation beat. A short high-frequency cue can accompany it, followed by a small reduction of background audio emphasis. Avoid a loud generic explosion sound.

End with his torso beginning to move away from the incoming strike. Cut as movement begins, not after the entire dodge has already happened. The next shot must pick up the same lean and attack direction.

### Shot 4 from 6.00 to 8.30

Use a medium-wide side view that includes both full bodies and the near roof surface. The target throws a committed, readable strike. Spider-Man shifts his center of mass outside its path, clears the attacking limb with a compact body turn and places his support deliberately. The target should genuinely miss by a visible, small margin rather than pass through Spider-Man.

At approximately 6.6–7.0 seconds, Spider-Man fires a web to the target's attacking wrist or forearm. Adapt the attachment to the actual target rig and costume; do not obscure the hand entirely. Let the strand arrive, adhere and become taut before the target's arm is redirected. The web line should pass outside the hero's neck and face.

He uses the target's committed movement to turn them toward the roof-edge lane. The pull begins from his supported body position rather than from a magically stationary hand. His torso and near shoulder show the effort briefly, then he steps through it. Avoid an instant 180-degree target spin.

Track laterally with a gentle camera lead, allowing the facade and HVAC cluster to shift behind the performers. Keep enough empty space in the direction of travel. A small sole scrape and a few displaced gravel pieces are enough environmental response. This is a precise redirection, not a crater-producing impact.

### Shot 5 from 8.30 to 10.80

Spider-Man fires his free wrist toward structural anchor A above the roof edge. Establish A in frame or with an immediately intelligible shot connection. The new strand travels, adheres and tightens. The existing wrist tether is released or transitioned intentionally so the audience does not see an unexplained third hand or an impossible knot.

Using A, Spider-Man rises into a short pendulum arc across the target's side. His body first lengthens along the loaded strand, then turns through the hips to bring one rigid Roblox leg across in a clean side-kick silhouette. Keep the other leg positioned as a counterbalance. Do not tuck both legs into the torso and conceal which one makes contact.

The kick redirects the target toward the lower maintenance balcony beside the facade route. Spider-Man catches their torso with a deliberately shown control web during the short level change, guiding their landing onto that balcony rather than dropping them indefinitely. Keep the restraint below the shoulders and clear of the face and neck. This is an earlier choreographic hit, not a separate unapproved gameplay damage event. Show contact from a three-quarter angle with separation between the striking foot, the target and the background. A small impact accent and one restrained camera impulse occur after visible contact.

The camera follows the arc from slightly below and to the side, with the distant skyline rotating only as much as the authored tracking path demands. Keep the horizon mostly stable. End with the roof edge and descending facade visible so the next shot's change of height is understandable.

### Shot 6 from 10.80 to 13.20

Cut to a wider facade view. By approximately 11.5 seconds, the target reaches the lower maintenance balcony on the established control line. Show their feet/body finding the platform, their weight settling and the line releasing after support is secure. Spider-Man briefly uses the wall as a contact surface before joining that level. Do not show the target floating beside the building without support. Keep the route at the planned modest height above the court, not an unexplained skyscraper drop.

Spider-Man's wall movement is short and purposeful: two or three visible contacts along the facade, a head turn to locate the court, and a push away at the end. The soles should visibly reach the wall plane. His body follows the wall rather than clipping through its recesses. Preserve the costume's clearance from the fire escape and sills.

Track parallel to the facade, letting the nearest fire-escape rail cross a corner of the image as a brief foreground element. Keep its occlusion away from the exact wall-contact poses. Brick variation, recessed windows, worn sills and warm interior fragments should make the speed feel grounded in an actual place.

One small scrape of brick dust or loose grit can follow a strong wall push. Do not shatter every window or destroy structural architecture without a visible force. Spider-Man is using the environment skillfully, not randomly demolishing it.

### Shot 7 from 13.20 to 15.40

Use a descending three-quarter wide camera move to reveal the court and the capture space while both characters have reached the maintenance-balcony level. The camera descends; the performers do not need to keep falling with it. Spider-Man's eye line points toward N1 through N4. Let the camera show at least two of these structural features so the viewer can understand the net's eventual support. This shot supplies information before the final payoff.

From supported balcony positions, he deploys the compact web bundle and fires a small number of deliberate web shots that lay the capture perimeter. Sequence the wrist gestures clearly. Establish the nearer supports first, show the bundle opening, then connect the remaining supports through visible shots rather than a simultaneous four-direction wrist effect. Let some of this construction continue in the background of Shot 8. Do not instantaneously reveal a huge completed net without any setup. Keep the recovering target in the same wider composition or at its edge, supported on the balcony.

The first net strands are mostly unloaded. They can have slight sag, but they should not look like long rubber noodles. Anchor splats attach to actual surfaces. The net remains incomplete enough that Spider-Man's later movement and final preparation have a visible purpose.

The camera slows near the end of the shot, shifting from fast pursuit to a brief strategic view. The service door, loading ledge, drain and distant street opening give the viewer depth cues. Preserve breathing room around the main path; do not introduce a new foreground truck or billboard solely for spectacle.

### Shot 8 from 15.40 to 18.00

The target makes one forceful counterattack from the lower maintenance balcony and begins pursuing toward its service-gantry extension. Choose the exact action according to the target rig, but keep it consistent with the preceding recovery. Their recovery takes visible time; they cannot reset from a tumble to a perfect fighting stance in one frame.

Spider-Man avoids the immediate counter and reaches toward two laterally separated structural anchors. For this launch, both anchors must also lie ahead of his compressed launch position. In a launch-local frame where positive Z points toward the target, a starting layout is left/right offsets of approximately ±1.8H, a forward offset around 2.6H and an elevation around 1.6H above the launch position. Tune these values in previs, keeping a net forward pull. Two anchors directly opposite one another at the same depth would largely cancel and would not explain the intended launch.

Reuse A and B only if their established positions satisfy this geometry. Otherwise name the new points A2 and B2, place visible structural supports there, and show the new web shots before loading them. Do not silently teleport an old endpoint to a more convenient place. Keep the same anchor names in animation, environment, effects and the camera plan.

Frame the tension setup in a low medium-wide view. Both loaded strands should be readable, spreading toward distinct structural points. Spider-Man pulls his body into a compressed launch posture between their force directions. His feet or a supported intermediate perch explain how the initial tension is created. Hands stay attached until the deliberate release.

Slow the camera's approach for the last half-second, allowing the taut lines, shoulders and body alignment to register. Fine fibers can tighten; a few loose roof particles can shift. Keep the sound focused on a short elastic strain and the pause before release. This is the sequence's quietest concentrated beat after the opening threat recognition.

### Shot 9 from 18.00 to 21.10

Release into a fast slingshot traversal. Define which strand releases first, which continues to guide the approach, and when the remaining connection lets go. The root path should depart along a direction that follows the visible tension geometry. Do not send the actor at right angles to both strands without a separate push or redirected anchor.

Do not treat the entire 18.00–22.70 interval as ordinary unsupported flight across a tiny court. Retain one clearly visible guiding strand through most of the approach, then release it late enough that the final free-flight segment is short and believable. The proposed presentation includes a coordinated slow-motion passage during 18.00–21.10: begin by testing roughly half-speed progression through the authored traversal, with short smooth entries and exits. This is a cinematic presentation prescription, not permission to halve live-world physics or gameplay simulation. Hero, target, camera, web deformation and relevant effect cues must share the deliberate time mapping.

Resolve the actual trajectory, strand length, clearance and release instant in previs before final animation. Do not independently pick a release timestamp that the root path cannot support. If the compact environment cannot sustain the intended shot length without hovering, shorten the approach and give the recovered time to supported anticipation or aftermath. Update the entire 32-second schedule and contact mapping coherently. Readable, continuous action takes precedence over preserving this example's split to the hundredth of a second.

Begin with the camera slightly behind and below Spider-Man's path, then allow him to advance through the frame as the camera accelerates. The sensation is of the camera catching an already moving subject. Avoid a rigid camera-to-head offset that makes the environment appear to move while the hero remains frozen in the center.

Use close court details for parallax: a sill in the near corner, a utility enclosure below, a recessed doorway sliding past and a distant street opening holding relatively still. Keep motion blur claims honest; use actual supported effects or rely on clean framing and rapid parallax. Do not smear the whole frame with a generic blur that removes all directional information.

The target remains ahead on the maintenance balcony and runs toward the gantry opening under their own momentum. Spider-Man travels outside and alongside that route, using his swing to reach their flank. The target stays supported until the final contact; do not animate both actors in unsupported flight for the entire approach. Spider-Man overtakes the camera's initial position, rotates into the finishing alignment and prepares the striking leg. The rotation has a clear beginning and end; do not spin him repeatedly for decoration. His eyes orient toward the target before contact. The completed web net beyond the gantry opening is now readable as the intended catch.

### Shot 10 from 21.10 to 23.40

Cut to the decisive three-quarter contact shot. Establish Spider-Man, the target and the capture direction together before tightening framing. A field of view around 50–60 degrees is a useful starting point. Do not place the camera directly along the kick so that body overlap hides the strike.

Between 21.10 and approximately 22.30, Spider-Man completes his body alignment. The target begins reacting to the approaching threat but does not recoil from an impact that has not happened. Keep the striking foot separated from the other leg and from the far arm in silhouette. His trailing web or released fibers may describe the arc, but should not cross the contact region.

At the proposed 22.70-second contact, the foot meets the target's upper torso or another approved rig-relative hit region. Avoid face penetration and avoid forcing a large target's limbs into impossible positions. Show a brief compression relationship: Spider-Man's body follows through while the target begins traveling toward the net.

Use one sharp, tightly localized impact accent. A small expanding air/dust shape, a restrained radial mark or an excellent existing contact effect is appropriate. Preserve at least one clearly readable contact frame at normal playback. A camera impulse begins from the event and decays; it must not anticipate the hit or continue shaking through the entire capture.

A very brief coordinated emphasis can hold or slow the visible action if the current timing system supports it correctly. Do not independently slow the body while the camera, target and effects continue at full speed. Do not move the server damage event away from the visible payoff without resolving the shared timing contract.

End with separation after contact. The target has a continuous launch vector into the net. Spider-Man follows a different recoverable arc toward the final perch, with a visible web or plausible momentum path supporting that recovery. He does not vanish during the brightest effect and reappear standing elsewhere.

### Shot 11 from 23.40 to 26.00

Show the net catch from a wider offset angle. The viewer should see the outer anchors, the target entering the web surface and the court floor below. The scale of the net is now the spectacle. Let the web structure move in depth and cast or suggest coherent shadowing where supported.

The target first contacts the central region, then pulls it inward. The perimeter stays attached while radial and cross strands stretch together. The loaded region bows over a controlled period, spreading deceleration rather than stopping the target instantly. Keep the target well clear of the floor, rear wall and service props throughout maximum deformation.

Do not wrap strands across the target's face so densely that their identity disappears. Additional fibers may secure the torso and limbs with a readable restrained pose. The target remains a coherent body, with arms and legs reacting to the arrest instead of continuing the previous flight loop.

Let several small droplets and dust flecks move with the disturbance. Avoid a second explosive flash. The net's stretch, the sound of tightening web and the target's deceleration are the payoff. Use a short recoil of the whole structure followed by damped settling, not perpetual rubber-band bouncing.

The camera moves outward and slightly upward to show the entire catch while retaining depth. Keep the final perch visible near the frame edge, setting up Spider-Man's return without forcing another unrelated establishing shot.

### Shot 12 from 26.00 to 28.40

Give the audience a clear result. The target is caught, the net is settling, and the environment is still the same detailed court. The camera briefly observes this from a stable or gently drifting medium-wide composition. Dust thins instead of thickening at this point.

Follow a remaining guide web upward or use Spider-Man's movement across the frame to transition attention to the perch. This can be a modest tilt and lateral drift rather than a new hard cut, provided it preserves clarity. His recovery should include a visible hand or foot contact and a short settling motion.

Bring the quieter background back into awareness: warm windows, the service door, the runoff channel and a small moving scrap. Detail is now visible because the effects recede. Do not keep every emitter firing until the final fade.

### Shot 13 from 28.40 to 31.00

Finish with a dramatic low three-quarter view of Spider-Man on the chosen parapet. Give him a compact supported crouch or asymmetric perched stance that the actual rig can perform. One hand can contact the ledge while the other relaxes after releasing the web. Keep the planted hand, both legs and torso separate enough to read as an intentional pose rather than a folded pile of limbs.

Set his torso at a controlled diagonal. His head turns slightly back toward the captured opponent and then toward the city, communicating that the danger is handled. A subtle shoulder rise and settle is enough breathing. Do not turn the entire ending into a static freeze frame, but avoid large idle movement that weakens the silhouette.

Use the warm low sun as a rim on one side of the suit and cool environmental fill on the opposite side. Preserve red and blue fabric detail. Place a quiet patch of sky or lower-contrast architecture behind the head and shoulders. The captured target and net can remain smaller in the background, proving the outcome without competing for focus.

Let the camera rise slightly and ease into its final position over the first part of the shot, then hold long enough to appreciate the image. The horizon remains deliberate. A small amount of dust drifts through depth, distant windows glow and one released strand settles. This is controlled confidence after fast action.

Optional short quip: “You should really watch your step.” Use it only if suitable permitted voice assets or a requested voice workflow exist. The line must fit naturally inside the existing hold; do not create an awkward silent mouth animation or extend the runtime just to accommodate it. The sequence should work without dialogue.

### Shot 14 from 31.00 to 32.00

Return to gameplay through the existing validated cinematic transition system. A short controlled transition may conceal the remote-stage change, but it should not leave the screen black for an arbitrary duration. The final image must remain visible long enough before it transitions.

Restore the camera to the current valid gameplay character and current settings, not a cached character that may have died or changed during playback. Restore only the state this scene owns. Release cinematic controls, hide cosmetic actors, stop scene audio and clean up all scene-local effects, strands, temporary lights and post-processing.

The net catch is a cinematic outcome, not an instruction to leave the real opponent permanently suspended after the cutscene. Let the game's authoritative combat and ultimate system determine their actual post-scene state. No leftover invisible collision, anchoring, forced pose or HUD suppression may persist.

### Camera continuity and technical direction

Keep the location and action axis consistent across the entire sequence. Use the rooftop tank, access door, fire escape and street opening as repeated anchors. At each cut, write down the hero's position, velocity direction, pose, web connections and target position. The next shot starts from the same event state unless a clearly communicated time passage is intended.

Choose a stable local stage origin and author camera paths relative to it. Do not attach the whole camera rig to Spider-Man's rotating root for the entire scene. Follow a measured target point or a staged framing target as needed, blending targets deliberately instead of snapping look-at direction every frame.

Ensure positional and rotational continuity inside each shot. Shape speed through the path rather than applying the same ease-in/ease-out to every short segment. Constant-speed motion may use linear timing. Intentional cuts can be discontinuous; accidental one-frame camera flips cannot. Avoid singular look-at configurations when looking almost straight down or up.

Camera shake is secondary presentation. The scene must remain impressive with CameraShake disabled. Use no shake in the establishing and final hold shots, restrained impulses for physical contact, and at most subtle controlled vibration during the fastest traversal. Do not add continuous random position noise to every frame.

Focus and exposure support readability. A web in the extreme foreground must not pull focus away from the mask at an important acting beat. Depth of field must not blur the target at contact. Avoid bloom that turns web fibers into an opaque white sheet. Global color grading should retain suit separation and the warm/cool environmental structure.

### Event schedule and integration contract

Create one event table with times for web shots, web arrivals, load/release states, foot and hand contacts, target impacts, net growth, the proposed main payoff, audio and camera cuts. All contributing modules should consume the same authored event definitions or a validated mapping from them. Do not independently hardcode slightly different contact times across the Director, Choreography, FX and Sound modules.

The existing notes describe an older 33.97-second Spider-Man ultimate and list visible impact around 29.57 seconds with damage around 33.47 seconds. Treat that discrepancy as a reason to inspect current implementation when building, not as verified current behavior or a contract to copy. This new 32-second storyboard must not be applied by blindly scaling every old timestamp.

Inspect the current SpiderDirector132, SpiderChoreography122, SpiderStage132, SpiderFX122, CineRig122 and shared timing helpers if they are still the active route. Verify names and routing in the live game before modifying anything. Preserve existing fallbacks and server authority. Use the actual timing API, including any authored-to-real conversion, exactly once.

Do not change Spider-Man's base health, ability damage, cooldowns, movement speeds, default locomotion, melee kit, costume selection or other heroes' cutscenes. A new cinematic does not authorize those changes. Take scoped backups before installation and compare current source against the inspected source before overwriting it.

### Quality settings and performance

Make the full effect plan scalable. High quality can use richer web secondary fibers, more small dust particles and additional distant decoration. Lower quality must preserve the hero, target, load-bearing web lines, net silhouette, structural anchors and clear contact. Reduce supporting particles, light count and distant detail first.

Avoid layered transparency covering the entire frame. Keep dust localized and use short useful lifetimes. Reuse effect instances through the existing validated pooling system where appropriate. Do not accumulate dormant emitters, invisible mesh parts, sound instances or event connections across repeated plays.

Profile the actual Roblox playback at the heaviest moment: the finishing contact and net catch with both actors, environment, particles and camera active. Do not cite Blender render smoothness as a runtime metric. Record the test environment and actual results; do not invent a guaranteed FPS target for unknown devices.

### Review and acceptance

First review a no-effects previs. The scene must already communicate the dodge, the redirect, the route, the slingshot, the kick, the catch and the final pose. If it does not, fix staging and timing before adding smoke or post-processing.

Second review the imported rigs and camera in Roblox. Check the support poses, hand placement, weapon or costume attachments, root scale, silhouette and action continuity. Watch normal speed and the decisive contacts more slowly. A sequence of attractive stills does not prove that transitions are smooth.

Third review the complete sequence in actual gameplay. Confirm valid target selection, correct costume handling, the one intended gameplay payoff, camera restoration and normal controls after the scene. Test one repeated playback and at least one interruption such as respawn or map change. Use existing safe test paths and do not publish the game without the owner's separate instruction.

Require focused evidence for these acceptance checks:

- Every major web strand visibly originates from a valid emitter, reaches a real anchor and changes between taut/slack/released states coherently.
- No shot hides a missed contact behind an impact effect. The decisive kick meets the target at the shared event time.
- No foot or hand slides during a supposed stationary support pose; no body clips through the wall, railing, parapet or net anchors.
- Camera paths clear scene geometry, keep the action readable and do not contain unintended horizon flips or one-frame position jumps.
- The net catches the target in depth, decelerates them coherently and never intersects the floor at maximum load.
- Close-up background materials show intentional detail without noisy tiling, UV distortion, flat fake recesses or missing backfaces.
- The final pose is supported, unmistakably Spider-Man, readable without effects and held long enough to register.
- ReducedFlashes, CameraShake and quality settings are respected; the scene remains coherent with the optional accents reduced.
- Repeated playback and abort restore current gameplay state with no stale camera, hidden HUD, immobilized player or surviving scene effects.

The independent reviewer should report defects with timecodes, severity, an explanation and a proposed fix. Fix broken contact, clipping, poor geography and timing mismatches before increasing decorative detail. Do not accept a self-awarded “10/10 AAA” label in place of evidence. If a defect remains, identify it directly.

### Required deliverables

For a writing-only task, return the complete shot script, event schedule, staging/anchor map, camera contracts, Figma texture manifest, Blender animation/asset plan, effects sourcing plan and review checklist. Mark creative assumptions clearly. Do not claim any tools were used to build assets or that the cutscene was playtested when only the brief exists.

For authorized implementation, deliver the Blender source and exports, editable Figma sources and texture exports, asset provenance/manifest, animation and camera data, scoped Roblox integration, backup locations and actual test evidence. Separate completed assets from placeholders. Remove abandoned test objects from the active game and leave a clear handoff for any remaining dependency.

Keep progress communication brief and meaningful. Do not repeatedly explain the plan or ask whether to continue authorized work. End with **FIXED • IMPROVED • TESTED • FOUND • NEXT**, using those labels honestly for what was actually completed.

Direct every detail toward this result: Spider-Man reads the danger, uses the city intelligently, converts webs into momentum, finishes with precise force and ends in complete control. The environment should reward close inspection, the camera should reveal the action rather than obscure it, and the final image should look like the earned conclusion of everything the viewer just watched.

## Related notes

Related: [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md), [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md), [Cinematic master prompt](Cinematic%20master%20prompt.md), [Animation quality workflow](../../02%20R6%20Animation/Production%20Guides/Animation%20quality%20workflow.md), [Video study](../../91%20Shared%20References/Reference%20Collections/Wydkendrixk%20cinematic%20reference.md), [Cutscene system](../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [VFX pipeline](../../03%20VFX/SMASH%20Production/VFX%20pipeline.md), [Blender pipeline](../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md), [Figma textures and moderation](../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md)
