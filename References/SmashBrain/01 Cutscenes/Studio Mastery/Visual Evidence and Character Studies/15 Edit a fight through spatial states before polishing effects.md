---
title: Edit a fight through spatial states before polishing effects
tags: [cutscene, editing, VFX, production, prompt]
date: 2026-10-25
---
# Edit a fight through spatial states before polishing effects

## Primary anchor

In the [Shang-Chi editors' interview](https://blog.frame.io/2021/09/15/art-of-the-cut-shang-chi-legend-ten-rings/), Nat Sanders describes shortening the bus fight while retaining coherent movement between its locations. The editors also discuss coordinating timing changes with VFX and the incomplete clarity available in previs. The interview body was read, including the action-editing and VFX-handoff sections. This note's state ledger, example and evaluation procedure are original proposals, not a reconstruction of their production documents or an executed Roblox scene.

## The missing unit between a pose and a full sequence

A list of attractive shots is insufficient to direct a fight. The author also needs to track where the actors are, what routes remain available, what the environment permits, and what the audience knows. Call this a spatial state. A state can change because an actor crosses a threshold, an obstacle falls, a route becomes unsafe, or the audience finally sees a previously hidden location. Those changes connect individual shots into an intelligible sequence.

Suppose a cutscene begins in a narrow passage, moves onto a balcony, then ends on a lower platform. Three impressive compositions can depict those places, but the edit still fails if the viewer never learns how the hero reached the balcony or which direction the lower platform lies. A flash can conceal a transition, but concealment is not explanation. Decide whether the move is a deliberate reveal, a readable traverse, a teleport with an established rule, or simply missing coverage.

Write the state before and after each important beat. The actor names and positions alone are not enough: include their intention and the route they believe they can use. A villain stepping into a doorway changes the hero's choices even if neither character travels far. A camera revealing a second exit changes the audience's expectations even before an actor takes it. This creates useful action without requiring every beat to be a larger explosion.

## Original 46-second planning exercise

The following schedule is an unimplemented direction exercise for approved rigid R6 performers. It is not a proposed live ability duration or permission to deny control for 46 seconds. Use it for a standalone cinematic test, with the actual interaction contract decided separately.

| Time | New information | Required visible evidence | Next state |
| --- | --- | --- | --- |
| 0–6 s | A protected object must cross a narrow passage | Object, carrier, exit and opposing silhouette in one readable arrangement | The route is known but contested |
| 6–13 s | The first direct approach is blocked | A clear approach, obstruction and recovery; no unexplained position jump | The carrier needs another route |
| 13–21 s | A higher side route is available | A motivated look or body orientation followed by a view that establishes its relation to the passage | The audience can anticipate the traverse |
| 21–30 s | Taking the route exposes the carrier | Full-body travel and a threatening response with consistent screen direction | The object and carrier occupy a new exposed location |
| 30–39 s | A deliberate action creates a safe opening | Readable commitment, consequence and the new gap; effects do not hide the opening | Escape becomes possible |
| 39–46 s | The objective has actually changed hands or reached safety | Object location, changed actor relationship and a settled final composition | The scene has a concrete result |

These times are placeholders for an original exercise. They do not come from source-video measurements. Their purpose is to distribute setup, complication and consequence rather than fill 46 seconds with repeated attacks. Each interval must earn its duration through readable information or performance. A quiet hold may be justified by a decision; an empty pause with no change in intention is not automatically cinematic patience.

## How to shorten without breaking the route

Try reducing the exercise to 36 seconds. First remove repeated information, such as a second shot that reintroduces an already clear exit. Then consider whether a reaction can overlap the tail of an action rather than requiring an isolated insert. Preserve the minimum evidence that establishes the side route and the final object state. If a cut removes that evidence, the time saving has created a comprehension defect.

Record the consequences of each change. Moving the start of a leap may require a different camera transition, adjusted actor attention, a later effect origin and changed audio placement. The editorial decision is not complete merely because the camera track is shorter. A scene with independently shifted tracks can produce an effect before its cause or a landing sound before the body arrives. This is a handoff problem as much as an artistic one.

## VFX turnover packet

Before detailed effects work, provide the current shot boundaries, actor/world transforms at the event, the action's phase label and the visual job of each effect. Separate origin, travel, contact and aftermath. State whether an effect must remain readable from the main shot only or from alternate views too. Preserve nonmesh spatial energy and atmosphere under the current rules; physical scene objects have a different modeling scope.

Keep an explicit revision list when timing changes. “Make it punchier” is not enough information for the next author. Say which event moved, by how much, which contact remains fixed, and which downstream items must be reviewed. If the installed Eclipse or Forge pipeline cannot represent the desired revision reliably, record the limitation and keep the authored source and exported artifact distinguishable. This note has not verified those tool behaviors.

## Review and Claude prompt

Give a reviewer only the candidate preview and ask it to draw the route and describe the object's final location. Compare the answer with the intended states. If it invents a teleport or misses the objective change, revise the necessary coverage. Do not reveal the intended answer first and then accept a reviewer that merely repeats it.

Prompt: Direct this scene as a sequence of spatial and intention changes. For every shot, state what becomes newly clear and what the viewer must remember. Produce a blocking pass before effects. Perform a shorter edit that preserves the route and objective, and list every animation, camera, VFX and audio dependency affected by the retime. Save both variants and explain their tradeoff using observed comprehension, not adjective scores. Keep all tests and playback states honest.

Related: [Visual index](INDEX.md), [Shang-Chi contact study](14%20Shang-Chi%20-%20contact%20aftermath%20and%20the%20witness%20reaction.md), [Cinematics](../Cinematics%20and%20R6%20Combat/INDEX.md), [Engineering](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/INDEX.md)
