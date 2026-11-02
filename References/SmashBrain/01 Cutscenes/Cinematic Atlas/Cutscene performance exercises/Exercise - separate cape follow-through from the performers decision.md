---
title: "Exercise - separate cape follow-through from the performers decision"
tags: [research, cinematography, animation, exercise, ai]
date: 2026-10-16
evidence: original-production-exercise
implementation_tested: false
---

# Exercise - separate cape follow-through from the performers decision

## The question to solve

Secondary movement should support a decisive pose without making the performer look indecisive. A cape, coat or long construct tail can continue moving after the torso stops. The problem is whether that continuation makes the final silhouette stronger or destroys it. This exercise is useful for Batman-like cape staging and for non-cloth appendages; it does not assume that the same physical model suits both.

## Build the comparison

Block a turn into a stable final pose. Use a plain cape silhouette with only enough controls to express root direction, middle curvature and tip lag. Initially key the cape rather than relying on an uncontrolled simulation. Save the body action as a fixed baseline. Give the cape one delayed response, one overshoot and one settlement. The exact timing is an authored choice to be tested at the shot's viewing scale.

Render three versions with increasing tip delay. Keep maximum cape spread fixed so that the comparison is not secretly about size. At the final pose, check whether the cape covers the face, arm gesture, power source or opponent. A beautiful oscillation that repeatedly crosses the important gap is a failure for this shot. Inspect both the hero view and a wider view; the latter reveals whether the cape appears to pull through the torso.

Only after this baseline reads should a small secondary flutter be added. Confine flutter to a region and phase that do not change the main silhouette. Avoid applying unrelated sine waves to every joint. That method can produce motion everywhere while removing the impression that the cloth has a shared attachment and history. If procedural noise is used, hold its seed constant between candidate revisions.

## Revision and evidence

Record when the body commits and when the cape reaches its widest spread. Review whether the gap feels like carried momentum or a separate action. If settlement looks rubbery, reduce repeated overshoots before accelerating the entire clip. If the cape stops dead, preserve a small tip response while the shoulder attachment remains settled. Different parts need not finish together.

An AI authoring task should receive the fixed body action, attachment locations, forbidden overlap regions and a named delay parameter. Require a candidate that changes only delay, plus a report of any unavoidable geometry changes. The proof is the comparison recording and silhouette thumbnails, not a claim that a simulation is physically accurate. This exercise has not been run in the live project; it is a production brief for controlled animation work.

## Connections

- [Design the ending image before the middle spectacle](../Cutscene%20direction/Design%20the%20ending%20image%20before%20the%20middle%20spectacle.md)
- [An attention schedule for three or more active characters](../Cutscene%20direction/An%20attention%20schedule%20for%20three%20or%20more%20active%20characters.md)
- [Performance exercise index](INDEX.md)
