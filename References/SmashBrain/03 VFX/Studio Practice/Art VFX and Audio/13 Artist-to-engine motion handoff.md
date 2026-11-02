---
title: "Artist-to-engine motion handoff"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, workflow, cinematics]
status: research-and-original-guidance
implementation_tested: false
---

# Artist-to-engine motion handoff

## Evidence and boundary

Richard Ye's Riot article [Animation in the League of Legends Client](https://www.riotgames.com/en/news/animation-league-legends-client) describes friction when engineers recreated artist-rendered motion and discusses authoring, fidelity and performance tradeoffs. I read the relevant article body. Its browser-specific implementation and performance observations do not establish Roblox behavior. The transferable question is how to preserve authored intent without undocumented reconstruction; the contract below is original SMASH design.

## Preserve intent through the pipeline

A preview video tells an engineer what a sequence looks like but may not reveal its event structure, attachment ownership, cancellation rules or editable source. Recreating motion by eye introduces extra interpretation. Conversely, exporting opaque files without a preview makes failures hard to judge. A useful handoff provides both the editable source and a concise evidence preview, joined by a versioned contract.

For this project, Eclipse Animator owns authored animation and camera work, VFX Forge owns effects, Blender owns modeled assets, and Figma can support flat graphic work. These are workflow assignments, not claims that every installed version exports identical data. Verify available capabilities before promising automation. Preserve existing approved UI and locomotion rather than treating handoff work as redesign authority.

## The motion contract

Name actors, props, effect anchors, camera targets and important events. Define coordinate spaces and ownership: a prop attached to a hand differs from a world-bound impact; a camera target following the root differs from one fixed at the intended contact. Include scale, forward direction, origin and expected parent relationships. Ambiguity here creates visible snapping even when curves are individually smooth.

Provide event names and semantic meaning, not just timestamps. For example, a contact event means the authored point at which the hit is presented; it does not independently authorize damage logic. Animation timing, gameplay rules and network decisions remain separate responsibilities that must be reconciled deliberately. If the animation is retimed, identify which cues follow its events and which remain independent.

Define start, normal finish, cancellation, actor loss and replay behavior. Say what must be cleared and what may fade naturally. A successfully played first preview is not enough: the second playback can reveal retained effects, orphaned props or a camera that was not restored. Each resource should have a known owner and ending condition.

## Worked SMASH example

A Spider-Man sequence has a physical web-shooter accessory, a non-mesh traveling web, a camera orbit and a landing pose. The model handoff names the wrist attachment and verifies its intended orientation. The animation handoff specifies the release event and the arm pose. The effects handoff identifies whether the traveling web follows the wrist after emission. The camera handoff defines the subject and the route back to the player's normal view.

If the web appears to snap on release, inspect those contracts before adding smoothing. It may be switching from local to world coordinates incorrectly, inheriting scale, or using a mismatched anchor. Smoothing the wrong transform can delay the cue and hide the underlying mistake. A good review points to the contract field and evidence frame responsible.

For a trailer-only camera, mark the camera as editorial. Do not let it become a gameplay camera accidentally. For shot-specific VFX, mark the valid viewing conditions. The same asset may have gameplay and cinematic variants, but their relationship must be explicit so later reuse does not promise all-angle quality that was never tested.

## Failures and acceptance

Reject handoffs consisting solely of screenshots, files named final without version relationships, and undocumented unit conversions. Reject assuming that a Forge feature observed in upstream documentation exists in the installed build. Reject imported assets with missing textures or accidental parent transforms.

Accept when another implementer can reproduce the intended preview, locate editable sources, identify event ownership and run normal and interrupted playback. Save an integration report with actual output paths and observed limitations. This study defines a contract only; no current plugin interface, export or live sequence was tested.

## Claude prompt

“Before integration, produce an actor/anchor/event contract and verify installed tool capabilities. Deliver editable sources plus a versioned preview. Diagnose coordinate and ownership mismatches before adding smoothing. Test replay, cancellation and camera return, then report evidence rather than declaring success from an export file.”

Related: [Audio handoff](12%20Gameplay%20cinematic%20and%20trailer%20audio%20handoff.md), [Trail timing](10%20Trail%20language%20and%20temporal%20shape.md), [UV acceptance](04%20UV%20and%20surface%20scale%20acceptance.md), [Index](INDEX.md).
