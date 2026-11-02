---
title: "Eclipse cameras layers and export"
tags: [plugins, eclipse, vfx-forge, production]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Eclipse cameras layers and export

Related: [Plugin training](INDEX.md) · [Studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)


## Separate shot design from editor controls

Use Eclipse to author the shot, but decide why the camera moves before adjusting it. Write the action focus, screen direction, foreground/background relationship and return-to-gameplay condition. Protect the hero's face, the target and the contact point during important beats. A dramatic orbit that hides all three is weaker than a simple readable angle. Match reference intent rather than copying every camera movement.

The creator tutorial has chapters for camera control, dynamic parenting, layers, pivot editing and animation events; sampled views are indexed in the [reference study](Reference%20study%20and%20source%20ledger.md). These establish tool orientation. They do not establish every export behavior, runtime camera API or compatibility with Forge.

## Layer responsibility

Use one base layer for the body action, then add narrowly scoped secondary adjustments. Give each layer a written purpose and inspect it in isolation. Secondary head or hand motion must not alter the support arrangement accidentally. If muting one polish layer fixes the feet, diagnose its affected channels before blending it back. Keep the final flattened/baked result available for comparison because runtime support for editor layers is an export question, not an assumption.

For a prop transfer, record which actor/hand owns the prop and when that ownership changes. Test attachment, release and pickup separately. A dynamic parent can help author the intended relationship; it does not automatically create a correct networked weapon-grip or projectile system. Similarly, changing an editor pivot may alter the motion path or source rig expectations. Use a disposable witness and compare the export before changing a hero rig that already has working assets.

## Three export contracts

1. **Editable source:** the Eclipse project retains authoring intent and can be reopened with the expected rig.
2. **Animation output:** skeletal motion preserves names, timing, rest pose, looping and intended root behavior. Publishing ownership/permissions are checked when publishing is actually authorized.
3. **Cinematic runtime output:** cameras, event timings, props, VFX and UI must have a verified playback contract. The listing's Module Exporter feature is not a documented constructor or a guarantee of turnkey integration with SMASH's existing director.

Before adapting a module export, inspect an actual small export from the installed version. Record fields, units, object bindings, callbacks, cleanup and dependencies. Do not invent `Eclipse.play`, `LoadCutscene` or another plausible method. Keep authored frame times alongside derived seconds, and confirm whether the first frame is zero or one. Compare a held pose and a sharp contact at two distant timestamps to detect accumulating drift.

## Camera ownership and exit

Choose one runtime camera owner. Compose base shot, optional shake and player accessibility adjustments through that owner. Do not let an Eclipse export, Forge shake and the existing director independently overwrite camera CFrame. Define exit paths for normal finish, skip, death, respawn, replacement, missing target and playback error. Restore the appropriate current camera state, not a stale pointer captured before a character replacement.

Eclipse's advertised physics/ragdoll authoring features remain presentation tools. They do not override the latest dated owner combat exceptions or authorize physics changes to another player. Correction2026-10-26: the older blanket G-only shorthand is superseded; consult [current owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md) before applying control-denial rules. The production fixture must prove the camera releases cleanly and the player returns to approved locomotion/UI. No export or camera runtime was created or executed during this research pass.
