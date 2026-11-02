---
title: Play your animation — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/curriculums/animator/play-your-animation.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/animator/play-your-animation.md
license: CC-BY-4.0 prose; MIT code samples
---

# Play your animation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/animator/play-your-animation.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

In order to play your animation in your open game, as well as store it for reuse in other projects, you must publish the animation to the cloud. This process creates a unique animationID for your animation that you can reference in scripts, which is especially important if you want to replace any of Roblox's default character animations.

In this chapter, let's go over how to export your animation by publishing it to Roblox, then swap out the template's default walk animation with your own creation.

## Export new animation

If you were to close Studio right now, you would lose all of your work on your animation because your animation doesn't have an **animationID** that Studio can reference for your projects. To fix this, you must export your animation to Roblox so that Studio can connect the animation to your account.

To export your new animation:

1. In the **Animation Editor**, click on the **&ctdot;** and select **Publish to Roblox**. The **Asset Configuration** window displays.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/publish-animations/Publish-Highlight.png)

1. In the **Asset Configuration** window, give your animation a name and description, then click the **Save** button. After a few moments, the window confirms your animation was successfully submitted.

1. Copy your animation's animationID by clicking the icon next to the ID.  A green "_ID Copied!_" text pop-up displays when you have done this step correctly.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/publish-animations/publish-copy-id.png)

1. Click the **Close** button.

## Replace default animation

Every player character includes a set of **default animations** that play whenever the character performs specific in-game actions, such as running, climbing, or jumping. Roblox provides these animations out-of-the-box for every game without any additional coding effort.

<GridContainer numColumns="3">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/playing-character-animations/Default-Fall-Animation.mp4)

    
Default Fall Animation

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/playing-character-animations/Default-Swim-Animation.mp4)

    
Default Swim Animation

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/playing-character-animations/Default-Climb-Animation.mp4)

    
Default Climb Animation

  

</GridContainer>

You can swap out default animations with your own custom animations so that they play for every player that joins your game. For this lesson, let's swap out the default walking animation with your swim animation so that you can see how it looks with your avatar as soon as you start playing.

To replace the default walking animation with your custom swimming animation:

1. Find the default walk animation.
   1. In the **Explorer** window, go to the search bar, then type **walk**.
   1. In your search results, click on **WalkAnimationID**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/change-the-animation/search-walk-select.png)

   

   If you don't see the **Explorer** and **Properties** windows, open them from Studio's **Window** menu.
   


1. In the **Properties** window, click the **Value** field and paste your animation ID by pressing <kbd>Ctrl</kbd><kbd>V</kbd> or <kbd>⌘</kbd><kbd>V</kbd>, depending on your computer.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/change-the-animation/set-animation-value.png)

   

   <AlertTitle>Need to Get the Animation ID?</AlertTitle>
   If your animationID didn't paste into the Value field, you need to get your animation's animationID again. To do this:

   1. Go to the [Creator Dashboard](https://create.roblox.com/dashboard/creations).
   1. In the horizontal navigation, select **Development Items**, then click the **Animations** button. All animations you have ever published display here.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/change-the-animation/Animations-Button.png)

   1. Select your animation. The animation's **Configure** page displays.
   1. In the left-hand navigation, click the vertical three dots icon, then select **Copy Asset ID** from the contextual menu.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/change-the-animation/CopyAssetID.png)

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
