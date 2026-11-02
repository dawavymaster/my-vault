---
title: Change the script — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-create-and-destroy/change-the-script.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-create-and-destroy/change-the-script.md
license: CC-BY-4.0 prose; MIT code samples
---

# Change the script

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-create-and-destroy/change-the-script.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

With the map complete, you'll move onto polishing the game. These next articles will cover these finishing touches:

- Modify a script to award different points for buildings.
- Upload a custom game image.
- Share the game with friends.

## Open the script

Besides just the map, other aspects of Create and Destroy can be customized through a **script**, a container for code used to run a game. In this case, you'll change the points awarded by destroying buildings.

1. At the top of the **Explorer**, a list of everything included in a project, on the right-hand side, type **GameSettings**.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/GameSettingsSearch_640x300.png)

2. Double-click **GameSettings** to open the script editor.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/GameSettingsFoundpsd.png)

## GameSettings script contents

In the script, you'll see a section with the three different point values given to players for large buildings (HighPoints), medium buildings (MediumPoints), and for props (LowPoints).

```lua
-- Game Variables
GameSettings.intermissionDuration = 10
GameSettings.roundDuration = 30
GameSettings.minimumPlayers = 1
GameSettings.transitionStart = 3
GameSettings.transitionEnd = 3
GameSettings.pointValues = {
	-- Value types must match folder names to award points correctly
	LowPoints = 0,
	MediumPoints = 10,
	HighPoints = 15,
}
```

## Change the points value

Giving players more points can make smashing buildings feel even more rewarding.

1. Look for Line 11 in the script. Make the large buildings worth 150 points by changing `HighPoints = 15`, to `HighPoints = 150`. Be sure to keep the comma after the number.

   ```lua
   GameSettings.pointValues = {
   	-- Value types must match folder names to award points correctly
   	LowPoints = 0,
   	MediumPoints = 10,
   	HighPoints = 150,
   }
   ```

2. **Playtest** and see how the change feels. Ask yourself if you'd like players to get more points for smashing the medium sized buildings as well. You can change that too.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/lessonBanner_3.jpg)

3. If desired, take some time to experiment in making changes to the script. For example, changing the number in [GameSettings.roundDuration](../../reference/engine/classes/GameSettings.md) can make rounds go faster or shorter, depending on how many seconds you type.
   

   If the project doesn't work as intended once a change has been made in the script, go back to the script editor and **undo** your last change.
   


## Share with friends

When you first publish a game, it's automatically set to private. Making it public in the **Experience Settings** menu will allow friends to be able to join with a link.

1. In the **File** &rarr; **Experience Settings** window, select **Permissions**.

2. Choose **Public** and click **Save**.

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
