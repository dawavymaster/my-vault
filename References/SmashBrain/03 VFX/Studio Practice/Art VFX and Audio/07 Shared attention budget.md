---
title: "Shared attention budget"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, vfx, clarity]
status: research-and-original-guidance
implementation_tested: false
---

# Shared attention budget

## Evidence and scope

Riot's authored [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) describes visual clarity as recognizing events and being able to respond. It relates attention to gameplay importance, including impact, dodgeability and crowd control, and discusses noise as a shared limit across presentation. I read the article body, not its embedded video examples. The specific worksheet, examples and approval process below are original SMASH proposals.

## One scene, one combined result

Modeling, animation, VFX, sound, UI and camera motion all compete for player attention. Their separate quality scores cannot guarantee a readable result. An excellent pose hidden by an excellent explosion is still hidden. A well-made voice line masked by a dramatic musical accent still fails its communication role. Approval must include the combined moment from the viewer's perspective.

Assign each beat a primary question: who is acting, what action is starting, where danger will occur, whether contact happened, or whether control returned. This is not a demand for one visible thing at a time. It is a way to decide which layer has priority when two layers conflict. The layer answering the beat's primary question should retain its useful contrast, shape, timing or frequency space.

## Attention worksheet

For each important moment, record actor, target, action direction, contact location, gameplay meaning, and intended focus. List the competing layers. Give each layer a role: essential information, character identity, emotional emphasis, or ambience. A decorative layer may be beautiful but should yield first when the important relationship becomes hard to read.

Use fixed evidence views: attacker, defender, spectator and close cinematic camera where applicable. A warning that reads to the attacker may be invisible from the defender's angle. If the effect can appear offscreen, visual approval must be paired with an appropriate audio or interface communication review rather than assuming the camera always shows it.

Inspect time as well as space. A short intense burst can work when surrounded by quieter preparation and recovery. Repeating maximum brightness throughout a move removes contrast between anticipation and payoff. Mark when each layer reaches its peak and determine whether those peaks support the same event. If all layers peak independently, the move can feel twitchy even when each individual curve is smooth.

## Worked SMASH example

An Iron Man ultimate begins with a chest charge, transitions to wrist targeting and then releases a repulsor sequence. If chest glow, wrist glow, UI flash, camera shake and a bright environment sign all peak at once, the player may miss the direction of the first attack. The repair is not automatically dimming everything. Decide which part communicates the current beat. During targeting, protect the wrist silhouette and line of aim. At release, protect the travel direction and target contact. During recovery, reduce residual clutter so the opponent's position reappears.

A Hulk landing has a different hierarchy. Preparation may emphasize body compression and destination. Contact emphasizes feet or fists meeting the ground. Expansion emphasizes scale. The settling phase should not continue claiming the same attention as the instant of contact. Those are original direction examples, not a change to damage timing or existing move rules.

For team combat, repeat the review with simultaneous friendly and enemy effects. The worst useful case is not a blank test arena. Include bright costumes, dark costumes, a cluttered background and a low-detail visual mode. If the main cue only reads in the isolated showcase, its gameplay approval is incomplete.

## Failure modes and acceptance

Reject adding camera shake to repair weak staging, increasing emission to repair poor shape, and slowing the entire move to compensate for an unreadable key pose. Diagnose the missing information first. Reject color-only distinctions when shape or timing can provide another channel. Preserve the approved UI style instead of introducing a new visual language for every ability.

Acceptance requires a reviewer to identify the actor, intended direction, key event and recovery state from normal playback without narration. Ask what they noticed first and what they missed. Keep failed observations in the review record. A pleasant still image is insufficient evidence of clarity over time.

## Claude prompt

“For every major beat, name the player's primary question. Allocate visual and audio attention to answer it. Show the combined result from attacker and defender views. Remove or retime competing decorative layers before changing core animation. Report exactly which cue remains ambiguous.”

Related: [Lighting comparisons](06%20Lighting%20through%20controlled%20comparisons.md), [Non-mesh depth](08%20Non-mesh%20depth%20under%20camera%20motion.md), [Mix dramaturgy](11%20Mix%20dramaturgy%20and%20threat%20tests.md), [Index](INDEX.md).
