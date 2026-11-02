---
title: Material references — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/material-reference.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/material-reference.md
license: CC-BY-4.0 prose; MIT code samples
---

# Material references

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/material-reference.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

When combining different combinations of metalness and roughness values with your PBR textures, Roblox can render virtually every type of surface with a high level of realism. The following includes various material values for common materials and [clothing examples](#clothing-examples) that you can use when creating your own PBR surfaces.

The following figure illustrates the various base surface types you can achieve with various roughness and metallic values:



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Roughness-Metalness-Matrix.png)



## Common materials

You can use the following material reference values as a baseline for creating your own custom surfaces:

<GridContainer numColumns="4">


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/01_GlossyPlastic.png)

<center>Glossy Plastic
Roughness: `0.1`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/02_MattePlastic.png)

<center>Matte Plastic
Roughness: `0.4`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/03_Rubber.png)

<center>Rubber
Roughness: `0.5`-`0.6`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/04_Latex.png)

<center>Latex
Roughness: `0.0`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/05_GlossyWood.png)

<center>Glossy Wood
Roughness: `0.2`-`0.3`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/06_WornWood.png)

<center>Worn Wood
Roughness: `0.7`-`0.9`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/07_CottonCanvasDenim.png)

<center>Cotton, Canvas, Denim
Roughness: `0.8`-`0.9`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/08_PolyesterNylon.png)

<center>Polyester, Nylon
Roughness: `0.6`-`0.8`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/09_WoolLinen.png)

<center>Wool, Linen
Roughness: `0.9`-`0.96`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/010_SilkSatin.png)

<center>Silk, Satin
Roughness: `0.4`-`0.6`
Metalness: `0.4`-`0.6`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/011_VelvetSuede.png)

<center>Velvet, Suede
Roughness: `0.6`-`0.8`
Metalness: `0.4`-`0.6`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/012_GlossyLeather.png)

<center>Glossy Leather
Roughness: `0.2`-`0.4`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/013_WornLeather.png)

<center>Worn Leather
Roughness: `0.5`-`0.7`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/014_Fur.png)

<center>Fur
Roughness: `0.65`-`0.75`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/015_Scales.png)

<center>Scales
Roughness: `0.5`-`0.6`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/016_Bone.png)

<center>Bone
Roughness: `0.5`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/017_Skin.png)

<center>Skin
Roughness: `0.65`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/018_Wax.png)

<center>Wax
Roughness: `0.38`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/019_Marble.png)

<center>Marble
Roughness: `0.375`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/020_Jade.png)

<center>Jade
Roughness: `0.15`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/021_PaintedMetal.png)

<center>Painted Metal
Roughness: `0.3`
Metalness: `0.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/022_PureMetals.png)

<center>Pure Metals (Gold, Silver, Bronze)
Roughness: `0.2`-`0.3`
Metalness: `1.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/023_WornMetals.png)

<center>Worn Metals
Roughness: `0.2`-`0.4`
Metalness: `1.0`</center>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/024_GlassMirror.png)

<center>Glass Mirror
Roughness: `0.0`
Metalness: `0.1`</center>



</GridContainer>

## Clothing examples

Layered clothing can take advantage of PBR textures to achieve realistic and visually popping cosmetics for avatar characters. Use the following reference examples to compare how various material values are used to achieve a certain cosmetic effect and its comparable real-time rendering in Substance Painter and Roblox Studio:

<table>
<thead>
  <tr>
    <th><center>Substance Painter render</center></th>
    <th><center>Roblox Studio render</center></th>
    <th>Material values</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Leather-Jacket-Sp.png)</td>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Leather-Jacket-St.png)</td>
    <td>**Leather fabric:**

    Roughness: 0.62 

    Metalness: 0.0


    **Brass zipper:**

    Roughness: 0.25

    Metalness: 1.0
</td>
</tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Gold-Puffy-Jacket-Sp.png)</td>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Gold-Puffy-Jacket-St.png)</td>
    <td>**Metallic puffer fabric:**

    Roughness: 0.62 

    Metalness: 1.0


    **Brass zipper and buttons:**

    Roughness: 0.482

    Metalness: 1.0


    **Fur hood:**

    Roughness: 0.75

    Metalness: 0.0


    **Cotton band:**

    Roughness: 0.8

    Metalness: 0.0
</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Green-Jacket-Sp.png)</td>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Green-Jacket-St.png)</td>
    <td>**Silk fabric:**

    Roughness: 0.52 

    Metalness: 0.3


    **Steel zipper and buttons:**

    Roughness: 0.25

    Metalness: 1.0


    **Cotton band:**

    Roughness: 0.9

    Metalness: 0.0

</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Denim-Jacket-Sp.png)</td>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Denim-Jacket-St.png)</td>
    <td>**Denim fabric:**

    Roughness: 0.9 

    Metalness: 0.0


    **Tarnished steel buttons:**

    Roughness: 0.33

    Metalness: 1.0
</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
