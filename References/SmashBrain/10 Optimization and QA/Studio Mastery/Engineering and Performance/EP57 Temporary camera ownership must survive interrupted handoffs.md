---
title: "EP57 Temporary camera ownership must survive interrupted handoffs"
date: 2026-10-25
tags: [smashbrain, engineering, camera, session008]
review_state: primary-source-synthesis-with-isolated-witness
---

# EP57 Temporary camera ownership must survive interrupted handoffs
## Narrow primary evidence

The Camera reference says Scriptable prevents the default camera scripts from updating the camera, while CameraSubject cannot be set to nil. Workspace.CurrentCamera is the authoritative local camera reference; its documentation describes destructive consequences when replacing it with another camera in Workspace. These details make camera identity and restoration important, not merely the last saved CFrame. [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera), [CurrentCamera](https://create.roblox.com/docs/reference/engine/classes/Workspace#CurrentCamera).

## Original failure scenario

A cinematic temporarily controls the camera. A second cinematic, respawn transition or accessibility flow acquires control before the first finishes. The first completion callback restores its cached camera values. The newer sequence suddenly loses framing, and a stale subject can leave the camera tracking a destroyed character. A beautiful isolated preview does not reveal this overlap.

The current project already has approved movement, flying and UI behavior. Treat temporary cinematic control as an agreement with those owners. Do not replace the entire camera system from a research example. Inspect who currently controls CameraType, CameraSubject, CFrame, Focus and FOV, and which properties the sequence genuinely needs. A controller that changes one property should not indiscriminately restore every camera property.

## Ownership is stronger than value equality

Use an explicit activation identity and camera-generation identity through the existing control coordinator. A saved CFrame matching the present value does not prove ownership. Another controller might have moved the camera away and back, or intentionally chosen the same frame. Likewise, naming two activations identically does not make them the same lifetime.

A valid release must know whether its activation still owns the relevant state. If an external controller or a new character generation replaces the baseline, old releases must become harmless. Restoring a cached Humanoid pointer from before respawn is not equivalent to restoring the current gameplay camera. This is a design requirement, not a new Roblox ownership API.

## Actual offline handoff evidence

The new Python witness models a baseline and an ordered stack of active camera tickets. Releasing the older ticket while a newer ticket is active leaves the newer view unchanged. Releasing the newer ticket returns to the older one only if it still exists. Once both are gone, the baseline returns. A separate external-replacement operation invalidates all earlier tickets, preventing an old release or sample from altering the replacement.

The model also checks duplicate release, ticket identity despite repeated shot names, top-owner-only publication and copied state rather than shared mutable aliases. These are real executed tests of an invented synchronous registry. They do not manipulate Camera instances, prove compatibility with Roblox default scripts or establish that the current game's camera protocol is correct.

One camera test also enumerates ninety valid three-owner begin/release orderings at seven external-replacement positions. Its independent event-history oracle checks the expected visible owner after each step. The resulting 630 synthetic runs belong to one test method; they are bounded coverage, not hundreds of separate research tests or a proof of every engine schedule.

A production stack needs more than saved values. If an underlying cinematic resumes after being covered, evaluate its current intended phase or terminate it according to direction. Returning to a frozen historical pose can create a new jump even though the ownership test passes. The small witness deliberately does not animate or evaluate that resumed pose.

## Restore behavior, not an obsolete object

Prefer the existing handoff route for returning to gameplay. A temporary director may release its layer and let the baseline controller resume rather than writing a stale complete snapshot. Where explicit restoration is required, validate the current camera identity, live subject and property ownership immediately before applying it. Do not create replacement Camera objects simply to make a cleanup example convenient.

Handle cancellation, death, respawn, skip, menu interruption and natural completion as distinct causes sharing an idempotent release mechanism. A natural completion can advance a planned cinematic beat. A cancellation should not impersonate that success. Retain the project's approved camera and movement choices through all paths.

## Acceptance and Claude task prompt

Trace two overlapping sequences, out-of-order completion, external camera replacement, respawn and duplicate cleanup. Capture owner identity alongside the visible view. Verify that the older cleanup cannot override the newer owner and that return to gameplay uses the current character. Then review intended-speed footage for jumps during handoff. Report the offline ownership checks separately from actual destination playback; this research includes no new rendered or audio review.

Related: [EP58 Render-step dependencies need explicit order and bounded work](EP58%20Render-step%20dependencies%20need%20explicit%20order%20and%20bounded%20work.md), [EP60 Cleanup must continue after one disposer fails](EP60%20Cleanup%20must%20continue%20after%20one%20disposer%20fails.md), [EP18 Camera world transforms and parent motion](EP18%20Camera%20world%20transforms%20and%20parent%20motion.md), [Lifecycle and span witness guide](Tools/Lifecycle%20and%20span%20witness%20guide.md), [INDEX](INDEX.md)
