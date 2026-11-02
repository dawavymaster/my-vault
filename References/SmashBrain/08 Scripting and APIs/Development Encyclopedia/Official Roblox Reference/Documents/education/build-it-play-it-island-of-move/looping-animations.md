---
title: Loop animations — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-island-of-move/looping-animations.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/looping-animations.md
license: CC-BY-4.0 prose; MIT code samples
---

# Loop animations

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/looping-animations.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

To make sure the animation repeats smoothly, copy the first pose to the end of the animation before creating the second pose. To move to the end of the animation, you'll need to change your position on the **timeline**. This is the numbered line representing the animation in seconds.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/looping-animations/Timeline.png)

## Copy the first pose

The first pose is at `0:00` on the timeline.

1. In the **Animation Editor**, click on the **top white diamond** in the timeline. The diamond represents the entire start pose. Make sure the white diamond has a blue border (meaning it's selected)

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/looping-animations/select-first-pose-diamond.png)

2. Copy the pose by pressing <kbd>Ctrl</kbd><kbd>C</kbd> or <kbd>⌘</kbd><kbd>C</kbd>.

3. To move to the animation end, find the box for current time, click on it, and **clear** the text inside. In that box, type `1:00` and press <kbd>Enter</kbd>. Notice the blue line will move to the animation's end.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/looping-animations/change-duration-to-end.gif)

4. To paste the first pose at the end, press <kbd>Ctrl</kbd><kbd>V</kbd> or <kbd>⌘</kbd><kbd>V</kbd>. A new set of diamonds will appear at the end.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move/looping-animations/added-last-pose.png)

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
