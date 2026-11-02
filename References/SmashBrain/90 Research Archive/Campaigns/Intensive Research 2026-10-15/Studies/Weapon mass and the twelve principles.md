---
title: "Weapon mass and the twelve principles"
tags: [research, animation, vfx]
date: 2026-10-15
---

# Weapon mass and the twelve principles

Related: [Research index](../INDEX.md) · [Sword arc study](Sword%20arcs%20and%20compact%20attack%20readability.md) · [Weapon constraint prompt](../Prompts/Weapon%20rigs%20and%20constrained%20animation%20review.md)

## Reference and scope

[Weapon Animations Practice — Roblox Animation Showcase](https://www.youtube.com/watch?v=soA4M7Xx4LA), uploaded by joggor, identifies itself as a compilation of practice animations. The images carry the JOGGORNATOR watermark. [Local video](../Media/Tutorials/soA4M7Xx4LA.mp4) · [Overview](../Evidence/soA4M7Xx4LA-s5-overview-sheet.jpg) · [Hammer samples](../Evidence/soA4M7Xx4LA-s5-target-sheet.jpg).

Sixteen overview samples cover the 40.70-second local file. Sixteen additional samples cover 28.50–35.00 seconds, predominantly the hammer section, with the first still retaining the preceding spear section. Labels visible across the compilation identify gauntlets, axe, knife/dagger, inverted spear of heaven, hammer and masamune. Those are labels in the footage, not independently verified licensed assets or proof of a particular character's identity. The visible rigs are largely simple block figures. No live game, editable source rig or continuous motion/audio review was available in this pass.

## Observed contrast between weapons

The gauntlet samples show broad mechanical hand shapes extending the forearms. The axe section includes a second figure and a sample in which that figure is on the ground. The knife/dagger section has a low forward-reaching pose with a much smaller blade. The hammer section gives the clearest close comparison: a very large pale head sits at the end of a long shaft; the wielder alternates between upright support, overhead positioning, low sweeps and a forward-folded posture. At 33.267 and 33.700 seconds, the body is raised above the floor while the long shaft slopes toward the hammer head near the ground. At 34.133 seconds, the body is low beside the upright head. These sampled relationships provide an unusual demonstration of the prop acting as a temporary support or pivot.

The correct conclusion is limited: the silhouette and body-to-prop relationship change substantially. We cannot infer the exact applied forces, number of keyframes or how the rig was constrained. A posed airborne frame does not prove that the landing is free of sliding. The footage also shows reactions and displacements that may violate SMASH's current G-only control rule if copied literally. The research transfers animation ideas, not control permissions.

## Twelve principles as practical review questions

The following is an original application of the familiar twelve-principle animation framework to these weapon studies. It does not claim that the creator consciously used every principle or that every point is visible in a still. Each question is intended to direct later Blender and gameplay review.

**Squash and stretch:** On a blocky game rig, weight can be communicated through pose compression, joint flexion and silhouette changes without distorting the approved character proportions. For a hammer preparation, compress the stance and fold the torso enough to make the upcoming extension legible. Avoid stretching the shaft or changing the hand-to-handle distance unless the art direction specifically calls for a stylized deformation. The object should retain a recognizable construction even when the pose is exaggerated.

**Anticipation:** Make the preparation disclose the intended action. A hammer pulled behind the shoulder suggests a different threat than a knife held close to the ribs. The preparation must fit the approved startup duration; adding a long theatrical windup is a gameplay change if it delays a responsive move. Work within the available time by improving pose separation and directional contrast before lengthening the action.

**Staging:** The largest weapon face should not cover the head and both hands at every important moment. Choose a gameplay-readable silhouette. The sampled hammer's pale shape is conspicuous against the gray-blue floor, but an actual arena may have bright buildings or other powers behind it. Check silhouettes over representative map backgrounds and with an opponent beside the wielder. A clean editor floor is a diagnostic aid, not a complete staging test.

**Straight-ahead action and pose-to-pose:** Establish a small set of purposeful poses first: ready, preparation, strongest action silhouette, follow-through and recovery. Then use exploratory motion for smaller secondary elements where variation helps. A key on every frame is not inherently more polished. Dense keys can make later timing repairs expensive, especially when a hand attachment or root policy changes. Retain an editable structure until the action's trajectory and contacts are approved.

**Follow-through and overlapping action:** The weapon, torso and free arm should not all stop at the same instant. The body's recovery can absorb the motion after the main strike. However, the secondary hand must continue to respect the grip if the weapon is held with two hands. Distinguish deliberate overlap from a loose or broken constraint. A forearm crossing through the shaft is not desirable follow-through, regardless of how fluid the surrounding curves appear.

**Slow-in and slow-out:** Judge spacing according to the action's purpose. A heavy object can accelerate decisively after preparation and settle through several readable changes after the main effort. Uniform easing on every channel can make it feel submerged in syrup. Equally, an abrupt flat stop can erase weight. The reference's changing hammer/body arrangements suggest where to inspect acceleration, but exact speed curves require closer motion review or source data.

**Arcs:** Track the head of the hammer, both hands and the pelvis separately. They need compatible paths rather than identical ones. The long shaft magnifies small rotational errors into large movements at its head. A pleasing wrist curve can still send the head through the ground between clean endpoint poses. Evaluate intermediate frames and transitions, not only the five strongest poses chosen for a presentation board.

**Secondary action:** A glance, shoulder adjustment or grip readjustment can express confidence or effort. It should support the main strike. A repeated head flourish before every ordinary attack may distract the player and obscure the threat. For a cinematic, secondary action can be more visible because the framing is controlled. For repeated combat, choose a restrained action whose meaning survives a distant view.

**Timing:** Treat startup, active interval and recovery as a contract with gameplay. The visual impact should be aligned to the existing approved damage event, not an arbitrary moment that looks dramatic in Blender. If a timing defect is discovered, report it explicitly before changing combat behavior. During this research no timing values were altered, and no apparent knockdown from the video is authorized for a non-G move.

**Exaggeration:** Enlarge the clarity of the motion, not every channel indiscriminately. A more distinct shoulder turn or clearer opposite lean may communicate a heavy weapon better than doubling travel distance. Excessive root movement can break reach, collision and responsiveness. Use exaggeration to strengthen the intention while preserving the character's approved capabilities and rig limits.

**Solid drawing, translated to solid posing:** Check balance, volume and spatial relationships in three dimensions. The hammer head should have a consistent size, the hands should meet the handle, and the torso should retain believable mass. A pose that works from the showcase camera can fail from behind because the arm intersects the chest. For an arena fighter, around-the-body review is mandatory; a single hero angle cannot certify the animation.

**Appeal:** Make the motion express the fighter's identity. A trained swordsman, an improvising brawler and a superhuman who treats a huge hammer as light should not share the same effort pattern. Appeal does not always mean realistic exertion. It means a clear, coherent character choice. Decide that choice before polishing tiny curves, or the team may spend hours improving an animation that communicates the wrong personality.

## Blender workflow for a long weapon

Begin with the approved rig and a simple proxy matching the final weapon's dimensions and grip locations. Confirm the shaft's forward axis and the intended dominant hand. Establish a single understandable ownership hierarchy for the prop. Add the supporting hand relationship only after the main path is stable. In a two-hand section, inspect whether both grips remain plausible during torso rotation. If a grip must release, animate that release as a visible action instead of allowing the hand to slide unnoticed along the handle.

The pole-supported pose in the hammer sequence invites a useful experiment: block the ground-contact position first, then pose the body around it. This is a proposed authoring approach, not a claim about the creator's workflow. Verify that a tip contact really stays in one place over the intended interval. If the head rolls or pivots, show that behavior deliberately. Never compensate for a moving contact by shifting the camera until the error becomes invisible.

Bake or export only after the final target pipeline is understood. An attractive Blender constraint setup may not survive export as a runtime constraint. Inspect the resulting imported motion and confirm that the weapon still follows its intended path. The export result, not the source viewport, is the relevant artifact for Roblox. Preserve editable sources and document which curves, attachment offsets or constraints changed during an approved future task.

## Gameplay validation and useful next footage

Test animation with the actual movement controller and the actual weapon instance. Verify a miss, a hit, a wall-adjacent strike, movement immediately after recovery and repeated activation. Observe what happens when another allowed action interrupts the sequence. The user explicitly wants responsive controls and preserved momentum; a visually weighty hammer should not become an excuse to lock inputs outside the approved move contract. Approved locomotion and UI remain unchanged.

The next useful evidence is a continuous view of the hammer sequence at normal speed, followed by selected frame advances around takeoff, prop contact and landing. A second camera angle would resolve whether the apparent support pose is spatially consistent. A source-rig demonstration would reveal constraint ownership. Until those exist, this is a strong silhouette and weapon-personality reference, with contact accuracy and runtime behavior still unverified.

<!-- knowledge:concepts -->
## Knowledge connections

Focused production notes derived from this research; the evidence scope above remains unchanged.

- [Support contacts and root motion](../../../../14%20Studio%20Production/Knowledge/Concepts/Support%20contacts%20and%20root%20motion.md) — Why does a polished pose still look as if it floats?
- [Hand and weapon ownership](../../../../14%20Studio%20Production/Knowledge/Concepts/Hand%20and%20weapon%20ownership.md) — Which object drives the weapon at every beat?
- [Anticipation within responsive combat](../../../../14%20Studio%20Production/Knowledge/Concepts/Anticipation%20within%20responsive%20combat.md) — How can an attack feel immediate and still show preparation?
- [Weapon arcs and motion spacing](../../../../14%20Studio%20Production/Knowledge/Concepts/Weapon%20arcs%20and%20motion%20spacing.md) — Why does a smooth curve still produce a weak strike?
- [Shot purpose and spatial continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Shot%20purpose%20and%20spatial%20continuity.md) — What new information does this camera move reveal?
- [Silhouette detail and viewing distance](../../../../14%20Studio%20Production/Knowledge/Concepts/Silhouette%20detail%20and%20viewing%20distance.md) — Which model details survive the camera that players actually use?
- [Export contracts and round trip checks](../../../../14%20Studio%20Production/Knowledge/Concepts/Export%20contracts%20and%20round%20trip%20checks.md) — Which source assumptions survive into the game?
- [Character identity and version boundaries](../../../../14%20Studio%20Production/Knowledge/Concepts/Character%20identity%20and%20version%20boundaries.md) — Which version of the character is this move meant to express?
- [Signature motion and power shape](../../../../14%20Studio%20Production/Knowledge/Concepts/Signature%20motion%20and%20power%20shape.md) — What makes this action recognizable before the name appears?
- [Evidence levels for reference studies](../../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md) — What can this source actually support?
<!-- /knowledge:concepts -->
