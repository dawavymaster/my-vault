---
title: Animation principles and Blender quality
tags: [research, animation, blender, cinematography, roblox, quality-expansion]
date: 2026-10-14
---

Related: [Reference index](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/Reference%20index.md)

This guide turns the R026–R050 studies into an animation practice for SMASH Universe. It is a research and authoring guide, not a record of changes to the game. No animation, rig, published asset, camera system, or combat behavior was changed while producing it. The reference reviews used timestamped still samples. They establish visible poses, composition, surfaces, and selected interfaces; they do not establish uninterrupted motion quality, exact acceleration, lip synchronization, or the creators' complete production process.

The practical target is movement with clear intention, convincing contact, controlled rhythm, and recognizable personality. Smooth interpolation is only one ingredient. A perfectly smooth hand can miss a weapon. A seamless transition can erase a strong attack pose. An attractive close-up can conceal foot sliding that becomes obvious in play. Quality comes from making these requirements agree, then testing the result in its actual viewing and control conditions.

## Establish what the performance must communicate

Write the action as a physical sentence before opening curves: the character notices a threat, shifts support, commits to a strike, meets resistance, and recovers attention. Identify which part is a gameplay obligation and which part is expressive freedom. The hit must occur where the combat design expects it; the eyebrow, shoulder attitude, cape response, and camera distance may have room for interpretation. This distinction helps an animator improve a performance without accidentally changing the game's responsiveness.

Keep a compact reference board with one entry for body mechanics, one for personality, one for camera composition, and one for material behavior. Do not request that every reference solve everything. [R043 Charge](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R043%20Charge%20mechanical%20contact%20and%20restrained%20acting.md) helps with an old man's careful grip and mechanical contact. [R027 Sukuna](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R027%20Sukuna%20showcase%20and%20graphic%20staging.md) helps with graphic contrast and silhouette. Mixing their surface treatments indiscriminately would create a confused style; borrowing their distinct lessons can create a coherent shot.

For each shot, record the subject, objective, support contacts, important prop, screen direction, strongest pose, expected emotional change, and exit condition. This is more actionable than adjectives such as cinematic or AAA. Keep the first version short enough to evaluate. A character can communicate formidable power through a small controlled preparation followed by a decisive result; constant large gestures can weaken that impression.

## 1. Squash and stretch: show force without losing identity

Squash and stretch describe changes of shape that help communicate force, flexibility, and speed. Their useful range depends on the character and rig. A soft creature can visibly compress; a rigid armored hero may communicate compression through bent support joints, a lowered torso, and a packed silhouette. Scaling an entire rigid body downward is not an equivalent solution. It can shrink the weapon, move planted feet, or make the character seem to change species.

Begin with a landing exercise. Make a neutral upright pose, a compressed support pose, and a recovered pose. Ask where the load passes into the ground. For a flexible rig, distribute compression through ankles, knees, pelvis, and torso. For an R6-style rigid-limb character, work within the available joints and silhouette; do not imply that elbow and knee bending exists unless the rig actually provides it. A compact pose can still feel compressed without rubber deformation.

Then exaggerate the shape once and reduce it until the character remains recognizable. Compare the silhouette at gameplay size, not only in a close-up. [R047 Caminandes](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R047%20Caminandes%20expressive%20eyes%20and%20physical%20aftermath.md) provides a useful visible contrast between alert posture and sprawled aftermath. It does not prove a numerical volume-preservation method. The exercise should preserve the intended perceived mass while making the force legible.

## 2. Anticipation: prepare attention as well as movement

Anticipation can prepare the body, the audience, or both. A fist retracting prepares a punch mechanically. An eye shift toward a doorway prepares the audience for an arrival. A sudden stillness can make the following movement more noticeable. Choose the preparation according to the action rather than applying a large backward motion to every ability.

Build three versions of the same short strike. In the first, the body winds up broadly. In the second, only the shoulder and support foot prepare. In the third, the character looks toward the target and commits almost immediately. Keep the impact position constant so the comparison isolates the anticipation. Evaluate which version best matches the character's experience and the move's gameplay role. A confident expert may reveal less effort than a novice using the same force.

Preparation must not become an unwanted input delay. The visual can begin immediately on input while the motion develops toward its defined gameplay event. If a move needs a telegraph for opponents, preserve that purpose explicitly. Do not shorten the tell merely to make a preview look faster. [R036 Riot](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R036%20Riot%20character%20animation%20and%20readable%20intention.md) is a useful study for the relationship between pose, identity, and readability at gameplay scale; our timing choices still need direct playtesting.

## 3. Staging: make the important relationship obvious

Staging coordinates pose, camera, lighting, environment, and timing so the viewer understands the intended event. A detailed background is successful when it strengthens that event. If a bright sign intersects the striking hand or a skyline swallows the cape silhouette, more environmental work may actually reduce clarity.

Start with a flat-value image of the shot. Separate the attacker, target, contact area, and supporting environment into a few readable groups. Place a prop so its orientation is visible; a sword aimed directly into the lens may look like a short handle unless another view establishes its length. Preserve useful negative space between arms and torso. Do not force every pose into a symmetrical presentation merely because the character is centered.

Practice with Batman on a rooftop. First establish the height through near stonework, a lower street plane, and distant buildings. Then allow the cape to occupy one clear region of sky. His gaze should relate to a specific area below. The camera can slowly reveal that relationship instead of orbiting without purpose. [R029 Batman](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R029%20Batman%20super%20and%20mechanical%20choreography.md) supplies a separate lesson about readable vehicle and fighter routes. The rooftop idea is an original adaptation, not an event claimed from that sampled super-move clip.

## 4. Straight ahead and pose to pose: choose the useful planning method

Pose-to-pose planning establishes decisive states before filling the route between them. It is useful when contacts, composition, and gameplay timing must be reliable. Straight-ahead exploration develops a passage progressively and can reveal lively secondary motion or surprising transitions. They are compatible working methods, not rival styles that require choosing one forever.

For a two-person throw, first lock the approach, secure grip, transfer of support, release, and landing poses. These are structural commitments. Explore cloth, fingers, and small recoil more freely after the physical relationship works. Starting the entire throw as a spontaneous sequence can make it hard to fit the final landing into the allotted space. Planning every cape fold before the throw is stable wastes work for the opposite reason.

Use stepped blocking to review intention without being distracted by interpolation. A stepped preview is a diagnostic representation, not evidence that the final animation should snap. When a reviewer says a pose is unclear, fix the pose before smoothing the interval around it. [R046 Hero](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R046%20Hero%20drawn%20poses%20and%20dimensional%20staging.md) is valuable for strong drawn body arrangements; translate the support logic and readable contour into the available rig rather than tracing incompatible anatomy.

## 5. Follow through and overlapping action: distribute the response

When the main body changes direction, attached or flexible parts can respond at different times and with different amplitudes. The result should reveal material and attachment, not make every component wobble independently. A heavy shoulder plate, a loose cape, a ponytail, and a tight belt should not share the same response curve.

Animate a stop with the root and support feet first. Decide how the pelvis and chest settle. Then add the cape's continuation according to its attachment points and available space. The head may stabilize toward a target while the torso finishes turning; alternatively, a stunned character may lose that control. These choices communicate behavior as much as physics.

Review the moment at which each secondary element reverses. Repeated identical reversals create a mechanical wave. Excessive delayed motion can also make a responsive character look drunk or detached from its own body. Use a temporary solid color on each secondary part to expose intersections and attachment drift. [R035 Dikko](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R035%20Dikko%20walk%20cycle%20and%20body%20coordination.md) contains sampled views of a coordinated body and later hair work, but the note does not claim measured phase offsets. Determine the offsets in the actual authored sequence and verify them at playback speed.

## 6. Slow in and slow out: shape changes of speed deliberately

Easing describes how movement approaches and leaves important states. It is not a command to soften every event. A planted foot should not drift because a convenient automatic curve eases it through the support interval. A punch should not spend equal time approaching the target and recovering simply because its keys were evenly arranged.

Use a simple reach toward a cup. The hand can travel decisively through empty space, slow as it approaches the handle, settle into contact, then accelerate with the cup. That sequence has different requirements at each stage. If the cup starts moving before the grip is established, the problem is not solved by making the entire reach slower.

Inspect the evaluated pose as well as the graph. Blender's documented F-curve handle behaviors include automatic smoothing and clamped handles that limit overshoot; these controls affect interpolation, not artistic correctness. The reviewed manual page is versioned 5.4, so confirm corresponding controls in the installed version before giving operational instructions. [Blender F-Curve properties](https://docs.blender.org/manual/en/5.4/editors/graph_editor/fcurves/properties.html). [R050 Snow](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R050%20Snow%20acting%20workflow%20and%20hand%20contact.md) gives useful sampled hand/table relationships for designing a reach test. It does not establish the timing of that tutorial's finished action.

## 7. Arcs: examine the path that matters

Many body parts trace curved routes because they rotate through linked joints, but an attractive arc is not automatically the correct path. A foot's airborne recovery can curve while its support contact remains stable relative to the ground. A sword hand and sword tip trace different paths. Checking only the wrist can miss a blade that clips the head or passes through the victim before the intended contact.

For a melee study, inspect three landmarks: the support foot, the hand holding the weapon, and the weapon's striking tip. Plot their positions over the relevant interval or inspect regularly spaced ghost poses. Use the same time spacing for every sample so the display can reveal changes in travel distance. Do not call a hand-drawn guide line a measured motion path.

The path should serve the action's geometry. A short thrust may need a direct route; a broad cut may need a clear swing around the body. [R034 Pierrick](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R034%20Pierrick%20motion%20paths%20and%20weapon%20arcs.md) shows a visible motion-path interface and sword poses, making it a useful diagnostic reference. The original exercise is to deliberately create one bad wrist path and one bad tip path, identify their different symptoms, and repair each without changing the impact location.

## 8. Secondary action: support the main idea

Secondary action is an additional behavior that enriches the primary action without competing with it. A hero can tighten a grip while delivering a warning, glance toward an ally while walking, or protect an injured side while standing. This differs from passive follow through: the extra behavior can express a deliberate thought.


Give a character one simple main task: inspect a damaged device. Create three emotional versions using the same device position. A patient engineer steadies the object before looking closer. An impatient fighter taps it and shifts weight. A worried companion looks away toward danger before returning attention to it. Keep the hand contact consistent across versions, so personality does not excuse physical inconsistency.

Watch the composition for competition. A busy hand flourish may steal attention from a facial reaction that should carry the scene. Secondary action can be very small or temporarily absent. [R042 Sprite Fright](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R042%20Sprite%20Fright%20facial%20acting%20and%20grip%20clarity.md) is useful for relating face, hands, and props in selected poses. Use it to ask whether the secondary behavior clarifies the character's state, not to assume that every visible detail needs an independently animated channel in Roblox.

## 9. Timing: decide what deserves time

Timing determines how much screen time an action and its phases receive. Spacing determines how positions change within that time. Keeping these concepts separate makes feedback more precise. A reviewer may want a longer recognition beat while keeping the actual strike equally fast. Stretching the entire clip would alter both and may weaken the impact.

Record timings in seconds and in the authoring timeline's frame rate. A downloaded video's reported stream rate is not necessarily the scene's animation rate. R032 visibly includes a 24 fps Blender scene inside a 30 fps recording. Do not use the recording's frames as a substitute for the scene timeline without checking the relationship. Slow-motion playback is useful for diagnosing contact, but the emotional and gameplay judgment must also happen at intended speed.

Build a three-part test: recognition, commitment, recovery. Change one duration at a time while keeping the same pose endpoints. Ask what the change implies about mass, confidence, surprise, or fatigue. The owner's preference for quick strike passages is a creative preference, not a universal measured rule. A heavy ultimate can use a brief stillness and a fast release without turning every section into prolonged slow motion.

## 10. Exaggeration: strengthen the intended idea selectively

Exaggeration means pushing the important characteristic until it reads clearly. It does not require maximizing every property. A powerful character may be more impressive when the opponent and environment react dramatically while the attacker barely moves. A frightened character may need a stronger retreat of the torso but not a larger mouth, larger camera shake, and brighter VFX simultaneously.

Choose one attribute to exaggerate in a test: the distance between preparation and impact poses, the contrast between stillness and speed, the height difference between hero and environment, or the difference between confident and defeated posture. Keep the remaining variables stable. This reveals whether the exaggeration improves meaning or merely adds noise.

For Flash, a stable view of Earth with a readable route can exaggerate scale more clearly than a chaotic camera that hides the planet. [R030 Flash](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R030%20Flash%20super%20and%20planetary%20scale.md) provides sampled planetary imagery, but it does not prove an exact number of laps. A new cutscene should make its intended multiple circuits visibly countable through progression and trail behavior rather than depending on a narration claim. The exaggeration remains a cinematic proposal, not a physics simulation or a verified feat from the sampled source.

## 11. Solid drawing: maintain believable form and support

In a 3D workflow, solid drawing remains useful as thinking about volume, perspective, balance, and structural clarity. Software can render a volumetric object that still has a weak pose. Two limbs can overlap confusingly, a torso can seem detached from its hips, or the apparent weight can fall outside any plausible support without an intentional falling action.

Review a pose from the intended camera and from a diagnostic side or overhead view. The intended view establishes communication; the diagnostic view reveals hidden spatial errors. Do not force a pose to look equally attractive from every angle if it is specifically staged, but avoid using the camera to conceal errors that will be exposed during gameplay or transition.

Modeling and rigging matter here. A shoulder needs enough deformation control to preserve its designed mass across required poses. More polygons alone do not guarantee that. Test extreme but relevant poses early: overhead reach, cross-body grip, deep support bend, and the largest planned facial expression. [R048 Charge making of](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R048%20Charge%20making%20of%20and%20surface%20hierarchy.md) distinguishes visible sculpt detail from unknown production topology. A rendered wrinkle is not proof that the underlying mesh will deform well in the game.

## 12. Appeal: create a clear, specific character

Appeal is the quality that makes a design or performance engaging and readable. It applies to intimidating villains, exhausted survivors, comic creatures, and heroic figures. A character does not need to be cute or conventionally attractive. It needs a coherent selection of shapes, attitudes, and behaviors that the audience can understand and remember.

Use three silhouettes to define the character's range: neutral attention, committed action, and recovery. Keep something consistent across them, such as a low center of gravity, a proud chest, compact gestures, or a habit of leading with the head. Then vary the pose enough that the emotional states remain distinct. A single impressive hero pose reused for every event can flatten personality.

[R044 Wing It](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R044%20Wing%20It%20graphic%20appeal%20and%20prop%20acting.md) offers visibly clear shape relationships and expressive prop use despite the reviewed copy being only 854×480. Its readability is a useful reminder that resolution is not the same as appeal. [R037 Alan Becker](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R037%20Alan%20Becker%20principles%20as%20visual%20experiments.md) collects inspected examples across the principles, with explicit limits on what the still samples establish. The original exercises here apply those broad principles to this project's decisions rather than transcribing the tutorial.

## Build a model that can perform its assigned shots

Start with the required camera distances and actions. A distant crowd character and a face occupying half the frame need different investments. A prop that must be gripped needs correct handle clearance, usable contact surfaces, and an intelligible pivot before it needs scratches. Place a proxy hand beside the prop while blocking its dimensions. This catches scale problems earlier than detailed shading.

Separate shape review from surface review. Use a plain material and broad lighting to inspect silhouette, curvature, and major planes. Then inspect the textured asset under the intended lighting. Tiny bevels and roughness variation can help a mechanical object catch light, but should not dissolve its larger shape into visual noise. Keep intentional hard edges; smooth shading is not a reason to round every designed corner.

Inspect the actual mesh when judging topology. Rendered images cannot establish edge loops, manifoldness, hidden intersections, or deformation behavior. Test the model on its intended rig and look at silhouette, volume, texture stretch, and contact under motion. A clean neutral pose is necessary but insufficient. A face can look excellent at rest and collapse around the mouth when speaking or grimacing.

Blender Studio's modeling guide connects production topology, deformation tests, UV planning, prop scale, and downstream handoff. It is marked as a work in progress and should be treated as a production reference, not a universal game specification. [Blender Studio modeling guide](https://studio.blender.org/tools/artist-guide/asset-creation/modeling). Our game-specific acceptance test adds the runtime camera, target rig, memory budget, and actual material system. A film's sculpt density or texture organization is not automatically appropriate for a Roblox asset.

## Rig contracts before a full animation pass

Write a short contract for the rig: skeleton identity, rest pose, root, unit convention, axes, supported joints, available facial controls, prop attachment points, and the intended export route. Distinguish animator controls from deformation bones and from the runtime hierarchy. A beautiful Blender control rig is useful only if its evaluated result reaches the runtime correctly.

Create a small transfer test before a long cutscene. Include an asymmetric pose, a root turn, a hand carrying a simple prop, and one extreme required limb pose. Asymmetry exposes mirrored axes or swapped sides better than a neutral T-pose. Inspect the imported result against the same known pose. Compare orientation, proportions, origin, support contact, and prop placement; do not accept a test merely because something moves.

The project's documented Blender-to-map convention is a project contract, not a universal FBX setting. A mesh export recipe does not automatically solve armature export, animation baking, or camera transfer. [R038 CGDive](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R038%20CGDive%20rig%20export%20contracts.md) demonstrates why different runtime requirements must be separated. The source's visible checklist is not a substitute for testing this exact skeleton and importer.

The Blender 5.0 FBX documentation states that constraint results can be exported as keyframe animation while the constraint definitions themselves are not preserved. This supports checking the evaluated motion, not expecting the engine to reconstruct the Blender control rig. [Blender FBX documentation, version 5.0](https://docs.blender.org/manual/en/5.0/addons/import_export/scene_fbx.html). Verify exporter options against the installed version and the chosen target. Preserve an editable source copy before any bake or destructive cleanup.

## Blocking, splining, and polish as distinct decisions

Block body mechanics and camera together, using simple environment forms. Establish floor height, interaction distances, character scale, and obstacle clearance. Lock essential contacts before spending effort on fingers or particles. For paired combat, maintain a shared staging origin and review both characters in the same scene. Independently attractive attacker and victim animations can fail when combined if their reach or timing disagrees.

During blocking, judge silhouette, balance, screen direction, and story. During splining, judge how those poses connect: route, acceleration, overlap, drift, and unwanted intermediate shapes. During polish, refine gaze, small grips, secondary motion, and material responses. These stages can overlap, but their priorities should remain distinct. Adding more keys is not inherently polish; sometimes removing conflicting keys restores a clearer motion.

Check contact intervals in world space. A planted foot can have changing local values because the body moves above it. Conversely, a locally constant foot can slide across the world if the root translates incorrectly. Evaluate the final combined transforms. [R032 foot contact](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R032%20Joey%20Carlino%20foot%20contact%20study.md) and [R035 walk coordination](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R035%20Dikko%20walk%20cycle%20and%20body%20coordination.md) should be studied together: fixing a foot in isolation can create a strained pelvis or unnatural support transfer.

Batch walk, run, sprint, starts, stops, and turns as a locomotion family. Compare their body attitudes and stride relationships before testing blends. Avoid solving each clip with a radically different root convention. For jumping, distinguish launch, ascent, apex, descent, contact, and recovery while preserving the controller's intended momentum. The animation should communicate the trajectory that gameplay produces, or the two systems must be deliberately coordinated.

## Camera movement with a clear reason

Choose camera movement from the information the shot must reveal. A lateral track can preserve geography. A push can strengthen attention. A low viewpoint can give an object scale. An orbit can expose the relationship between a subject and its surroundings. None is inherently more cinematic than a stable composition. [R045 Coffee Run](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R045%20Coffee%20Run%20lateral%20staging%20and%20environmental%20rhythm.md) is particularly useful for considering lateral staging and environmental rhythm.

For a Mawarikomi-inspired shot, move around a subject while maintaining a purposeful framing relationship. The technique is not restricted to a complete 360-degree revolution; the creator's camera explanation includes movement around the subject in different orientations. [Inoue Jet camera reference](https://www.inouejet.com/camera/). In a Flash proposal, a partial move can reveal his coiled running pose, the enemy's sightline, and the direction of departure before the planetary sequence. Label that as authored design, not a technique verified from sparse source frames.

Plan the camera path against geometry and the character's strongest poses. Leave clearance for cape, weapon, and VFX. Test the beginning and end of a cut, not just its central beauty frame. Preserve screen direction unless the change is intentionally re-established. Roblox field of view is an angle; a lens stated in millimeters needs a defined sensor model before it can be converted meaningfully. Use framing targets and test views rather than pretending those values are interchangeable.

## Runtime animation and gameplay verification

Read the current implementation before changing the animation architecture. Existing notes and tutorials may describe a different rig or a historical API. The current Roblox documentation describes the Animation Graph Editor, including parameter/state replication and different behavior under Automatic and Server authority. The selected mode is tied to authority state when the generated Animate script is created. This is an available workflow to evaluate, not permission to migrate a working game. [Animation Graph Editor](https://create.roblox.com/docs/animation/graph-editor).

Check the installed Studio version and feature availability, then evaluate native graph blending against a small copy of the existing baseline before designing a custom motion-selection system. The existence of a graph editor does not mean this game already uses it, and a blend graph is not automatically a Motion Matching implementation. Preserve the project's local transform and rig contracts during evaluation. Roblox's separate server-authority architecture includes prediction, rollback, and resimulation; enabling it is a broader integration decision than changing animation blending or assigning physics ownership. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

For conventional animation replication, the documented distinction is player-character animations started by their owning client versus non-player animation started on the server; the Animator must originate on the server for replication. [Roblox Animator reference](https://create.roblox.com/docs/reference/engine/classes/Animator). Keep this separate from physics ownership and from adopting the server-authority architecture. A network symptom should be diagnosed before assuming that new keyframes will fix it.

Animation markers are useful for aligning footsteps, local effects, and other presentation events. Roblox documents marker callbacks through AnimationTrack. [Animation events](https://create.roblox.com/docs/animation). A local visual callback does not become trustworthy evidence that combat damage occurred. Keep authoritative combat validation in the intended gameplay system. Also verify marker transfer explicitly; do not assume that arbitrary Blender timeline markers become Roblox animation markers through an export.

IK can help hands reach targets or feet adapt to surfaces, but it requires a suitable chain and target configuration. It cannot create missing anatomical joints. [Roblox inverse kinematics](https://create.roblox.com/docs/animation/inverse-kinematics). Evaluate reach limits, pole direction, blending weight, and moving targets. A solver that fixes a hand at rest can produce a wrist flip during a turn; test the full interaction and transition rather than one frame.

Test in actual gameplay with the intended camera, input, speed, and network arrangement. Review straight travel, diagonal changes, rapid reversal, stopping, slopes, stairs, jump-to-run transitions, attacks during movement, knockdown recovery, and interruptions. Use two clients when judging how remote players move. Record what was actually tested and the observed condition. A local editor preview cannot establish remote replication smoothness.

For cutscenes, test interruption and return as part of the animation. Death, respawn, target removal, skipped playback, and a second camera owner can expose lifecycle bugs. A cutscene should release only the state it owns; blindly restoring an old camera snapshot can overwrite a newer system's legitimate state. Use an explicit ownership approach appropriate to the existing code, then verify it in play. Research notes do not authorize changes to controls or camera behavior.

## Efficient review and a concrete acceptance package

Give subagents separate questions rather than overlapping broad instructions. One reviewer can inspect contact and rig limits, another shot readability and environment, and another runtime lifecycle and replication assumptions. They should share the same versioned preview and report evidence with timestamps or reproducible conditions. A claim such as the wrist intersects the handle during the turn is useful when the reviewed interval is identified. A claim that everything looks AAA is not an acceptance test.

Keep three review outputs: a clean playback at intended speed, a diagnostic view with relevant paths or contacts, and a short record of environment and version. For a contact problem, a few targeted frames are more useful than dozens of arbitrary screenshots. For timing, stills are insufficient: inspect continuous playback and state that it was reviewed. The research library deliberately records its sampled-still limits so future reviewers know what remains to test.

Accept a batch when its important contacts hold, its silhouettes and intent read at gameplay scale, its transitions preserve the intended momentum, and its interruption behavior returns control correctly. Measure performance under the same representative conditions used for the baseline, with the actual profiling tools available in the project. Do not invent frame-time savings from a cleaner-looking clip. Record remaining constraints plainly, including rig limitations, missing source assets, unreviewed motion, and unavailable target-device testing.

Keep the final report compact: what was fixed, what improved, what was tested, what was found, and what should happen next. The detailed evidence belongs in the associated study, asset record, or test note. The goal is to spend effort improving the performance and proving its behavior, while leaving enough precise context that the next person can continue without repeating the entire investigation.
