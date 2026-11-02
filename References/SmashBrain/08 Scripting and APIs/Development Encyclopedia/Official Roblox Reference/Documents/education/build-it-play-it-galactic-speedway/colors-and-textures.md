---
title: Colors and textures — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-galactic-speedway/colors-and-textures.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-galactic-speedway/colors-and-textures.md
license: CC-BY-4.0 prose; MIT code samples
---

# Colors and textures

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-galactic-speedway/colors-and-textures.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/colored-ships.jpeg)

Give your driftspeeders a new paint job with updated texture files. Your speeders can now be stylishly jade, rusty orange, or even a classic blue.

## Download a texture

To change the texture of your driftspeeder, start by downloading one or more of the textures below.

<table>
  <tr>
    <td width="33%">
      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/speeder-rust.png)

      <a href="../../assets/education/build-it-play-it-galactic-speedway/colors-and-textures/speeder-rust.png">
      <Button variant="contained">Rust Orange</Button>
      </a>
    </td>
    <td width="33%">
      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/speeder-teal.png)

      <a href="../../assets/education/build-it-play-it-galactic-speedway/colors-and-textures/speeder-teal.png">
      <Button variant="contained">Galactic Jade</Button>
      </a>
    </td>
    <td width="33%">
      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/speeder-blue.png)

      <a href="../../assets/education/build-it-play-it-galactic-speedway/colors-and-textures/speeder-blue.png">
      <Button variant="contained">Classic Cobalt</Button>
      </a>
    </td>

  </tr>
</table>



<AlertTitle>Creating your own textures</AlertTitle>
Make your own designs by bringing any one of these textures into a tool like [Photoshop](https://www.adobe.com/products/photoshop) (paid) or [Krita](https://krita.org/) (open-source). Try variations like changing the color or adding new designs.



## Import a texture

To use textures, they must be imported into your game. Make sure your game has been published before moving on.

1. To find the texture import option, select a **part** in your driftspeeder model. Do this by selecting the speeder and expanding it in the Explorer.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/body-highlighted.png)

2. In the **Properties**, click the box next to **TextureID**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/callout-textureid.jpeg)

3. To upload a new texture, click **Add Image**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/add-image.png)

   

   If you can't see the Add Image button, make sure that your game has been published.
   


4. Click **Choose File** and pick a downloaded texture.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/choose-file.png)

5. Finish by clicking **Create**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/choose-create.png)
   You should see the updated texture on the ship. Continue to customize your speeder by adding more textures.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/original-texture.jpeg)
    
Original texture

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/new-texture.jpeg)
    
With new texture

  

</GridContainer>



<AlertTitle>Changing multiple textures at a time</AlertTitle>
Select multiple parts in the Explorer and follow the same process of changing a single part's texture.

- **Select Individual Parts**: <kbd>Ctrl</kbd>‑click or <kbd>⌘</kbd>‑click

- **Selecting Groups**: Click on one part. Then, <kbd>Shift</kbd>‑click on a part below to select all parts between them.




## Take the challenge

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-galactic-speedway/colors-and-textures/scrapper-backpack.jpeg)

Test your knowledge to earn the **Scrappers Backpack** avatar item and **As Many Colors as Stars** badge by clicking the button below to open a Roblox quiz game.

<a href="https://www.roblox.com/games/4201429814/Roblox-Creator-Challenge">
<Button variant="contained">Play Quiz Game</Button>
</a>

Once you're done, be sure to **follow** the game to get updates on when **new prizes** and lessons come out!

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
