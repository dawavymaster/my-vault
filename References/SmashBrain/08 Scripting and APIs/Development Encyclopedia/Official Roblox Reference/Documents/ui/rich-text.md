---
title: Rich text markup — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/rich-text.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/rich-text.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rich text markup

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/rich-text.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

UI **rich text** utilizes simple markup tags to style sections of a string in bold, italics, underline, fill color, stroke variations, and more. You can apply styling tags to [TextLabel](../reference/engine/classes/TextLabel.md), [TextButton](../reference/engine/classes/TextButton.md), and [TextBox](../reference/engine/classes/TextBox.md) objects.

## Enable rich text

You must enable rich text on a per-object basis through its **RichText** property in the [Properties](../studio/properties.md) window, or by setting the property to `true` in a [LocalScript](../reference/engine/classes/LocalScript.md).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Enable-Rich-Text.png)

```lua highlight="2"
local title = Instance.new("TextLabel")
title.RichText = true

title.Text = "Use a <b>bold title</b>"
```



When editing an object's **Text** property in Studio, toggling the **RichText** checkbox in the [Properties](../studio/properties.md) window displays the text string as a final render. This is useful for identifying and correcting mistakes in any [supported tags](#supported-tags).





<a href="../production/localization/index.md">Localizing</a> a game to support other languages removes rich text formatting tags. To ensure formatting appears in other languages, re-apply the tags manually to your localized strings.



## Supported tags

Rich text tags are similar to XML/HTML tags and you must include both an opening and closing tag around the formatted text.

`<b>Formatted text</b>`

You can also nest tags inside each other as long as you close them in the reverse order of how you opened them.

`<b><i><u>Formatted text</u></i></b>`

### Font color

`<font color=""> </font>`

<blockquote>
`I want the <font color="#FF7800">orange</font> candy.`

`I want the <font color="rgb(255,125,0)">orange</font> candy.`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Color.png)
</blockquote>

### Font size

`<font size=""> </font>`

<blockquote>
`<font size="40">This is big.</font> <font size="20">This is small.</font>`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Size.png)
</blockquote>

### Font face

`<font face=""> </font>`

<blockquote>
`<font face="Michroma">This is Michroma face.</font>`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Font-Face.png)
</blockquote>


Font face/family names are listed on the [Font](../reference/engine/datatypes/Font.md) enum reference page.



### Font family

`<font family=""> </font>`

<blockquote>
`<font family="rbxasset://fonts/families/Michroma.json">This is Michroma face.</font>`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Font-Face.png)
</blockquote>


Font face/family names are listed on the [Font](../reference/engine/datatypes/Font.md) enum reference page.



### Font weight

`<font weight=""> </font>`

<blockquote>
`This is normal. <font weight="heavy">This is heavy.</font>`

`This is normal. <font weight="900">This is heavy.</font>`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Weight.png)
</blockquote>


Font weight can be a case-insensitive string name including `Thin`, `ExtraLight`, `Light`, `Regular`, `Medium`, `SemiBold`, `Bold`, `ExtraBold`, or `Heavy`; it can also be a number in factors of 100 between `100` and `900`.



### Font transparency

`<font transparency=""> </font>`

<blockquote>
`Text at <font transparency="0.5">50% transparency</font>.`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Transparency.png)
</blockquote>

### Stroke

`<stroke> </stroke>`

<table size="small">
<thead>
	<tr>
		<th>Parameter</th>
		<th>Equivalent Property</th>
		<th>Example Values</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`color`</td>
		<td>[UIStroke.Color](../reference/engine/classes/UIStroke.md)</td>
		<td>`"rgb(255,125,0)"`, `"#FF7800"`</td>
	</tr>
	<tr>
		<td>`thickness` or `th`</td>
		<td>[UIStroke.Thickness](../reference/engine/classes/UIStroke.md)</td>
		<td>`"1"`, `"4"`, `"0.5"`</td>
	</tr>
	<tr>
		<td>`transparency` or `tr`</td>
		<td>[UIStroke.Transparency](../reference/engine/classes/UIStroke.md)</td>
		<td>`"0"`, `"0.5"`, `"1"`</td>
	</tr>
	<tr>
		<td>`joins`</td>
		<td>[UIStroke.LineJoinMode](../reference/engine/classes/UIStroke.md)</td>
		<td>`"round"`, `"bevel"`, `"miter"`</td>
	</tr>
	<tr>
		<td>`sizing`</td>
		<td>[UIStroke.StrokeSizingMode](../reference/engine/classes/UIStroke.md)</td>
		<td>`"fixed"`, `"scaled"`</td>
	</tr>
</tbody>
</table>

<blockquote>
`You won <stroke color="#00A2FF" thickness="2" transparency="0.25" joins="miter">25 gems</stroke>.`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Stroke.png)
</blockquote>



See [UI appearance modifiers](appearance-modifiers.md#stroke) for details on `<stroke>` tag parameters such as `thickness` and `joins`.



### Bold

`<b> </b>`

<blockquote>
`Text in <b>bold</b>.`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Bold.png)
</blockquote>

### Italic

`<i> </i>`

<blockquote>
`Text <i>italicized</i>.`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Italic.png)
</blockquote>

### Underline

`<u> </u>`

<blockquote>
`Text <u>underlined</u>.`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Underline.png)
</blockquote>

### Strikethrough

`<s> </s>`

<blockquote>
`Text with <s>strikethrough</s> applied.`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Strikethrough.png)
</blockquote>

### Line break

`
`

<blockquote>
`New line occurs after this sentence.
Next sentence...`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Line-Break.png)
</blockquote>

### Uppercase

`<uppercase> </uppercase>`
`<uc> </uc>`

<blockquote>
`<uppercase>Uppercase</uppercase> makes words read loudly!`

`<uc>Uppercase</uc> makes words read loudly!`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Uppercase.png)
</blockquote>

### Small caps

`<smallcaps> </smallcaps>`
`<sc> </sc>`

<blockquote>
`My name is <smallcaps>Diva Dragonslayer</smallcaps>.`

`My name is <sc>Diva Dragonslayer</sc>.`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Small-Caps.png)
</blockquote>

### Mark

`<mark> </mark>`

<blockquote>
`Text <mark color="#009966" transparency="0">highlighted</mark>.`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Highlighted.png)
</blockquote>

### Comment

``

<blockquote>
`After this is a comment... and now more text...`
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/rich-text/Example-Comment.png)
</blockquote>

## Escape forms

If you want to render certain characters like `<` or `>` and exempt them from consideration as part of rich text tags, you can write them in their **escape form**.

<table>
<thead>
  <tr>
    <th>Character</th>
    <th>Escape</th>
    <th>Example</th>
    <th>Result</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>`<`</td>
    <td>`&lt;`</td>
    <td>`10 &lt; 100`</td>
    <td>10 &lt; 100</td>
  </tr>
  <tr>
    <td>`>`</td>
    <td>`&gt;`</td>
    <td>`100 &gt; 10`</td>
    <td>100 &gt; 10</td>
  </tr>
  <tr>
    <td>`"`</td>
    <td>`&quot;`</td>
    <td>`Meet &quot;Diva Dragonslayer&quot;`</td>
    <td>Meet "Diva Dragonslayer"</td>
  </tr>
  <tr>
    <td>`'`</td>
    <td>`&apos;`</td>
    <td>`Diva&apos;s pet is a falcon!`</td>
    <td>Diva's pet is a falcon!</td>
  </tr>
  <tr>
    <td>`&`</td>
    <td>`&amp;`</td>
    <td>`Render another escape form <b>&amp;lt;</b> by escaping an ampersand`</td>
    <td>Render another escape form **&amp;lt;** by escaping an ampersand</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
