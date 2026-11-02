---
title: "Forge installed-runtime compatibility"
tags: [plugins, eclipse, vfx-forge, production]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Forge installed-runtime compatibility

Related: [Plugin training](INDEX.md) · [Studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)


## Read-only evidence from the actual place

Inspection on October 17, 2026 targeted **Smash Universe, place 123183928199368**. The place contains `ReplicatedStorage.EmitModule` with 24,583 source bytes and SHA-256 **69bd08865a37f25b106a5556b6ed5b150fa284c4268afa33b334e63b050cd507** over the returned UTF-8 source. The module was read, never required, initialized, emitted or replaced. Studio reconnected during inspection; the second instance had the same place identity and the source was read again. A fresh check remains necessary before implementation because the user can edit the place independently.

The inspected top-level source declares init, deinit and emit. Its returned emission table contains `Finished = Promise.all(rootPromises)` and no Clear field. A Trail dispatch branch exists even though the effect folder has no dedicated trail ModuleScript. This is evidence against inferring capability solely from child script names.

The existing initialization path was found in `StarterPlayer.StarterPlayerScripts.VFXClient181`, calling `ReplicatedStorage.SpiderCombat.VFX181.UseForge()`. That function requires EmitModule and attempts initialization. Its existence does not prove it succeeded during a particular play session. Reuse the established owner after inspecting its current behavior rather than adding an unrelated second bootstrap.

## Do not mix contracts

| Temptation | What the evidence allows |
|---|---|
| Call env.Clear because latest public types show it | Not supported by the inspected local return table; verify or design scoped cleanup separately |
| Assume enable/disable/resize/retime exist locally because upstream has them | Inspect the exact loaded module's exports first |
| Call deinit when one cinematic is skipped | It is a whole-system operation, not established per-cutscene cleanup |
| Treat Finished as all visuals gone | Observe actual residue/lifetime and scheduled work; a promise label is not sufficient |
| Replace EmitModule with GitHub main automatically | No migration was authorized or tested |
| Require a module merely to inspect its API | Read source first; require can run initialization side effects |

The public runtime's pinned 2.4.0 declarations advertise additional methods and Clear. Its `fullEmit(scale, depth, ...)` path still fails to forward/use scale when calling effects.emit; that earlier static discrepancy was reconfirmed at the same pinned commit. This observation applies to that public source path, not automatically to the different live module, which has a legacyScale route. Neither scaling behavior was executed. [Pinned public declarations](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/index.d.ts), [pinned dispatch](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/init.luau).

## Scoped lifecycle design

For an authorized integration, define task-owned effect containers, pending callbacks, actor bindings and camera contributions. On interruption, prevent later cues from starting, end ongoing emission using a verified mechanism, let intentional residue finish where appropriate, and remove only owned objects. If the current runtime cannot provide the necessary cancellation contract, document the gap and implement/test a narrow adapter or request a migration decision; do not pretend that destroying one visible parent cancels every scheduled callback or pooled effect.

Test a normal finish, cancel before contact, cancel during emission, cancel during residue, immediate replay, overlapping actors and a missing target. Observe runtime errors and surviving objects after enough time for documented lifetimes. Keep gameplay decisions server-authoritative. Visual emit success never proves a hit, damage or permission to deny control.

The local editor package hash is **6787e3db20e6acd64447b1ac0566b9f3592dd5ea489f98348c34d5b7f2d2ba17**. This matches the older vault fingerprint, but active editor version remains unknown. The public docs' general initialization example is background guidance, not a replacement for SMASH's current startup path. [Usage guide](https://docs.zilibobi.dev/vfx-forge/module/usage/), [earlier source audit](../Cinematic%20Atlas/Authoring%20tools/Forge%20runtime%20contracts%20and%20the%20scale%20overload%20discrepancy.md).
