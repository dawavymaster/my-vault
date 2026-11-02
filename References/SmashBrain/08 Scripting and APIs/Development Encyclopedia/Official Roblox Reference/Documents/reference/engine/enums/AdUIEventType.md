---
title: AdUIEventType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AdUIEventType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdUIEventType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AdUIEventType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdUIEventType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the type of user-interaction or system event that occurred on the
immersive ad UI overlay of an [AdGui](../classes/AdGui.md).


Describes the type of user-interaction or system event that occurred on the
immersive ad UI overlay of an [AdGui](../classes/AdGui.md).


## Items

### AdLabelClicked

The player clicked the "Sponsored" label on the ad overlay, which opens
the ad disclosure prompt showing advertiser and payer information.


**Value:** 0

### VolumeButtonClicked

The player clicked the volume toggle button on the ad overlay, which mutes
or unmutes the video ad audio.


**Value:** 1

### FullscreenButtonClicked

The player clicked the fullscreen toggle button, which smoothly zooms the
camera to a centered view of the ad surface and enables audio.


**Value:** 2

### PlayButtonClicked

The player clicked the play button on the ad overlay. If the ad is already
in fullscreen, playback resumes; otherwise it enters fullscreen mode which
also starts (or resumes) the video.


**Value:** 3

### PauseButtonClicked

The player clicked the pause button while a video ad is playing in
fullscreen mode, which pauses video playback.


**Value:** 4

### CloseButtonClicked

The player clicked the close button on the fullscreen video ad view, which
exits fullscreen mode and returns to the normal camera position.


**Value:** 5

### WhyThisAdClicked

The player clicked the "Why this ad?" link, which displays the EUDSA
(European Digital Services Act) disclosure prompt showing the advertiser
and payer names for the current ad creative.


**Value:** 6

### PlayEventTriggered

A system-initiated play/resume event that clears the force-pause state and
resumes video playback if the stream is open.


**Value:** 7

### PauseEventTriggered

A system-initiated pause event, used when the engine needs to force-pause
the video (for example, when a dropdown menu opens over the ad). Prevents
viewability-based auto-play from resuming playback until a corresponding
system event clears that pause.


**Value:** 8

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
