---
title: Translate dynamic content — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/localization/translate-dynamic-content.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/localization/translate-dynamic-content.md
license: CC-BY-4.0 prose; MIT code samples
---

# Translate dynamic content

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/localization/translate-dynamic-content.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

You can use **parameters** in your [localization table](manual-translations.md#cloud-localization-table) when only
part of the displayed string requires translation, such as localizing a
unit of measurement after a number value, referencing a username, or
displaying time and date.

<GridContainer numColumns="3">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Dynamic-Content-Example-A.jpg)
    
Displaying an amount of in-game items.

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Dynamic-Content-Example-B.jpg)
    
Showing a player's Roblox username in a message.

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Dynamic-Content-Example-C.jpg)
    
Displaying a high score using localized separators.

  

</GridContainer>

Parameters consist of a **parameter value** and an optional **format specifier** enclosed in braces.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Parameter-Diagram.png)

In the following example, a game has the following entries in its localization table:

<table>
<thead>
  <tr>
    <th>Source</th>
    <th>es</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Hello &#123;Player_Name}!</td>
    <td>Hola &#123;Player_Name}!</td>
  </tr>
  <tr>
    <td>My name is &#123;NPC_Name}</td>
    <td>Me llamo &#123;NPC_Name}</td>
  </tr>
</tbody>
</table>

If a user has their locale set to **es**, the translation output would be as follows:

<table>
<thead>
  <tr>
    <th>Original in-game text</th>
    <th>Spanish translation</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Hello new_storm!</td>
    <td>Hola new_storm!</td>
  </tr>
  <tr>
    <td>My name is Diva Dragonslayer</td>
    <td>Me llamo Diva Dragonslayer</td>
  </tr>
</tbody>
</table>

In some cases, you may want to use format specifiers to control how the parameter value is formatted in the localized string.

The available format specifiers are as follows:

<table>
<thead>
  <tr>
    <th>Specifier</th>
    <th>Type</th>
    <th>Description</th>
    <th>Example output</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>int</td>
    <td>number</td>
    <td>Integer with optional negative sign; no thousand separators.	</td>
    <td>1234</td>
  </tr>
  <tr>
    <td>fixed</td>
    <td>number</td>
    <td>Two decimals with decimal indicator, optional negative sign, and no thousand separators.	</td>
    <td>1234.50
1234,50</td>
  </tr>
  <tr>
    <td>num</td>
    <td>number</td>
    <td>Two decimals with decimal indicator, optional negative sign, and thousand separators.</td>
    <td>1,234.50
1234,50 </td>
  </tr>
  <tr>
    <td>HEX</td>
    <td>number</td>
    <td>Integer converted to hex; negative is converted to 64-bit two's complement.	</td>
    <td>3FF</td>
  </tr>
  <tr>
    <td>hex</td>
    <td>number</td>
    <td>Same as HEX, but lowercase.</td>
    <td>3ff</td>
  </tr>
  <tr>
    <td>datetime</td>
    <td>number</td>
    <td>UTC timestamp as a number to universal user-readable format.</td>
    <td>2017-10-10 13:38:10</td>
  </tr>
  <tr>
    <td>iso8601</td>
    <td>number</td>
    <td>UTC timestamp as a number to ISO-8601 format UTC time.</td>
    <td>2017-10-12T22:02:38Z</td>
  </tr>
  <tr>
    <td>shorttime</td>
    <td>number</td>
    <td>UTC timestamp to local "hour:minute" format.	</td>
    <td>1:45 PM
13:45</td>
  </tr>
  <tr>
    <td>shortdatetime</td>
    <td>number</td>
    <td>UTC timestamp to general date+time pattern with short time.</td>
    <td>10/10/2017 1:45 PM</td>
  </tr>
  <tr>
    <td>shortdate</td>
    <td>number</td>
    <td>UTC timestamp to short date pattern.</td>
    <td>10/10/2017
2017-10-10</td>
  </tr>
  <tr>
    <td>translate</td>
    <td>string</td>
    <td>Looks for a literal <b>Source</b> string match in the localization table and uses available locale translation.</td>
    <td></td>
  </tr>
</tbody>
</table>

## Translate substrings

Use the **translate** specifier when requiring a direct translation from your localization table. The localization will search for an exact match of the parameter in the Source column of your localization table.

In the following example, a game has the following rows in its localization table:

<table>
<thead>
  <tr>
    <th>Source</th>
    <th>es</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>I am from &#123;Place_Name:translate}.</td>
    <td>Soy de &#123;Place_Name:translate}.</td>
  </tr>
  <tr>
    <td>Brazil</td>
    <td>Brasil</td>
  </tr>
  <tr>
    <td>London</td>
    <td>Londres</td>
  </tr>
  <tr>
    <td>Germany</td>
    <td>Alemania</td>
  </tr>
</tbody>
</table>

If a user has their locale set to 'es', the translation output displays as follows:

<table>
<thead>
  <tr>
    <th>Original in-game text</th>
    <th>Spanish translation</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>I am from Brazil.</td>
    <td>Soy de Brasil.</td>
  </tr>
  <tr>
    <td>I am from London.</td>
    <td>Soy de Londres.</td>
  </tr>
  <tr>
    <td>I am from Germany.</td>
    <td>Soy de Alemania.</td>
  </tr>
</tbody>
</table>

## Translate with numbers

You can use a specifier to format your numerical values to match the context within your game.

In the following example, a game has the following number related entries in their localization table:

<table>
<thead>
  <tr>
    <th>Source</th>
    <th>es</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>&#123;race_time:fixed} seconds	</td>
    <td>&#123;race_time:fixed} segundos	</td>
  </tr>
  <tr>
    <td>&#36;&#123;1:num} cash and &#123;2:int} jewels	</td>
    <td>&#36;&#123;1:num} dinero y &#123;2:int} joyas	</td>
  </tr>
</tbody>
</table>

If a user has their locale set to **es**, the translation output displays as follows:

<table>
<thead>
  <tr>
    <th>Original in-game text</th>
    <th>Spanish translation</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>75.202844 seconds</td>
    <td>75,20 segundos</td>
  </tr>
  <tr>
    <td>&#36;2500.5 cash and 99.8 jewels</td>
    <td>&#36;2.500,50 dinero y 100 joyas</td>
  </tr>
</tbody>
</table>



When using multiple parameters on a single entry, you must use either all strings or all numbers for parameter specifiers.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
