---
title: Trace Forge particle clocks before changing the animation
tags: [forge, vfx, particles, source-review, timing]
date: 2026-10-25
---
# Trace Forge particle clocks before changing the animation

## Scope of the source review

This study reads the public Forge runtime at commit f3faf4f42ce4e87d9748c3ac4763e2cc039a0512. It does not establish that the installed plugin uses this revision. No module was executed. The [particle function](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/effects/particle.luau), [dispatch](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/emitters.luau), [timer](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/mod/tween.luau) and selected [utility functions](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/mod/utility.luau) were inspected together.

The particle path reads EmitDelay, EmitCount and EmitDuration. It waits for the delay, optionally enables duration emission, configures time-scale behavior and also calls Emit(count). After a positive duration it disables the emitted object. Thus, burst count and duration are not simply mutually exclusive labels in this inspected function. The public [particle documentation source](https://github.com/zilibobi/vfx-forge/blob/main/src/content/effects/particle.mdx) lists these controls and time-scale curves; that page is not an installed-version receipt.

## Reference object and emitted object can differ

The dispatch path passes the same object twice for an emitter already in Workspace. For an emitter outside Workspace, it clones the emitter and its supported ancestry, then passes the original as ref and the clone as obj. This distinction matters when reading later expressions. The time-scale assignment targets obj, while the inspected final timer counter refers to ref.TimeScale.

That is a static code observation, not a confirmed bug. Behavior depends on configuration, shared state, the rest of the scheduler and the actual revision. A useful investigation would compare the Workspace and cloned paths with the same authored effect while recording both objects' values. Do not rewrite the runtime or accuse the installed plugin based only on this note.

## Cancellation needs the complete path

The particle function registers a cancellation callback that disables duration emission when applicable and clears particles. The selected utility code shows that createEmitPromise invokes registered cancellation callbacks before its scope cleanup when its promise is cancelled. The timer connects a render-step callback, yields, and resumes when its counter/awaited-tween conditions finish. These paths were read, not executed in a fake environment or the engine.

A future test should distinguish cancellation before emission delay, during active emission, during a slow-motion tail and after natural completion. Record whether the object is a clone, whether emission remains enabled, whether particles remain visible and whether connections and temporary ancestry are released. A clean-looking frame after cancellation does not prove cleanup, and a retained source template is not automatically a leak.

## Do not repair a clock error with pose changes

If a hit feels late, first align the authored contact marker with the actual emission request and configured delay. Then inspect the flipbook's lifetime-based phase and any time-scale curve. A correct shoulder key can appear wrong when the effect's strongest shape arrives later. Moving the key to compensate may then break the pose when the effect is disabled or configured differently.

Keep a short trace for one activation: source object, emitted object, delay, count, duration, starting and ending time scale, cancellation request and observed completion. Use one known configuration before adding randomizers. The randomizer source uses a shared generator and deferred restoration when configured to reset; that observation does not imply that a replay seed is exposed by the plugin. Reproducibility must be established by the actual workflow.

## Claude investigation prompt

Compare the installed revision and available controls with this pinned public path. Reproduce one timing mismatch in an isolated authorized test. Trace the source and emitted objects separately. Change one setting and preserve the camera and animation. Report whether the evidence supports an authoring configuration issue, a runtime behavior difference or an unresolved hypothesis. Do not claim the current game is fixed from static source inspection.

Related: [OneShot timing](27%20OneShot%20flipbooks%20couple%20shape%20timing%20to%20lifetime.md), [Earlier Forge trace](23%20Forge%20beam%20follow-through%20-%20parents%20constants%20and%20cached%20values.md), [Motion ownership](30%20Particle%20motion%20ownership%20must%20survive%20a%20turn%20and%20a%20cut.md).
