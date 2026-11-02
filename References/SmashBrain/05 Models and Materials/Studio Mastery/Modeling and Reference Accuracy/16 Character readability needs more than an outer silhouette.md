---
title: Character readability needs more than an outer silhouette
tags: [modeling, lighting, materials, readability, reference]
date: 2026-10-26
---
# Character readability needs more than an outer silhouette

## Primary artistic anchor

Valve's 2007 illustrative-rendering paper describes art and rendering choices aimed at making characters readable under varied lighting. Its introduction discusses distinctive silhouettes, internal value patterns and rim emphasis. The paper supports a relationship between artistic direction and rendering; it does not provide a ready-made Roblox shader or a guarantee that adding a rim light improves every scene. [Valve paper](https://steamcdn-a.akamaihd.net/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf).

## What the current experiment omits

The visibility masks in the environment lab collapse all character parts to white. They can show how much of the outer shape is blocked, but they cannot show where one arm ends and the torso begins. In the beauty images, the yellow arms and torso merge more than their separate object identities might suggest. A high mask score therefore leaves an important readability question unanswered.

This observation is limited to the inspected static renders. It is not a measured perceptual threshold or a claim that a particular color combination always fails. The useful lesson is to inspect internal structure separately from external contour.

## Original review layers

Use at least three complementary views of an important pose. The silhouette view checks broad outline and external overlap. A plain material view checks internal separation without decorative texture. The intended lighting and effects view checks the actual presentation. If a pose reads in one and fails in another, preserve the passing evidence while identifying what the failing view adds or removes.

For rigid R6, internal separation can be especially important when a block arm crosses the torso. The body has fewer articulated landmarks than a detailed human rig. Pose choice, depth ordering and broad material values can help communicate which rigid part is moving. Adding fictional elbow articulation would violate the rig constraint instead of solving the presentation problem.

## Effects and costumes need a shared review

A costume may be readable under neutral light and flatten under a bright ability. An effect may separate the outer contour while erasing the prop grip inside it. Review the character with the strongest planned effect and with that effect disabled. Do not assume the same answer applies to every lighting setup or color palette.

The current skin direction favors the base identity and slim R6 form, bold comic clothing and thin physical details rather than bulky armor shells. Use that constraint when choosing what carries recognition. A small emblem can be useful at a close distance but cannot replace a readable overall costume and pose at gameplay distance. Catalog hair remains an existing constraint, not a modeling gap to fill with unrequested custom geometry.

## A proposed diagnostic prompt

Show the same action pose as a silhouette, with plain materials, and in the intended composite. Identify one relationship that remains clear and one that becomes ambiguous. Explain whether the cause is pose overlap, material value, lighting or VFX occlusion. Propose the smallest correction and compare it at the same camera and event.

Do not accept an answer that says only to add more detail or increase contrast everywhere. Both can compete with the focal action. The reviewer should name the specific boundary or attention target that needs help. Then inspect playback to verify that the correction remains useful during motion rather than only in the selected still.

## Evidence limits

No custom shader, game model, live effect or player study was produced for this note. The Valve source is a narrow historical anchor, and the Blender images are an original diagnostic. Their combination produces a practical review question, not proof of reference accuracy or a trained assistant's mastery.

Related: [Occlusion diagnostic](12%20Foreground%20detail%20can%20erase%20the%20pose%20being%20reviewed.md), [Costume silhouette](05%20Rigid%20R6%20costume%20detail%20without%20silhouette%20debt.md), [Material review prompt](11%20A%20material%20review%20prompt%20that%20requires%20counterexamples.md).
