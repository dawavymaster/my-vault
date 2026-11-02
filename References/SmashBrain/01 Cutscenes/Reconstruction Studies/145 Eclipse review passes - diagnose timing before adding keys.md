---
title: 145 Eclipse review passes - diagnose timing before adding keys
date: 2026-10-26
tags: [R6, Eclipse, Blender, animation, review, workflow]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 145 Eclipse review passes - diagnose timing before adding keys

## Purpose and evidence

This is an original authoring and review procedure informed by the sampled JplayHD reel in [144 R6 paired actions - lift contact and spacing from JplayHD](144%20R6%20paired%20actions%20-%20lift%20contact%20and%20spacing%20from%20JplayHD.md) and the previously inspected Eclipse tutorial in [136 Eclipse and Blender calibration - prove the transfer before the cutscene](136%20Eclipse%20and%20Blender%20calibration%20-%20prove%20the%20transfer%20before%20the%20cutscene.md). Eclipse was not opened or tested in session034. Do not read this note as a verified description of every current toolbar, export option or installed version. Use the actual installed interface when executing the procedure and record any differences.

The recurring failure is a scene that looks active but feels twitchy: too many small pose changes, uncertain support, inconsistent movement ownership, or cuts that hide unfinished transitions. The remedy is a sequence of bounded questions. Adding keys without a diagnosis can increase the number of errors while making the timeline look more professional.

## Pass one - state the performance

Write the action in ordinary language: the hero notices a threat, commits, makes contact and regains control. Mark these beats on the timeline using whatever labeling facility the installed tool actually provides. Use a written shot sheet if no suitable feature exists. Do not invent an Eclipse API to automate a feature that has not been verified.

For each beat, save the decisive pose and the intended support. Use the final camera plus a diagnostic side view. The final camera judges communication; the side view exposes errors hidden by perspective. A pose is not approved simply because it resembles a screenshot. It must connect plausibly to the preceding and following pose and preserve the six rigid body parts.

## Pass two - remove accidental motion

Temporarily inspect the body without effects and with a stable diagnostic camera. Identify every unexpected reversal. Determine whether it comes from a key, a curve overshoot, a duplicate animation track, a root update or an attachment parent. These causes require different fixes. A curve edit cannot reliably repair a second controller overwriting the same joint.

Inspect the boundaries first: entering the action, passing through contact and returning to locomotion. Those are common places for small discontinuities to become noticeable. Compare transform values where available, not only the rendered pose. If a transition changes both the root's world transform and a local joint offset, check the combined result before deciding which value is wrong.

## Pass three - shape spacing on purpose

Start with a small number of readable poses. Add breakdowns to preserve arcs, support and contact. Choose interpolation per segment and test it. A loaded pause, rapid release and restrained settle should not all receive an identical curve. If an impact loses force after smoothing, compare the spacing immediately before and after contact before increasing camera shake.

Exaggeration belongs here. Push the difference between preparation and release while retaining the character's identity. A heavy hero can show commitment through broader torso/root motion and longer recovery; an agile hero may use a narrower setup and a quicker change in direction. These are hypotheses to test against character references, not universal presets or changes to approved gameplay timing.

## Pass four - validate tool interchange only when needed

If Blender is useful for a specific shot, transfer a small calibration action before the finished scene. Include a known root displacement, a whole-arm turn, a held contact and the intended frame rate. Check units, axes, rest pose, interpolation and timing after import. Camera transfer is a separate contract from character animation; success with one does not prove the other.

Preserve a source project and a clearly named export. Record the exact exporter and importer versions when available. Keep a screenshot or text receipt of any settings relied upon. If the conversion requires an unverified script or plugin installation, record the limitation and continue with the already available tool path instead of silently changing the user's setup.

## Pass five - approve the visible result

Review at the intended display rate and at normal speed, then inspect problem frames. Check mobile-sized framing, support, occlusion, contact, silhouette, recovery and motion ownership. Record one concrete defect per review item: timestamp, expected behavior, observed behavior and proposed fix. Replace “make it smoother” with a description such as “the torso reverses direction for two frames during the planted interval.”

Keep each revision bounded. Fix the named defect and recheck affected beats plus entry and exit. Do not regenerate a good sequence because one hand is wrong. This reduces tool use while preserving quality: fewer uncontrolled edits, more targeted evidence. A saved project, a render or a large note collection does not itself establish animation quality. The review record must show what was checked and what remains unresolved. Use [148 Claude direction contract - a forty-five-second R6 rehearsal](148%20Claude%20direction%20contract%20-%20a%20forty-five-second%20R6%20rehearsal.md) for the concise execution prompt and [147 Cinematic runtime contracts - readiness camera ownership and recovery](147%20Cinematic%20runtime%20contracts%20-%20readiness%20camera%20ownership%20and%20recovery.md) for eventual runtime acceptance.
