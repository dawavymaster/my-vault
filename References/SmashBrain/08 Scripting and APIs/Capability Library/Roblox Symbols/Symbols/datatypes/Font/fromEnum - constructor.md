---
title: Font.fromEnum — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Font/constructors/Font.fromEnum
owner: Font
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Font.yaml
source_sha256: 09fbf18483ff641fc11c32bf56d9b8cd19103aa30fa4e0e423ad81da911d3509
member_sha256: 149c0fbe8bd40e7c2cd1a383af9e245297ee5483fdd8c47260160dafcca24f3d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Font.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Font.fromEnum — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md) · [Owner symbol route](../../../Routes/Datatypes.md#font) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Font.fromEnum(font: Font)
```

Creates a [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md) from an [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Font.md) value.

Creates a [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md) from an [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Font.md) value. Throws an error when
called with [Font.Unknown](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Font.md).

The following table indicates how each [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Font.md) value maps to a font
[Family](Family%20-%20property.md).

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

### Parameters

**font** — `Font`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The enum value of the font to use.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "datatype-Font-fromEnum"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Font.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Font#fromEnum) · [Exact member record](../../../Records/Members/02d20e13d62757bea34d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
