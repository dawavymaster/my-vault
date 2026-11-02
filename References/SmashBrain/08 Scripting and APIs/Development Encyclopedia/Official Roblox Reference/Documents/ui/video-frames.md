---
title: Video frames — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/video-frames.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/video-frames.md
license: CC-BY-4.0 prose; MIT code samples
---

# Video frames

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/video-frames.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import BetaAlert from '../includes/beta-features/beta-alert.md'

Video assets used in [VideoFrame](../reference/engine/classes/VideoFrame.md) instances allow for video playback in games. You can [upload](#upload-videos) videos that you're certain you have permission to use, such as videos you make yourself, and the [asset privacy](../projects/assets/privacy.md) system automatically ensures that the IDs of your uploaded videos can't be accessed by users without the proper permissions.

## Upload videos

<BetaAlert betaName="Video Uploads" leadIn="To upload video assets, enable the beta feature through " leadOut="." components={props.components} />

If you're a 13+ [ID verified](https://en.help.roblox.com/hc/en-us/articles/4407282410644-Age-ID-Verification) user, you can upload videos through the [Asset Manager](../projects/assets/manager.md), the [Creator Dashboard](https://create.roblox.com/dashboard/creations?activeTab=Video), or the [Open Cloud API](../cloud/guides/usage-assets.md). You can upload a video as long as it meets the following requirements:

- You have the legal rights to use the video asset.
- It adheres to the [Roblox Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410) and [Terms of Use](https://en.help.roblox.com/hc/en-us/articles/115004647846).
- It's 5 minutes or less in either `.mp4` or `.mov` format.
- Its resolution is less than or equal to 4096&times;2160.
- It's less than 3.75 GB.

Videos that don't meet these requirements are rejected. Alpha channels are not supported and will be ignored. When uploading videos, consider the following:

- Each video upload costs 2,000 Robux.
- You can upload a maximum of 20 videos a day.

## Play videos

A [VideoFrame](../reference/engine/classes/VideoFrame.md) must be parented to a [ScreenGui](../reference/engine/classes/ScreenGui.md), [SurfaceGui](../reference/engine/classes/SurfaceGui.md), or [BillboardGui](../reference/engine/classes/BillboardGui.md) in order to be playable. Currently, a maximum of two videos can play simultaneously.

To play a video in your game without code:

1. Create a [ScreenGui](../reference/engine/classes/ScreenGui.md) as outlined in [On-Screen UI Containers](on-screen-containers.md), or a [SurfaceGui](../reference/engine/classes/SurfaceGui.md) or [BillboardGui](../reference/engine/classes/BillboardGui.md) as outlined in [In-game UI containers](in-experience-containers.md).
2. Insert a video from the [Toolbox](../projects/assets/toolbox.md) or [Asset Manager](../projects/assets/manager.md). A new [VideoFrame](../reference/engine/classes/VideoFrame.md) object is inserted for the video.
3. Parent the [VideoFrame](../reference/engine/classes/VideoFrame.md) to the container.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterGui-ScreenGui-VideoFrame.png)

4. With the new [VideoFrame](../reference/engine/classes/VideoFrame.md) selected, enable its **Looped** and **Playing** properties in the [Properties](../studio/properties.md) window.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/VideoFrame-Looped-Playing.png)

If you want to play a video in your game with code, paste the following code into a [Script](../reference/engine/classes/Script.md) within [ServerScriptService](../reference/engine/classes/ServerScriptService.md) to create a [Part](../reference/engine/classes/Part.md) and play the video on its front surface.

```lua
local Workspace = game:GetService("Workspace")

local screenPart = Instance.new("Part")
screenPart.Size = Vector3.new(16, 9, 1)
screenPart.Position = Vector3.new(0, 8, -20)
screenPart.Orientation = Vector3.new(0, 180, 0)
screenPart.Anchored = true
screenPart.Parent = Workspace

local surfaceGui = Instance.new("SurfaceGui")
surfaceGui.Parent = screenPart

local videoFrame = Instance.new("VideoFrame")
videoFrame.Size = UDim2.new(1, 0, 1, 0)
videoFrame.Parent = surfaceGui

videoFrame.Looped = true
videoFrame.Video = "rbxassetid://5608384572"  -- Replace with your video's asset ID

while not videoFrame.IsLoaded do
	videoFrame.Loaded:Wait()
end

videoFrame:Play()
```

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
