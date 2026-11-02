---
title: Forge completion is not a trail visibility receipt
tags: [forge, source-review, trails, evidence, lifecycle]
date: 2026-10-26
---
# Forge completion is not a trail visibility receipt

## What the public branch establishes

At public Forge revision f3faf4f42ce4e87d9748c3ac4763e2cc039a0512, the inspected trail handler in emitters.luau sets obj.Enabled to true. The dispatcher calls that handler for a Trail. Unlike several other handlers in that file, this function has no scope argument, wait, clear call or registered cancellation callback in its own body. [Pinned file](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/emitters.luau).

The selected service code constructs Finished from promises and Clear from cancellation calls. The utility wrapper invokes the handler, cleans its scope and resolves. Its cancellation path invokes registered callbacks and cleanup. These selected branches were read together, not executed. [Service](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/services/effects.luau), [utility](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/mod/utility.luau).

## Narrow conclusion

A completed wrapper call is not, by itself, evidence that the visible trail has finished aging. The small handler's own work can finish while its enabled effect remains visually relevant. That statement concerns the inspected path. It is not a complete audit of the plugin, a confirmed leak report or proof of the installed revision's behavior.

Other ownership may exist around the selected object. A parent may be destroyed, an authored property track may turn the trail off, or a separate controller may manage its lifetime. Before changing code, identify which of those mechanisms actually applies. An assistant should not invent an EmitDuration contract for Trail merely because particles have similarly named controls.

## Original investigation packet

Prepare a minimal future destination test with one named trail and two endpoint attachments. Record the exact installed/runtime revision, initial Enabled state, segment lifetime, parent ownership and emission call. Observe the point at which the call reports completion and separately observe when the trail stops producing segments and disappears. These are three events, not one boolean success.

Repeat with explicit cancellation before movement, during movement and after the call has completed. Then repeat with a trail inside an owned temporary model. The comparison helps distinguish direct object lifetime from container lifetime. If the outcomes differ, report the difference rather than merging it into a vague claim that cancellation sometimes works.

A source-backed question is more useful than an invented diagnosis: which code path disables this specific trail, which path clears its old segments, and which owner prevents an old callback from touching a later activation? Link those answers to code and runtime evidence when the test is authorized.

## Authoring implication

In a cutscene phase sheet, record the trail's visual ending explicitly even when Forge handles creation. The director needs to know whether the ribbon persists through a camera cut, obscures the recovery or disappears during a reveal. A tool-level completion signal may help orchestration, but it should not substitute for visible acceptance.

Treat the effect's parent and endpoints as part of the authored artifact. Moving only one endpoint, reusing an attachment on another actor, or destroying a parent early can change the visible result without touching the trail's texture. Diagnose those relationships before treating the problem as a color or particle-count issue.

## Limits and provenance

The initially guessed src/effects/trail.luau path returned404; the pinned repository tree led to the actual handler in emitters.luau. That correction is retained in discovery.json. No module was run, no plugin was installed and no live game was edited. The source read supplies a testable question, while installed behavior remains an open verification task.

Related: [Trail API contract](51%20A%20trail%20needs%20stop%20clear%20and%20reuse%20rules.md), [Existing particle clock trace](29%20Trace%20Forge%20particle%20clocks%20before%20changing%20the%20animation.md), [Review prompt](57%20Claude%20packet%20for%20R6%20motion%20effects%20and%20optimization.md).
