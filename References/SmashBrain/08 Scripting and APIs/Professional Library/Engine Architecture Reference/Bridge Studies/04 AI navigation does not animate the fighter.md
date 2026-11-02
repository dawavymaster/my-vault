---
title: "04 AI navigation does not animate the fighter"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 04 AI navigation does not animate the fighter

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

Godot's NavigationAgent guide separates pathfinding from moving the parent actor. It also explains how overly frequent path requests, poorly chosen arrival distances, and overshoot can produce dancing or backtracking. The selected sections were read directly. Godot's navigation maps and agent methods are not substitutes for Roblox pathfinding or a combat movement controller.

## Original SMASH exercise

Design an arena bot that approaches an opponent, stops at an intended combat distance, and turns into a readable attack. Separate strategic intent, path planning, local movement, facing, and animation. A path point is a navigation suggestion; it is not an instruction to snap the torso toward a new direction every frame. The attack animation must receive a stable, admitted movement state rather than noisy path output.

Create a stationary target fixture with a narrow obstacle and a second fixture where the target moves slowly along a boundary. Record how often the bot replans, which waypoint it follows, its arrival condition, and when it decides to face the target. Introduce hysteresis or another explicitly justified policy if tiny target movement causes continuous replanning. The exact thresholds should depend on scale, speed, and update cadence, not a borrowed constant from another engine.

Test overshoot at the fastest allowed movement speed. If the bot passes a waypoint between updates, it should not repeatedly reverse to touch an obsolete point. Also test the zero-distance case and an unreachable target. A controller that rotates toward a zero-length vector or waits forever on a nonexistent route can create the twitchiness that gets incorrectly blamed on animation interpolation.

## Character and animation quality

Movement should express the character's fighting style after navigation supplies intent. A heavy fighter may establish weight before a committed strike; an agile fighter may change facing through a clear preparatory step. These are authored choices grounded in references, not reasons to alter the approved general locomotion. Preserve BZ1 defaults and unchanged flying characters unless the owner authorizes a specific change.

For R6, compare root trajectory, body lean, rigid leg contact, and torso orientation together. A mathematically valid route can still produce foot skating when speed and pose timing disagree. Review normal-speed footage from the gameplay camera, then use slower playback to locate support breaks. Do not smooth away all direction changes until the bot becomes unresponsive.

## Acceptance and Claude prompt

A pass shows bounded replanning, stable arrival, valid behavior for unreachable targets, and no unnecessary facing reversal in the controlled cases. It also names the visual reference and explains which pose or timing decision follows from it. Navigation success alone does not certify convincing combat animation.

“Separate intent, planning, following, facing, and animation for this bot. Reproduce dancing, overshoot, and unreachable-target cases in a small fixture. Give the animation controller stable semantic states instead of raw path-point noise. Preserve approved movement, and demonstrate the final approach-to-attack transition at normal speed.”

Source: [Godot 4.7 reference](../Reference/tutorials/navigation/navigation_using_navigationagents.md). Review scope: First 7000 source characters: path requests, following, jitter causes, and beginning of avoidance.

Related: [Bridge index](INDEX.md) · [08 Blend graphs cannot repair unsupported poses](08%20Blend%20graphs%20cannot%20repair%20unsupported%20poses.md) · [03 One motion owner through a cinematic handoff](03%20One%20motion%20owner%20through%20a%20cinematic%20handoff.md) · [Library index](../INDEX.md).
