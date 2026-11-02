---
title: "Protect combat space while replacing blockout with finished art"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Protect combat space while replacing blockout with finished art

## Primary anchor

Riot environment artist Lydia Zanotti describes building art over an established greybox, checking collision and character visibility during production, and controlling detail around important combat views. The article was read in full as text. Its Unreal-specific optimization explanation is not adopted as a Roblox implementation recipe. [Primary production account](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/).

## Original production problem

A blockout can pass its encounter test and then quietly become a different map during art production. A doorway acquires a projecting frame, a balcony gains plants, and a decorative beam divides an already narrow view. Each change looks small in isolation. Together they can remove the approach, target visibility or camera clearance that justified the layout.

Create a combat-space preservation sheet before the art replacement. It should name the relevant passage, surface, silhouette backdrop and camera sweep, along with the behavior that depends on them. Record the current asset revision and approved movement assumptions. The sheet is not a universal clearance standard: dimensions must come from the actual game and intended action, not a number copied from a different shooter.

Separate three envelopes. The **movement envelope** describes where the avatar and permitted action travel. The **visibility envelope** describes which opponent and environmental cues must remain visible from a selected viewpoint. The **camera envelope** describes the positions the actual camera may occupy or sweep through. An object can respect one while breaking another. A thin non-colliding plant may leave movement intact yet conceal a contact pose.

## A replacement experiment

Choose one hypothetical courtyard passage rather than an entire city. Capture the accepted blockout from entry, middle and exit views, and record the intended approach and retreat. Add the planned facade, trim and foreground dressing in a separate candidate. Compare both at the same view and lighting conditions first; later review the intended dramatic lighting. A beauty camera that never passes the corner cannot validate this replacement.

Use a change ledger with four columns: new visible mass, collision implication, visibility implication and camera implication. Mark each as unchanged, deliberately changed or unresolved. “Decorative” is not an exemption. If a column is unresolved, choose the smallest check that can settle it. A static image may show an occluded silhouette but cannot establish collision behavior or continuous camera recovery.

For SMASH, include approved ground locomotion, existing fliers and a representative rigid R6 attack pose. Do not make the camera or movement more forgiving merely to preserve a troublesome prop. That would turn an art revision into a gameplay change. If the owner genuinely wants a different space, surface the tradeoff and treat it as a new layout decision rather than silently passing the old gate.

## Worked revision options

Suppose a hanging sign occupies the opponent's upper-body backdrop at a common corner. Compare moving it above the relevant action view, simplifying its value pattern, and moving it to a noncombat approach. The aim is to preserve the location's identity while protecting the information needed at that corner. Removing every memorable feature is not the only remedy.

Next inspect a column base whose bevel projects into a retreat line. Ask whether the visible shape accurately signals the collision boundary and whether the intended move actually reaches it. Keep authoring geometry, collision proxy and delivered behavior separately identified. A successful Blender preview does not prove the imported asset has the same bounds or material response.

For an FPS adaptation, prioritize sightline and cover-boundary meaning. For a melee arena, also preserve full-body action silhouettes, contact areas and turning space. For an exploration scene, a foreground branch may be acceptable composition until it obscures an interaction cue. The review follows the local decision, not a blanket rule that all details belong at one height.

## Failure signatures and acceptance

- **Blockout inheritance is assumed:** the art version is approved without comparing the changed masses. Review the replacement ledger.
- **Collision-only approval:** movement works but the opponent disappears into decoration. Inspect the visibility envelope.
- **Aerial beauty approval:** the map looks coherent from above while normal play views fail. Use actual camera positions.
- **Art fixes by movement edits:** accepted locomotion is changed to accommodate decoration. Reopen scope instead.

Pass the authored comparison only for the views and conditions inspected. Delivered collision, camera and device performance remain separate checks. This study performed no art replacement or gameplay run.

**Claude prompt:** “List the movement, visibility and camera promises inherited from the accepted blockout. For each new art mass, identify which promise it might change. Compare matching views, preserve approved movement and return one bounded repair to the first demonstrated conflict.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Realism as a consistent promise rather than a texture count](05%20Realism%20as%20a%20consistent%20promise%20rather%20than%20a%20texture%20count.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md), [Evaluate arena routes as opportunities with costs](13%20Evaluate%20arena%20routes%20as%20opportunities%20with%20costs.md), [Synchronize weapon readiness with animation and sensory feedback](16%20Synchronize%20weapon%20readiness%20with%20animation%20and%20sensory%20feedback.md), [Treat moving doors and changing routes as encounter state](32%20Treat%20moving%20doors%20and%20changing%20routes%20as%20encounter%20state.md), [Couple powerful positions to contestable encounter objectives](36%20Couple%20powerful%20positions%20to%20contestable%20encounter%20objectives.md)
