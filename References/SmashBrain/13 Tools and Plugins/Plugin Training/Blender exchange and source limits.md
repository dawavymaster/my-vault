---
title: "Blender exchange and source limits"
tags: [plugins, eclipse, vfx-forge, production]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Blender exchange and source limits

Related: [Plugin training](INDEX.md) · [Studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)


## Why keep the bridge

Eclipse is now the selected animation editor. Use Blender exchange where it adds a concrete benefit, such as an existing authored rig/action or a deliberate camera workflow. Do not make every simple Eclipse edit detour through Blender, and do not silently replace the existing Blender integration. The optional Eclipse Blender companion is a separate tool with its own installation, connection and version requirements.

Static review of creator commit **7a55be9f5cd29d6279c1fd65e05ae5777ee18c41** found add-on metadata version **1.5.15**, minimum Blender **4.2**, and operators for server startup, sending animation, rig import and camera-rig creation. Its transport binds localhost port 49186, uses a connection token, rejects browser-origin requests and validates request sizes. Those observations describe this source revision only. No server was started, token retrieved or add-on installed. [Creator initialization source](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/__init__.py), [transport source](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/transport.py).

## Transform and timing findings

The conversion code applies an axis matrix and a separate translation unit factor. Camera conversion rejects non-perspective projection and nonzero lens shift, and checks vertical FOV bounds. The receiver converts source frames through source FPS and Blender's fps/fps_base. Its take writer handles quaternion sign continuity and uses the preceding Euler representation when converting rotations. These are narrow code observations, not a tested promise of parity. [Transforms](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/transforms.py), [receiver](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/receiver.py).

## Proposed round-trip witness

Use one R6 rig, one held foot, one torso turn crossing a rotation boundary, one prop grip and one simple perspective camera. Pick a known world displacement and three timestamped poses. Export or send through the supported route, then compare those same poses after returning. Record dimensions and orientation explicitly; a visually similar close-up can hide a tenfold scale error.

Compare support-point drift, root displacement, hand-to-prop offset, total duration, strike timestamp, camera framing and FOV. Test loop boundaries separately from non-looping action endings. If one stage changes the action, retain both files and fix that stage before sending a larger scene. Avoid stacking manual 90-degree rotations or scale factors on top of a bridge that already converts axes/units.

The receiver code contains multiple paths; reading one continuity safeguard does not prove all paths preserve a deliberate multi-turn spin. Test the actual path used. A successful transfer also does not prove target-game playback has no competing root or camera writer.

The Eclipse Video repository is another companion, for reference preview, not the animation bridge. No new companion installation is included in this task. Keep the [plugin identity record](Plugin%20identity%20and%20version%20evidence.md) and the future round-trip results separate so a source update does not silently become an installed-version claim.
