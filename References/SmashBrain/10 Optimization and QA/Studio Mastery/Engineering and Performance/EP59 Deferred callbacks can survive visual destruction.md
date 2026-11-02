---
title: "EP59 Deferred callbacks can survive visual destruction"
date: 2026-10-25
tags: [smashbrain, engineering, events, session008]
review_state: primary-source-synthesis-with-isolated-witness
---

# EP59 Deferred callbacks can survive visual destruction
## Narrow source anchor

Roblox's deferred-event documentation distinguishes explicit connection disconnection, which drops pending handler invocations, from disconnection caused by destroying an Instance, which can leave already pending handlers to run. Instance.Destroying also changes timing with SignalBehavior; a script listening to its own destruction can miss its callback under deferred behavior. [Deferred events](https://create.roblox.com/docs/scripting/events/deferred), [Instance.Destroying](https://create.roblox.com/docs/reference/engine/classes/Instance#Destroying).

## Original failure scenario

A cutscene effect listens for a readiness or marker event. The event is queued, then the effect's visible object is destroyed during skip. Later, the queued callback creates a replacement flare, plays an impact or advances the cinematic. The developer sees that the object was destroyed and assumes the activation ended. The callback still carries enough references and intent to produce a new side effect.

This differs from a simply forgotten connection. Even correct destruction of the event source is not a universal guarantee that every already scheduled consequence disappears. Trace when the event was emitted, when its handler was resumed, when activation validity ended and when the handler attempted to act. Those are separate moments.

## Invalidate intent before disposing presentation

Give the activation a state that can be checked at the point a callback would publish an effect. Close that state before destroying visuals or releasing pooled resources. A callback that resumes after closure should recognize that its intent is no longer valid, even if its referenced object still exists.

Use explicit connection handles for owned subscriptions and disconnect them through the existing lifecycle owner. Do not assume that destroying a child visual disconnects subscriptions owned by a long-lived service or manager. A callback attached to RunService or another persistent source has a different source lifetime from the object it updates.

## Actual bounded witness

The new offline DeferredSignal model isolates the documented pending-event distinction. A queued callback disappears when its specific connection is explicitly disconnected. In a negative control, destroying the source leaves the previously queued callback to run. A guard based on an already closed activation blocks that callback's side effect. Disconnecting one listener preserves another listener's queued invocation.

These four executed tests are a small logical witness, not a full implementation of Roblox's event scheduler. The model does not reproduce all resumption points, script destruction, re-entrancy limits or ordering between engine systems. It demonstrates why disposal and intent validity require separate assertions.

A test that only checks whether the visual object exists would pass the negative control and miss the problem. The acceptance trace must inspect attempted side effects after cancellation, not merely resource counts at the moment cleanup starts.

## Place finalization where it can run

A cleanup owner should outlive the resources it manages long enough to finish its responsibilities. Do not make an object's only release path depend on a callback in a script that is itself being destroyed. The precise deployed architecture matters: an external controller can observe the activation state and release its subscriptions without relying on self-destruction behavior.

Likewise, Parent becoming nil is not always destruction. Streaming, pooling and editor actions can change ancestry for other reasons. Use the actual lifecycle contract to decide whether a departure means suspension, cancellation or permanent disposal. Do not turn a generic ancestry event into a global delete policy.

## Failure evidence and acceptance

Rehearse event queued before skip, event queued before destruction, explicit disconnect, repeated cancellation and source replacement. Confirm no old activation can publish after invalidation. Confirm a new activation is still allowed to run, since a broad global cancelled flag can incorrectly suppress all later effects.

Record connection owner, activation generation and handler decision. Avoid logging every property change in production merely to discover one race; use a bounded capture with a reproducible trigger. This session did not change SignalBehavior or inspect live connections.

## Claude task prompt

For one effect's marker/readiness callback, draw the emit, queue, invalidate, disconnect, destroy and resume timeline. Identify which operation actually prevents which consequence. Add an activation-validity check at the existing publication boundary in a proposed design, then specify a queued-before-cancel reproduction. Keep the model result separate from the still-required engine test.

Related: [EP58 Render-step dependencies need explicit order and bounded work](EP58%20Render-step%20dependencies%20need%20explicit%20order%20and%20bounded%20work.md), [EP60 Cleanup must continue after one disposer fails](EP60%20Cleanup%20must%20continue%20after%20one%20disposer%20fails.md), [EP17 Effect completion is not successful completion](EP17%20Effect%20completion%20is%20not%20successful%20completion.md), [Lifecycle and span witness guide](Tools/Lifecycle%20and%20span%20witness%20guide.md), [INDEX](INDEX.md)
