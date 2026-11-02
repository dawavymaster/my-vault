---
title: Animations and feedback — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-island-of-move/animations-and-feedback.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/animations-and-feedback.md
license: CC-BY-4.0 prose; MIT code samples
---

# Animations and feedback

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/animations-and-feedback.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Established developer? Just getting started? Create and code a victory animation to celebrate player achievements in this Build It, Play It Challenge! When finished, add this animation into any game, making your work more engaging and attractive to players. These types of animations are perfect for giving feedback when a player wins a match, reaches a checkpoint, or levels up.

Below is an example of the animation you can expect to produce by the end of this series.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/victoryPose_finalSingleObbyExample_web.mp4)


## Animations and feedback

Before learning to create an animation, take a moment to think about how animations and feedback are connected. Imagine an adventure game where you fight monsters. After hitting a monster, nothing happens - it doesn't react and there's no sound effect. You might think that the game is broken, but after a few more hits, the monster just disappears.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/showNPCAnimationsFeedback_noFeedback.mp4)


This scenario is frustrating since the monster fails to give the user any **feedback**. Like real life, whenever players take **action** in-game, they expect a **reaction**. Designing informative and visually appealing feedback is critical for designing successful games that engage players.

One way of giving feedback is with animations. Whenever a player performs an action, like hitting an enemy, animations can show a reaction, like the opponent being struck. The reaction tells the player their action did something, making them feel a part of the world and reducing the chance of confusion.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/showNPCAnimationsFeedback_withFeedback.mp4)


## Project setup

The first step in making a victory animation is to create an animation using the Animation Editor. Later, you'll hook it up with code to celebrate a player's in-game accomplishment. That code will work in any game you've created.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/showFinalAnimation_singleAlt.mp4)


## Set up for animation

Roblox Studio features a powerful, built-in **Animation Editor** that allows you to design and publish custom animations.

1. Start or open a project in Roblox Studio.
2. To animate, you'll need to freely manipulate parts. From the toolbar, make sure **Move** and **Rotate** snapping are turned off.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/general/Snap-Settings-C.png)

3. To open the Animation Editor, select **Animation** from the **Avatar** tab.
4. To create player animations, a character rig is needed. In the **Avatar** tab, click on **Character**. In the popup, select any rig.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/bipi_t2_createRig_showRig.jpg)

### Create a new animation

Individual animations, such as walking or jumping, need to be created and saved.

1. In the Animation Editor, type in a new animation name and click Create.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/ccs2020_t2_createAnimationName.png)

2. To animate, parts of the rig need to be added to the Animation Editor. Click the **(+)** icon and pick **Add All**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/ccs2020_t2_clickAEPlus.png)

   

   By default, the length of all new animations is set to one second (shown as 1:00). To get a different length, change the second box in the position indicator.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/ccs2020_t2_changeLength.png)

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
