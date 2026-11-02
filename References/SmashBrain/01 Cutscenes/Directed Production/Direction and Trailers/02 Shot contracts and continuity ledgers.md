---
title: "Shot contracts and continuity ledgers"
tags: [research, cinematography, cutscene, trailer, directed-production]
date: 2026-10-19
---

# Shot contracts and continuity ledgers

Related: [Duration](01%20Duration%20that%20earns%20its%20place.md), [Editorial bridges](04%20Causality%20and%20editorial%20bridges.md), [Set and VFX direction](05%20Set%20props%20and%20VFX%20as%20directed%20performers.md).

## Production evidence

Blender Studio's Beau Gerbrands describes a lighting process that returns repeatedly to layout, prop placement, shading, and animation changes before final rendering. The important evidence is that lighting review is a coordinated scene review, not merely a final exposure adjustment. [Sprite Fright Workflow: Lighting and Set Dressing](https://studio.blender.org/blog/sprite-fright-workflow-lighting-set-dressing/).

For SMASH, retain Eclipse Animator as the selected animation and camera authoring tool. Blender can contribute modeling or an intentionally tested exchange. This note defines information that should survive either workflow; it does not invent an Eclipse scripting interface or claim an automatic Forge bridge.

## The shot contract

A shot contract should fit on one screen while still being executable by an artist. Give it an identifier, time range, dramatic question, subject, start state, turning point, end state, and intended edit relation. Then identify the camera path, actor paths, contact landmarks, prop attachment state, active effects, lighting motivation, sound event, and return conditions. Separate authored coordinates from descriptive framing. “Low and intimidating” is a direction; “camera below the sternum, three avatar heights away, approaching along the hero's front-left” makes that direction testable without pretending it is a measured source lens.

The contract must identify who owns travel. An actor cannot simultaneously follow a root animation displacement and a second runtime pivot path without a deliberately defined relationship. The apparent double motion is often diagnosed as bad animation when it is actually two owners applying the same journey. Likewise, identify whether the camera tracks the head, chest, a look target, or a world anchor. A camera tracking a violently rotating head can twitch even when its position path is smooth.

Use an opening and closing still as the handoff between shots. Record the hero's world position, facing, active support foot, held object, visible damage state, and principal light direction. Record the opponent with the same discipline. For a flying object, add velocity direction and whether its motion is ballistic, powered, or deliberately stylized. Exact physics are not required for every stylized shot, but continuity requires an intelligible reason for a changed path.

## A continuity ledger that prevents real mistakes

Keep one row per continuing object rather than one vague paragraph for the whole scene. Suggested columns are object, owner, previous state, event causing change, resulting state, visible proof, and reset policy. A thrown shield begins attached to the hand, becomes a traveling prop, contacts a surface, and returns to the hand. Each transition needs a known frame and an attachment rule. A hand that opens two frames after the shield leaves can make the release feel disconnected even if the projectile path is attractive.

Include background objects that affect the story. If a door opens to reveal an enemy, it remains open in later angles unless an action closes it. If the floor breaks, later feet should not stand on an intact replacement. If lighting comes from a reactor that has just shut down, the next close-up should not preserve its unexplained glow. These are small defects individually; together they make a cutscene feel assembled rather than directed.

Assign a visibility obligation to props. A crucial key, web anchor, claw, gadget, or ring must be readable when it causes the next event. Tiny screen size can be solved through framing, pose, timing, or selective contrast before modeling more detail. A physically exact object that disappears behind the wrist at the causal moment has failed its shot purpose.

## Continuity is not a ban on cinematic adjustment

Film production sometimes cheats a set or pose for the camera. In a private cinematic set, a controlled adjustment may improve readability. Document the adjustment and confirm that it does not contradict the next shot. In a playable arena, moving real geometry or another player's character to satisfy framing changes the game and requires separate implementation scope. Use presentation doubles only when the game architecture and current task allow them; never silently introduce them into a research-only assignment.

For R6, record the actual rigid-limb limitations. Do not write “fingers tighten individually” or “the knee compresses” unless the specific rig supplies those controls. Translate those intentions into shoulder rotation, hip pose, torso attitude, root height, and prop alignment. Recheck the owner's crouch and kick rules when authoring those actions rather than importing an organic-human pose unchanged.

## Review prompt

> Act as the sequence's continuity reviewer. Compare consecutive shot boundary frames and the continuity ledger. Name every unexplained change in pose, support, facing, grip, prop location, damage, lighting, VFX state, and background activity. Separate intentional camera cheats from defects. Produce the smallest concrete correction for each defect and identify which shot owns it. Do not hide failures with a flash or cutaway. Mark anything you cannot verify from the supplied footage as unverified.
