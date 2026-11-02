---
title: Matching endpoints can hide a sliding pivot
tags: [r6, animation, blender, experiment, contact]
date: 2026-10-26
---
# Matching endpoints can hide a sliding pivot

## Executed original motion fixture

A separate Blender 4.4.3 background process authored two versions of a ninety-degree turn. Both use six rigid cubes with assumed R6-like proportions, an intentionally raised free leg, a declared sole-center pivot and a 0.8-second interval at sixty frames per second. Both use linear scalar location and Euler-Z curves. The first has two root keys; the second evaluates a pivot-preserving root position at every integer frame. This is an original diagnostic, not the approved game rig or a production performance.

The endpoint-only version agrees at the start and finish within numerical tolerance, yet the sole marker drifts by up to 0.1464466 study units inside the turn. The compensated version has a maximum integer-frame error of about 1.33e-7 and a maximum quarter-frame error of about 6.70e-5. Each version was evaluated at 193 declared times. Eighteen selected renders were inspected in two sheets. No continuous playback, physical balance or engine import was tested. [Results](PivotLab011/result.json), [endpoint version](PivotLab011/endpoint-linear-sheet.jpg), [compensated version](PivotLab011/per-frame-compensated-sheet.jpg).

## Why the endpoint version drifts

The foot marker is offset from the root. Rotating the parent moves that offset along an arc. A straight interpolated root path between two correct endpoint positions does not necessarily cancel the arc in between. Thus correct keys are compatible with incorrect contact during interpolation.

In this fixture the local marker is c=(-0.5,0,-3), and its desired world location is p=(-0.5,0,0). For a chosen rotation R(t), the root translation that preserves that marker is r(t)=p-R(t)c. This is a position constraint for one point. It is not a general inverse-kinematics solver, a balance simulation or a guarantee that every part of the foot is stationary.

The formula explains the observed failure without inventing a problem in the user's game. At the midpoint, the root's straight path differs from the curved compensation needed by the rotated offset. The experiment demonstrates that this category of error can occur; it does not establish that Claude's current animation uses this exact construction.

## The contact assumption matters

The marker is the center of the sole, while the sole intentionally turns around that point. Its corners therefore move. Calling this a completely planted foot surface would be inaccurate. The free leg is held clear to keep the fixture focused on one pivot; that held pose is not a polished step or realistic balance solution.

Keep those choices explicit when adapting the diagnostic. A flat stationary plant, a pivot, a skid and a traveling step require different acceptance criteria. If the artistic intent is a step, forcing a fixed marker throughout can damage the performance. If the intent is a pivot, a moving corner may be expected while a drifting center is not.

## Original production use

When reviewing a turn, inspect the important interval as well as its key poses. Record the contact marker, its parent chain, intended reference frame and support state. If drift appears, investigate how parent rotation and translation combine before adding random limb keys. A corrective root path should be checked against the receiver, props and final camera because it can alter those relationships.

The current evidence supports a narrowly stated correction within this fixture. It does not justify baking every animation at every frame, replacing approved locomotion, adding R6 joints or increasing a gameplay lock. The next production evidence would be the actual authorized rig and take, with contact and visible motion evaluated after the intended transfer.

Related: [Fractional-frame check](43%20A%20contact%20fix%20must%20survive%20fractional%20frames%20and%20transfer.md), [Existing rigid support assumptions](../Cinematics%20and%20R6%20Combat/56%20A%20rigid%20leg%20needs%20an%20explicit%20ground%20contact%20assumption.md), [Review packet](49%20An%20animation%20handoff%20needs%20a%20known-bad%20example.md).
