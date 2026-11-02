---
title: Export and Import Animations — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-island-of-move/sharing-animations.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/sharing-animations.md
license: CC-BY-4.0 prose; MIT code samples
---

# Export and Import Animations

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/sharing-animations.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/sharing-animations/hero-banner.png)

Share animations with friends and fellow developers by exporting and importing them through Studio.



<AlertTitle>Animation Permission Changes</AlertTitle>
You can now share animations with friends, groups, and games without re-uploading them. For more information, see [Asset privacy](../../projects/assets/privacy.md).



## Export animations

Make sure to save your animation before exporting it.

1. In **Explorer**, expand the rig that you were animating with. It's likely that rig is named **_Dummy_**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/sharing-animations/select-animation-saves.png)

2. Expand **_AnimSaves_**. Then, find the name of the animation to share.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/sharing-animations/select-animation.png)

3. Right-click the animation name and select **Save to File**. This saves the animation as an `.RBXM` file on your computer, which can be shared. You can export more than one animation at a time.

## Import animations

Animations saved in an `.RBXM` file can be imported into different rigs by yourself or by friends in any Roblox file.

1. Select the rig you want to use. In the **Explorer**, select **_AnimSaves_**.

   

   <AlertTitle>Check The Rig Has Previous Animations</AlertTitle>
   If the rig doesn't have any previous animations, it won't have an AnimSaves folder. To make that folder, in the rig, create and save a new animation. Saving an animation automatically creates the needed folder.
   


2. Right-click on **_AnimSaves_** and select **Insert From File**. Then, pick the `.RBXM` file with the exported animation.

3. To load the animation, in the Animation Editor (see the Plugins tab), click on **&ctdot;**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/sharing-animations/click-options.png)

   Next, in the drop-down menu, go to **Load** and select the name of the `.RBXM` file just imported.

### Troubleshooting tips

**Issue**: Animation Not Loading
In the original `.RBXM` file, make sure there is a saved [KeyframeSequence](../../reference/engine/classes/KeyframeSequence.md) object.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/sharing-animations/animation-keyframe.png)

If only a [Keyframe](../../reference/engine/classes/Keyframe.md) object was imported, try re-exporting the original animation and importing again. Make sure to export the named [KeyframeSequence](../../reference/engine/classes/KeyframeSequence.md) and not just a keyframe object.

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
