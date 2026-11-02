---
title: Test the speeder — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-galactic-speedway/test-the-speeder.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-galactic-speedway/test-the-speeder.md
license: CC-BY-4.0 prose; MIT code samples
---

# Test the speeder

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-galactic-speedway/test-the-speeder.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Before moving on, take time to check that your speeder works correctly.

1. Click **Play** to test.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/general/play-button.png)

2. In the game, walk up to the robot character under the spaceship sign and press <kbd>E</kbd> to open up a menu. On that screen, select **Race** and pick your speeder in the selection menu.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/test-the-speeder/select-speeder.png)

3. While flying, make sure that your driftspeeder looks as you intended. Then **stop** the playtest and, if needed, fix any issues. Remember, you can stop playtesting with <kbd>Shift</kbd><kbd>F5</kbd>.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/test-the-speeder/test-speeder.mp4)


## Troubleshoot the speeder

If your driftspeeder does not show up in the selection screen, check the following steps:

**Make sure the speeder is in the Garage.**

1. Click on your speeder to help locate it in the **Explorer** window.
2. In the **Explorer** window, check that it's inside the **Garage** folder.
3. If not in **Garage**, use **Cut** and **Paste Into** to move it there.

**Check that the speeder has a Body.**

The code in game only loads speeders that have a Body part grouped within its model.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/test-the-speeder/explorer-correct.png)
    

      
No extra models

    

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/test-the-speeder/explorer-wrong.png)
    

      
Extra model that causes issues

    

  

</GridContainer>

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
