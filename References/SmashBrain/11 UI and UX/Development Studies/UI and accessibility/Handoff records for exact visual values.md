---
title: "Handoff records for exact visual values"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Handoff records for exact visual values

A handoff should make an approved design reproducible without asking an implementer to infer hidden values from a screenshot. For SMASH, record the source frame, component variant, dimensions, text rules, gradients, slants, strokes, soft shadows and exported art references. Separate those design facts from implementation choices that require testing.

Use component properties to identify what may change: hero name, ownership label, rarity, price or preview. Keep the approved Theme089/Inked Steel surfaces fixed unless the design explicitly specifies another state. Include normal, focused, unavailable, loading and long-text examples so the handoff covers behavior as well as appearance.

Failure cases include a developer approximating a gold gradient, reintroducing a hard offset shadow, or scaling one child independently until the reference composition drifts. Another is handing over only the ideal owned-item screen, leaving purchase and error states to improvisation.

Validate the proposed handoff with a reconstruction review: can a second person identify every value needed for one component and every allowed variation? Later compare runtime screenshots at matched viewport sizes with the approved frame. Document differences caused by font rendering or platform behavior rather than silently calling them exact. This research creates requirements for future Figma-first work; it does not change the approved canvas or claim an existing screen already matches it.

Research basis: [Figma — Explore component properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties) — component properties expose controlled text, visibility and instance choices; [Figma — Create and use variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants) — variants organize different component states. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [UI direction - Inked Steel](../../SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md) — approved chrome, material and soft-shadow reference.

Related: [UI and accessibility index](INDEX.md), [Theme089 states before new visual surfaces](Theme089%20states%20before%20new%20visual%20surfaces.md), [Responsive layout with an approved baseline](Responsive%20layout%20with%20an%20approved%20baseline.md), [Loading and stale data as explicit states](Loading%20and%20stale%20data%20as%20explicit%20states.md)
