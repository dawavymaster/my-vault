---
title: Match camera assumptions before changing proportions
tags: [research, blender, camera, modeling, reference]
date: 2026-10-25
---
# Match camera assumptions before changing proportions

## Primary source anchor

The official fSpy basics describe camera estimation from image constraints, including vanishing directions. Its assumptions include perspective projection and suitable geometric directions; severe lens distortion, edited perspective, orthographic images and panoramas are named limitations. Nearly parallel guide segments are an unstable basis for estimating a vanishing point. This is camera calibration guidance, not a promise to recover unseen geometry. [fSpy basics](https://fspy.io/basics/).

The existing project toolkit already includes fSpy and a tested synthetic importer. This session did not install it again or calibrate a photograph. The new controlled depth experiment uses deliberately known orthographic cameras, so it is not an fSpy accuracy benchmark.

## Original diagnostic study

Suppose an armored shoulder appears too broad compared with a reference. At least four explanations deserve separate consideration: the model is broad, the near shoulder is exaggerated by perspective, the reference is cropped differently, or the pose rotates the shoulder toward the lens. Editing geometry before resolving those alternatives can make the model agree with one image while becoming wrong everywhere else.

Write a camera hypothesis first. Identify whether the reference appears photographic, rendered, orthographic, heavily stylized or uncertain. Record image dimensions and crop. Choose landmarks at several depths when available. A foreground hand and a distant shoulder do not respond to perspective in the same way as two marks on a flat sign. If every chosen landmark lies on one plane, admit that the evidence says little about depth.

Establish the primary silhouette using a restrained model and simple shading. Change camera orientation, framing and plausible focal behavior one category at a time. Preserve each candidate camera rather than overwriting a single unnamed view. Only after the camera hypothesis becomes coherent should a proportion adjustment be evaluated. Keep a second witness angle visible while making large changes so a flattering projection does not become an excuse for collapsed geometry.

## Contradictory references

A reference board may contain images from different lenses, costumes, production versions or poses. Label them before matching. The chosen hero image can lead the style, but another image may be stronger evidence for the side profile or a mechanical joint. State that division explicitly. Do not pretend a painterly image obeys a single exact camera when the artist has intentionally altered perspective for readability.

For a stylized comic reference, preserve the intended shape relationships rather than force an unstable camera solve. A long foreshortened claw can communicate threat; making the physical claw that long in every view may destroy the design. The authoring brief should distinguish physical proportion from shot-specific exaggeration. R6 translation adds another constraint: broad gesture and costume identity must fit the approved rigid body rather than silently replace it with a different anatomy.

## Practical evidence packet

Save the reference version, candidate model hash, camera receipt, crop and landmark definitions. Report the uncertain features as questions: is the visible width caused by pose, lens or actual shape? Which view would distinguish those possibilities? Which features are hidden? Then present a small number of candidate camera hypotheses with the same geometry. This exposes the cause of improvement instead of producing a pile of unexplained renders.

A numerical alignment score must not silently translate, resize or rotate the candidate until the problem disappears. The existing comparison tool intentionally requires explicit matching canvases and camera receipts. If an alignment operation is part of a justified workflow, record it and inspect how it changes scale evidence. An apparently perfect overlay achieved by independently stretching the candidate is not reference accuracy.

## Execution prompt and stop rule

Before adding detail, show one fixed-camera geometry comparison and one camera-only alternative. Explain which observed evidence favors each. If the source cannot constrain the hidden region, mark the geometry provisional and choose a functional witness. Stop revising proportions when the remaining disagreement is clearly lighting, pose or uncertainty in the source. Continue only with a named defect and a comparison capable of revealing it.

Related: [Index](INDEX.md), [Hidden-depth experiment](01%20A%20perfect%20front%20silhouette%20can%20hide%20a%20broken%20model.md), [Acceptance packet](06%20A%20reference-accuracy%20packet%20Claude%20can%20actually%20use.md)
