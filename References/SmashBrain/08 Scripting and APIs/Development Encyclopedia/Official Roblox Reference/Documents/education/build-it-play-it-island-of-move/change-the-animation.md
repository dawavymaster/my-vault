---
title: Change the animation — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-island-of-move/change-the-animation.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/change-the-animation.md
license: CC-BY-4.0 prose; MIT code samples
---

# Change the animation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/change-the-animation.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The template has a pre-built setting for what animation to use when players run. To change the animation, you'll need to replace the default animation with yours.

## Change the animation ID

Now that you have the animation ID, you can enter it in your game. Then, Studio will know what animation to play.

1. Make sure the **Explorer** and **Properties** windows are open.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/general/Studio-Setup-Island-Of-Move.jpg)

   

   If you don't see the windows on the right, open them from Studio's **Window** menu.
   


1. To find the walk setting,
   1. Go to the **Explorer** window, then in the **search bar**, type "walk".
   1. Click on **WalkAnimationID**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/change-the-animation/search-walk-select.png)

1. In the **Properties** window, click the **Value** field and paste the animation ID by pressing <kbd>Ctrl</kbd><kbd>V</kbd> or <kbd>⌘</kbd><kbd>V</kbd>.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/change-the-animation/set-animation-value.png)

   

   <AlertTitle>Need to Get the Animation ID?</AlertTitle>
   If nothing was pasted, or another line of text was used, you'll need to get the animation ID again.

   1. Go to the [Creator Dashboard](https://create.roblox.com/dashboard/creations).
   1. In the horizontal navigation, select **Development Items**, then click the **Animations** button. All animations you have ever published display here.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/change-the-animation/Animations-Button.png)

   1. Select your animation. The animation's **Configure** page displays.
   1. In the left-hand navigation, click the vertical three dots icon, then select **Copy Asset ID** from the contextual menu.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/change-the-animation/CopyAssetID.png)

   


## Test and check

After swapping the animation, play the game to see your creation.

1. Press the **Play** Button.

2. Use the <kbd>WASD</kbd> keys to walk around and see the animation play.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/change-the-animation/finished-animation.mp4)


   

   If you make updates to the animation, remember to **Save** it in the **Animation Editor**.
   


## Troubleshooting tips

**Issue:** Animation is spotty, skips, or looks glitchy.

- Make sure that the first and last poses are the same. Right-click on the diamond for the first pose and copy it. Then, paste that pose at the end of the timeline.
- Check that the figure stays inside the white grid when selected. If not, it may go through walls or the ground.

**Issue:** Animation isn't the one that you were working on.

- Check that you've published the animation through the Animation Editor.

- Find in the Explorer an object named WalkAnimationID. Make sure its Value is only a number.

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
