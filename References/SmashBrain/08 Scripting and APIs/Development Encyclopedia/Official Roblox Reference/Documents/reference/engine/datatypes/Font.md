---
title: Font — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Font.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Font.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Font

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Font.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the font used to render text.


Describes the font used to render text. Every font consists of a **font
family**, a **weight** like `FontWeight.Bold`, and a **style** like
[FontStyle.Italic](../enums/FontStyle.md).

Font families are a type of asset, like images or meshes. Each font family
contains a number of font faces, and each face has a different weight and
style.

[Font](Font.md) is used by the [TextLabel.FontFace](../classes/TextLabel.md),
[TextButton.FontFace](../classes/TextButton.md), [TextBox.FontFace](../classes/TextBox.md), and similar properties.
See also [Font](../enums/Font.md) as an older alternative to this datatype that is required
by some methods and properties.

<table size="small">
<thead>
<tr>
  <th width="25%">Name</th>
  <th width="75%">Asset ID / Weights / Appearance</th>
</tr>
</thead>
<tbody>
<tr>
  <td>Accanthis ADF Std</td>
  <td><code>rbxasset://fonts/families/AccanthisADFStd.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Accanthis-ADF-Std.png)</td>
</tr>
<tr>
  <td>Amatic SC</td>
  <td><code>rbxasset://fonts/families/AmaticSC.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Amatic-SC.png)</td>
</tr>
<tr>
  <td>Arimo</td>
  <td><code>rbxasset://fonts/families/Arimo.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Arimo.png)</td>
</tr>
<tr>
  <td>Balthazar</td>
  <td><code>rbxasset://fonts/families/Balthazar.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Balthazar.png)</td>
</tr>
<tr>
  <td>Bangers</td>
  <td><code>rbxasset://fonts/families/Bangers.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Bangers.png)</td>
</tr>
<tr>
  <td>Builder Extended</td>
  <td><code>rbxasset://fonts/families/BuilderExtended.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Builder-Extended.png)</td>
</tr>
<tr>
  <td>Builder Mono</td>
  <td><code>rbxasset://fonts/families/BuilderMono.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Builder-Mono.png)</td>
</tr>
<tr>
  <td>Builder Sans</td>
  <td><code>rbxasset://fonts/families/BuilderSans.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Builder-Sans.png)</td>
</tr>
<tr>
  <td>Comic Neue Angular</td>
  <td><code>rbxasset://fonts/families/ComicNeueAngular.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Comic-Neue-Angular.png)</td>
</tr>
<tr>
  <td>Creepster</td>
  <td><code>rbxasset://fonts/families/Creepster.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Creepster.png)</td>
</tr>
<tr>
  <td>Denk One</td>
  <td><code>rbxasset://fonts/families/DenkOne.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Denk-One.png)</td>
</tr>
<tr>
  <td>Fondamento</td>
  <td><code>rbxasset://fonts/families/Fondamento.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Fondamento.png)</td>
</tr>
<tr>
  <td>Fredoka One</td>
  <td><code>rbxasset://fonts/families/FredokaOne.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Fredoka-One.png)</td>
</tr>
<tr>
  <td>Grenze Gotisch</td>
  <td><code>rbxasset://fonts/families/GrenzeGotisch.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Grenze-Gotisch.png)</td>
</tr>
<tr>
  <td>Guru</td>
  <td><code>rbxasset://fonts/families/Guru.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Guru.png)</td>
</tr>
<tr>
  <td>Highway Gothic</td>
  <td><code>rbxasset://fonts/families/HighwayGothic.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Highway-Gothic.png)</td>
</tr>
<tr>
  <td>Inconsolata</td>
  <td><code>rbxasset://fonts/families/Inconsolata.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Inconsolata.png)</td>
</tr>
<tr>
  <td>Indie Flower</td>
  <td><code>rbxasset://fonts/families/IndieFlower.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Indie-Flower.png)</td>
</tr>
<tr>
  <td>Josefin Sans</td>
  <td><code>rbxasset://fonts/families/JosefinSans.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Josefin-Sans.png)</td>
</tr>
<tr>
  <td>Jura</td>
  <td><code>rbxasset://fonts/families/Jura.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Jura.png)</td>
</tr>
<tr>
  <td>Kalam</td>
  <td><code>rbxasset://fonts/families/Kalam.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Kalam.png)</td>
</tr>
<tr>
  <td>Luckiest Guy</td>
  <td><code>rbxasset://fonts/families/LuckiestGuy.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Luckiest-Guy.png)</td>
</tr>
<tr>
  <td>Merriweather</td>
  <td><code>rbxasset://fonts/families/Merriweather.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Merriweather.png)</td>
</tr>
<tr>
  <td>Michroma</td>
  <td><code>rbxasset://fonts/families/Michroma.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Michroma.png)</td>
</tr>
<tr>
  <td>Montserrat</td>
  <td><code>rbxasset://fonts/families/Montserrat.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Montserrat.png)</td>
</tr>
<tr>
  <td>Nunito</td>
  <td><code>rbxasset://fonts/families/Nunito.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Nunito.png)</td>
</tr>
<tr>
  <td>Oswald</td>
  <td><code>rbxasset://fonts/families/Oswald.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Oswald.png)</td>
</tr>
<tr>
  <td>Patrick Hand</td>
  <td><code>rbxasset://fonts/families/PatrickHand.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Patrick-Hand.png)</td>
</tr>
<tr>
  <td>Permanent Marker</td>
  <td><code>rbxasset://fonts/families/PermanentMarker.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Permanent-Marker.png)</td>
</tr>
<tr>
  <td>Press Start 2P</td>
  <td><code>rbxasset://fonts/families/PressStart2P.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Press-Start-2P.png)</td>
</tr>
<tr>
  <td>Roboto</td>
  <td><code>rbxasset://fonts/families/Roboto.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Roboto.png)</td>
</tr>
<tr>
  <td>Roboto Condensed</td>
  <td><code>rbxasset://fonts/families/RobotoCondensed.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Roboto-Condensed.png)</td>
</tr>
<tr>
  <td>Roboto Mono</td>
  <td><code>rbxasset://fonts/families/RobotoMono.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Roboto-Mono.png)</td>
</tr>
<tr>
  <td>Roman Antique</td>
  <td><code>rbxasset://fonts/families/RomanAntique.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Roman-Antique.png)</td>
</tr>
<tr>
  <td>Sarpanch</td>
  <td><code>rbxasset://fonts/families/Sarpanch.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Sarpanch.png)</td>
</tr>
<tr>
  <td>Source Sans Pro</td>
  <td><code>rbxasset://fonts/families/SourceSansPro.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Source-Sans-Pro.png)</td>
</tr>
<tr>
  <td>Special Elite</td>
  <td><code>rbxasset://fonts/families/SpecialElite.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Special-Elite.png)</td>
</tr>
<tr>
  <td>Titillium Web</td>
  <td><code>rbxasset://fonts/families/TitilliumWeb.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Titillium-Web.png)</td>
</tr>
<tr>
  <td>Ubuntu</td>
  <td><code>rbxasset://fonts/families/Ubuntu.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Ubuntu.png)</td>
</tr>
<tr>
  <td>Zekton</td>
  <td><code>rbxasset://fonts/families/Zekton.json</code>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/datatypes/Font/Zekton.png)</td>
</tr>
</tbody>
</table>


## Constructors

### Font.new

Creates a new [Font](Font.md).


Creates a new [Font](Font.md).


**Parameters**

- family (`Content`): The asset ID for the font family, starting with `rbxasset://` or
`rbxassetid://`.


- weight (`FontWeight`): How thick the text is.


- style (`FontStyle`): Whether the text is normal or italic.


**Code Samples:** ["datatype-Font-new"]

### Font.fromEnum

Creates a [Font](Font.md) from an [Font](../enums/Font.md) value.


Creates a [Font](Font.md) from an [Font](../enums/Font.md) value. Throws an error when
called with [Font.Unknown](../enums/Font.md).

The following table indicates how each [Font](../enums/Font.md) value maps to a font
[Family](Font.md).

<table size="small">
<thead>
<tr>
  <th>Font Enums</th>
  <th>Equivalent Family</th>
</tr>
</thead>
<tbody>
<tr>
  <td><code>Enum.Font.AmaticSC|AmaticSC</code></td>
  <td><code>rbxasset://fonts/families/AmaticSC.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Antique|Antique</code></td>
  <td><code>rbxasset://fonts/families/RomanAntique.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Arcade|Arcade</code></td>
  <td><code>rbxasset://fonts/families/PressStart2P.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Arimo|Arimo</code>, <code>Enum.Font.ArimoBold|ArimoBold</code></td>
  <td><code>rbxasset://fonts/families/Arimo.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Bangers|Bangers</code></td>
  <td><code>rbxasset://fonts/families/Bangers.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Bodoni|Bodoni</code></td>
  <td><code>rbxasset://fonts/families/AccanthisADFStd.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.BuilderSans|BuilderSans</code>, <code>Enum.Font.BuilderSansMedium|BuilderSansMedium</code>, <code>Enum.Font.BuilderSansBold|BuilderSansBold</code>, <code>Enum.Font.BuilderSansExtraBold|BuilderSansExtraBold</code></td>
  <td><code>rbxasset://fonts/families/BuilderSans.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Cartoon|Cartoon</code></td>
  <td><code>rbxasset://fonts/families/ComicNeueAngular.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Code|Code</code></td>
  <td><code>rbxasset://fonts/families/Inconsolata.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Creepster|Creepster</code></td>
  <td><code>rbxasset://fonts/families/Creepster.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.DenkOne|DenkOne</code></td>
  <td><code>rbxasset://fonts/families/DenkOne.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Fantasy|Fantasy</code></td>
  <td><code>rbxasset://fonts/families/Balthazar.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Fondamento|Fondamento</code></td>
  <td><code>rbxasset://fonts/families/Fondamento.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.FredokaOne|FredokaOne</code></td>
  <td><code>rbxasset://fonts/families/FredokaOne.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Garamond|Garamond</code></td>
  <td><code>rbxasset://fonts/families/Guru.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.GrenzeGotisch|GrenzeGotisch</code></td>
  <td><code>rbxasset://fonts/families/GrenzeGotisch.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Highway|Highway</code></td>
  <td><code>rbxasset://fonts/families/HighwayGothic.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.IndieFlower|IndieFlower</code></td>
  <td><code>rbxasset://fonts/families/IndieFlower.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.JosefinSans|JosefinSans</code></td>
  <td><code>rbxasset://fonts/families/JosefinSans.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Jura|Jura</code></td>
  <td><code>rbxasset://fonts/families/Jura.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Kalam|Kalam</code></td>
  <td><code>rbxasset://fonts/families/Kalam.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Legacy|Legacy</code></td>
  <td><code>rbxasset://fonts/families/LegacyArial.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.LuckiestGuy|LuckiestGuy</code></td>
  <td><code>rbxasset://fonts/families/LuckiestGuy.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Merriweather|Merriweather</code></td>
  <td><code>rbxasset://fonts/families/Merriweather.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Michroma|Michroma</code></td>
  <td><code>rbxasset://fonts/families/Michroma.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Nunito|Nunito</code></td>
  <td><code>rbxasset://fonts/families/Nunito.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Oswald|Oswald</code></td>
  <td><code>rbxasset://fonts/families/Oswald.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.PatrickHand|PatrickHand</code></td>
  <td><code>rbxasset://fonts/families/PatrickHand.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.PermanentMarker|PermanentMarker</code></td>
  <td><code>rbxasset://fonts/families/PermanentMarker.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Roboto|Roboto</code></td>
  <td><code>rbxasset://fonts/families/Roboto.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.RobotoCondensed|RobotoCondensed</code></td>
  <td><code>rbxasset://fonts/families/RobotoCondensed.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.RobotoMono|RobotoMono</code></td>
  <td><code>rbxasset://fonts/families/RobotoMono.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Sarpanch|Sarpanch</code></td>
  <td><code>rbxasset://fonts/families/Sarpanch.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.SciFi|SciFi</code></td>
  <td><code>rbxasset://fonts/families/Zekton.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.SourceSans|SourceSans</code>, <code>Enum.Font.SourceSansBold|SourceSansBold</code>, <code>Enum.Font.SourceSansItalic|SourceSansItalic</code>, <code>Enum.Font.SourceSansLight|SourceSansLight</code>, <code>Enum.Font.SourceSansSemibold|SourceSansSemibold</code></td>
  <td><code>rbxasset://fonts/families/SourceSansPro.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.SpecialElite|SpecialElite</code></td>
  <td><code>rbxasset://fonts/families/SpecialElite.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.TitilliumWeb|TitilliumWeb</code></td>
  <td><code>rbxasset://fonts/families/TitilliumWeb.json</code></td>
</tr>
<tr>
  <td><code>Enum.Font.Ubuntu|Ubuntu</code></td>
  <td><code>rbxasset://fonts/families/Ubuntu.json</code></td>
</tr>
</tbody>
</table>


**Parameters**

- font (`Font`): The enum value of the font to use.


**Code Samples:** ["datatype-Font-fromEnum"]

### Font.fromName

Creates a [Font](Font.md) from a name like `FredokaOne`.


This is a convenience method for creating fonts from the content folder.
The name you pass in will be converted into an asset ID like
`rbxasset://fonts/families/BuilderSans.json`.

The name can only contain alphabetical characters, digits, `_`
(underscore), and `-` (hyphen). It can't contain any spaces.


**Parameters**

- name (`string`): The name of the font.


- weight (`FontWeight`): How thick the text is.


- style (`FontStyle`): Whether the text is normal or italic.


**Code Samples:** ["datatype-Font-fromName"]

### Font.fromId

Creates a [Font](Font.md) from a numerical asset ID.


This is a convenience method for creating fonts from an asset ID number.


**Parameters**

- id (`number`): The asset ID of the font as a number.


- weight (`FontWeight`): How thick the text is.


- style (`FontStyle`): Whether the text is normal or italic.


**Code Samples:** ["datatype-Font-fromId"]

## Properties

### Font.Family

The asset ID for the font family.


The asset ID for the font family. These start with either `rbxasset://` or
`rbxassetid://`.


**Type:** Content

### Font.Weight

How thick the text is.


How thick the text is. The default value is `FontWeight.Regular`.

When set, [Font.Bold](Font.md) is updated and becomes `true` if the weight
is `FontWeight.SemiBold` or thicker.


**Type:** FontWeight

### Font.Style

Whether the font is italic.


Whether the font is italic. The default value is [FontStyle.Normal](../enums/FontStyle.md).


**Type:** FontStyle

### Font.Bold

Whether the font is bold.


Whether the font is bold. Sets [Font.Weight](Font.md) to
`FontWeight.Bold` when `true`, or to `FontWeight.Regular`
otherwise.


**Type:** bool

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#font) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
