---
title: Export equipment animation with a stable joint topology
date: 2026-10-17
tags: [animation, equipment, topology, blender]
status: researched-production-guidance
implementation: false
---

# Export equipment animation with a stable joint topology

## Evidence and the question

Why does a weapon follow the hand in Blender but drift, disappear, or snap after import? The animation may be correct for a different equipment hierarchy. This study treats equipment as an explicit extension of the animation contract. No weapon, attachment, or live character was modified.

Den_S’s [Blender exporter/importer post](https://devforum.roblox.com/t/blender-rig-exporteranimation-importer/34729), created March 30, 2017 and last edited January 31, 2023, documents retained rig metadata and a plugin-specific expectation that Motor6Ds sit under their parent parts. It also distinguishes its rigid-rig workflow from skinned mesh import. These are historical tool assumptions, not universal Roblox requirements. Aeresei’s [current R6 rig guidance](https://devforum.roblox.com/t/r6-ik-fk-blender-rig-v24/3586405) requires matching exported tool and joint setup and names InternalArmature as the relevant export target. Neither tool was executed here.

The March 27, 2026 [Advancing Avatars announcement](https://devforum.roblox.com/t/action-required-advancing-avatars-on-roblox/4541689), by yungzrk, warns that newer R15 accessories and attachments can have different structural relationships. Its scope should not be projected automatically onto classic R6 equipment. Inspect the actual destination hierarchy instead of copying a universal “hand path” from a tutorial.

## Describe the equipment chain

Proposed production contract: identify the body anchor, the animated equipment joint, the visible mesh or parts, and every secondary articulated component. Give each a stable semantic role. For a sword, the grip reference may be fixed while the blade is rigid. For a folding device, a separate joint may animate a panel. For a firearm, visual recoil of the entire object differs from an independently animated slide. The hierarchy should express the intended motion clearly.

Record rest offsets and their coordinate frames. A grip transform relative to the rigid R6 arm is not a world-space hand location. A prop authored at the world origin can still import incorrectly if its local pivot or parent basis differs. Use an asymmetric prop orientation witness, such as an obvious forward and top direction, to detect axis mistakes that a symmetrical cylinder would conceal.

Freeze the topology for a given animation revision. If the equipment rig changes after export, increment the compatibility version and rerun the sentinel. Do not reuse an old animation under a different hierarchy merely because part names still resemble the originals. Record whether the changed item affects only appearance or also joint pivots, scale, hierarchy, and animated channel names.

## Treat handoffs as continuity problems

A hand-to-hand transfer requires agreement between the outgoing and incoming reference frames at the transfer moment. It is not enough to switch the parent and hope the world pose remains unchanged. In an isolated experiment, compute or preserve the prop’s world pose at the handoff, express it in the new parent frame, and compare the next evaluated sample. This is a proposed method, not tested Roblox code.

For classic R6, avoid pretending that a rigid arm has a wrist that can absorb a bad offset. The arm and torso performance must stage the grip convincingly. A transfer can use a readable silhouette, a brief supported overlap, and an intentional release. If the pose cannot show both hands near the object without severe intersection, redesign the staging rather than inventing invisible articulation.

Decide whether the transfer belongs in a single stable exported equipment chain or in runtime attachment logic. The first can simplify playback but may require careful authoring; the second may accommodate gameplay equipment but adds lifecycle and replication responsibilities. Compare those tradeoffs for the specific move. Do not combine both methods accidentally, because two systems can move the prop simultaneously.

## Test equip, interruption, and replacement

The equipment contract must survive more than the happy-path animation. Test equipping while idle, beginning an attack, interrupting before a transfer, interrupting after a transfer, unequipping during recovery, and respawning while the old action is active. Record the expected prop owner in each state. A late animation callback must not attach an old weapon to a new character generation.

Keep cosmetic equipment motion separate from gameplay authority. A visual blade passing through a target does not establish a hit, and a cinematic grip does not authorize dragging another player. Preserve the existing hit validation and the G-only restriction on opponent control denial. If the move needs a paired interaction, its permission and spatial solve must be reviewed separately from the weapon’s export quality.

Check effects anchored to equipment after the body and prop motion are stable. An aura or trail can make a small pivot error appear much larger. Confirm that the attachment follows the intended blade edge, muzzle, or emitter point through the entire action, including mirrored orientation and end-of-action cleanup. Do not “repair” a drifting weapon by moving its VFX anchor in the opposite direction.

## Claude production directive and acceptance

Claude should provide a topology receipt with the source rig version, equipment version, anchor role, rest offset convention, exported channels, and runtime owner. Negative prompt: do not replace a tool’s joints during playback without a documented continuity and replication policy; do not assume a plugin-specific hierarchy is an engine-wide rule; do not claim an imported animation reconstructs its Blender control rig.

Acceptance requires continuous prop contact where intended, a deliberate visible release where intended, and correct cleanup across the interruption cases. Compare the body-only clip with the equipped clip to reveal whether equipment integration changed the underlying performance. Preserve the editable source and record unresolved hierarchy mismatches. The result of this note is a practical review protocol; no live equip flow, transfer, or imported prop animation has been certified.

## Related

- [Authoring versus export skeleton](05%20Separate%20Blender%20control%20rigs%20from%20the%20exported%20R6%20skeleton.md)
- [Compatibility audit](01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md)
- [Interruption ownership](12%20Test%20interruptions%20as%20animation%20state%20transitions.md)
- [Prop handoff continuity](../../Development%20Studies/Animation%20and%20rigging/Prop%20release%20and%20handoff%20without%20a%20jump.md)
- [Two-actor contact](../../Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)
- [R6 effect attachment clocks](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/06%20Synchronize%20R6%20attachment%20effects%20across%20animation%20and%20preview%20clocks.md)
