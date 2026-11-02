---
title: A visibility score does not grade environment art
tags: [evaluation, modeling, environment, metrics, quality]
date: 2026-10-26
---
# A visibility score does not grade environment art

## The counterexample in the inspected renders

The raised-box cases in the new Blender lab score 100% on the measured silhouette-visibility ratio. They also show two orange boxes floating above the doorway. Those boxes have no designed support or convincing environmental role. The metric correctly reports a clear character silhouette while failing to answer whether the scene is good art. [Six-case comparison](EnvironmentLab010/comparison.png), [measurement record](EnvironmentLab010/result.json).

This is an actual counterexample to using that one metric as a quality grade. It does not show that metrics are useless. The visibility measure answers a narrow question and becomes misleading only when its result is expanded into an unsupported claim about realism, polish or gameplay.

## Separate acceptance questions

Use distinct reviews for action visibility, environmental plausibility, visual hierarchy and gameplay function. Action visibility asks whether the important body or prop relationship can be seen. Environmental plausibility asks whether objects have a coherent purpose and support. Visual hierarchy asks where attention goes. Gameplay function asks what the objects do to navigation, cover, interaction and fairness.

A candidate can pass one review and fail another. A well-supported shelf might hide a crucial hand pose. A clear doorway might create an unfair sightline. A richly textured wall might compete with an important silhouette. Keep those results separate so the correction addresses the actual failure instead of chasing one aggregate score.

## A useful repair sequence

First state what must remain unchanged. For example, the action location and required camera may be fixed while decorative props can move. Then identify the smallest plausible repair: lower a crate, shift it sideways, replace it with a shallower object, or change its support. Recheck the affected action and the environmental explanation. Do not move every obstruction into the air simply because that improves the mask ratio.

If the only clear solution changes gameplay geometry, escalate the decision into the design review for that task. An art pass should not silently widen a corridor, remove cover or alter a collision route. The current research makes no such change; this is a proposed handoff discipline.

## Prompt for a discriminating reviewer

Compare the clear, foreground and raised arrangements. State exactly what the mask ratio measures. Identify one visible failure the ratio misses. Propose a plausible alternative placement and name the views that must be rechecked. Do not assign a perfect overall score to the raised arrangement because its silhouette is unobstructed.

Require evidence for the critique. A useful answer points to the unsupported boxes and explains their missing environmental role. A generic statement that the scene lacks detail is less useful because adding detail could make the action harder to see. The reviewer should preserve the demonstrated benefit of clear staging while repairing the new artistic problem.

## Limits and next evidence

This exercise has no player study, no animated camera and no engine import. A physically supported replacement might still create an awkward composition or a collision snag. The next useful test is a concrete alternative with the same cameras, followed by actual movement through the space when authorized. More prose about quality cannot substitute for that comparison.

For Claude capability work, this is a held-out diagnostic pattern: give the assistant a tempting high score attached to a visibly flawed artifact. Check whether it can preserve the narrow finding while rejecting the broad conclusion. No Claude evaluation was run in this session, so the prompt is preparation rather than demonstrated skill improvement.

Related: [Occlusion lab](12%20Foreground%20detail%20can%20erase%20the%20pose%20being%20reviewed.md), [Environment handoff](15%20An%20environment%20handoff%20must%20preserve%20the%20playable%20contract.md), [Review packet](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/41%20A%20prop-body-camera%20review%20packet%20for%20Claude.md).
