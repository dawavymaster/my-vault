---
title: "EP60 Cleanup must continue after one disposer fails"
date: 2026-10-25
tags: [smashbrain, engineering, cleanup, session008]
review_state: primary-source-synthesis-with-isolated-witness
---

# EP60 Cleanup must continue after one disposer fails
## Primary API boundary

Instance.Destroy disconnects connections on the destroyed object and destroys its children; the instance cannot be reused afterwards. RBXScriptConnection provides an explicit Disconnect operation. task.cancel prevents future thread resumption, but its documented limitations mean it is not a general-purpose reversal of already performed actions. [Instance.Destroy](https://create.roblox.com/docs/reference/engine/classes/Instance#Destroy), [Connection](https://create.roblox.com/docs/reference/engine/datatypes/RBXScriptConnection), [task library](https://create.roblox.com/docs/reference/engine/libraries/task).

## Original production failure

An activation owns a camera layer, a render callback, two sounds, a pooled effect and a pending preparation task. Its cleanup function executes a list of releases. The first release throws because an object or API state changed. The rest never run. The visible scene looks mostly finished, but the camera binding and sound remain active.

Another implementation catches the exception and prints cleanup complete. That is also misleading: continuing cleanup is useful, but a failed resource release still needs an explicit unresolved record. Closed intent and fully reclaimed resources are different outcomes.

## Original cleanup contract

Invalidate the activation before attempting resource disposal, so callbacks cannot publish new work during teardown. Take ownership of the pending cleanup list and clear it from the active scope before running callbacks. This makes repeated close harmless and limits re-entrant cleanup from executing the same release twice.

Attempt each owned synchronous disposer independently, recording its label and failure. Reverse acquisition order is a useful default when later resources depend on earlier ones, but it is not an excuse to ignore explicit dependency requirements. If one resource requires an asynchronous shutdown, represent its completion separately instead of pretending a returned coroutine handle means it finished.

The current project already has lifecycle helpers and effect APIs. Apply this contract by inspecting their actual behavior, not by installing a replacement cleanup library or assuming every Destroy method has identical semantics.

## Executed witness and negative control

The new Python Scope fixture verifies that invalidation occurs before reverse-order disposal, one throwing disposer does not skip remaining resources, and repeated close does not run disposers twice. A resource arriving after closure is disposed immediately rather than adopted by an inactive owner. Re-entrant adoption during teardown follows the same rule.

A pooled-slot test captures an old lease in cleanup, releases that lease, reacquires the slot and then runs the old cleanup. The new generation remains owned. This adds executable evidence to the earlier pooled-lifetime discussion without claiming a real ParticleEmitter pool was exercised.

A separate negative case deliberately makes a disposer fail while its resource remains allocated. The scope becomes inactive and records an error, but the test confirms that the resource is still present. Thus success of the close control flow is not proof of complete reclamation. All callbacks in this witness are synchronous invented Python functions.

## Late preparation and task cancellation

Cancelling a waiter does not necessarily cancel shared preparation, undo an external operation, or reclaim a resource that finishes later. The resource producer and consumer need an adoption boundary: if the consumer is still valid, ownership transfers; otherwise the produced resource follows its declared release policy.

Do not destroy shared cached content simply because one cancelled consumer no longer needs it. Distinguish shared data, shared in-flight work and activation-specific presentation objects. A late result can be useful to another consumer while forbidden from reviving the cancelled activation.

Keep task handles only where they represent a specific owned lifetime. A task cancellation attempt must not replace idempotent finalization. If cancellation itself fails or races with completion, the activation-validity check still needs to protect publication.

## Acceptance and Claude task prompt

Inventory the resources owned by one cutscene activation and name each release operation. Inject one failure at each cleanup position. Require remaining independent releases to be attempted, stale leases to leave newer owners alone, and unresolved failures to remain visible in the result. Test late preparation and duplicate close. Report active intent, attempted cleanup and confirmed reclamation separately. Do not call these offline fixtures a memory benchmark or production leak fix.

Related: [EP59 Deferred callbacks can survive visual destruction](EP59%20Deferred%20callbacks%20can%20survive%20visual%20destruction.md), [EP57 Temporary camera ownership must survive interrupted handoffs](EP57%20Temporary%20camera%20ownership%20must%20survive%20interrupted%20handoffs.md), [EP08 Pooled effects and delayed expiry races](EP08%20Pooled%20effects%20and%20delayed%20expiry%20races.md), [Lifecycle and span witness guide](Tools/Lifecycle%20and%20span%20witness%20guide.md), [INDEX](INDEX.md)
