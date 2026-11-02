---
title: MDN — `text-rendering` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-rendering
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7ef013db35709721b7156de270aa44bcdaf8fec8c62d9c91a469d3f128a21a37
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 604
---

# MDN — `text-rendering` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Drawing text](../web-api/Web-API-Canvas_API-Tutorial-Drawing_text--78ce47e210.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS text decoration](Web-CSS-Guides-Text_decoration--09f979270d.md) · [`text-decoration` CSS property](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) · [`text-decoration-line` CSS property](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) · [`text-decoration-style` CSS property](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-rendering) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-rendering/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-rendering/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.text-rendering`

## Reference text

The **`text-rendering`** [CSS](Web-CSS--2f6ea8623d.md) property provides information to the rendering engine about what to optimize for when rendering text.

The browser makes trade-offs among speed, legibility, and geometric precision.

> [!NOTE]
> The `text-rendering` property is an SVG property that is not defined in any CSS standard. However, Gecko and WebKit browsers let you apply this property to HTML and XML content on Windows, macOS, and Linux.

One very visible effect is `optimizeLegibility`, which enables ligatures (ff, fi, fl, etc.) in text smaller than 20px for some fonts (for example, Microsoft's _Calibri_, _Candara_, _Constantia_, and _Corbel_, or the _DejaVu_ font family).

## Syntax

```css
/* Keyword values */
text-rendering: auto;
text-rendering: optimizeSpeed;
text-rendering: optimizeLegibility;
text-rendering: geometricPrecision;

/* Global values */
text-rendering: inherit;
text-rendering: initial;
text-rendering: revert;
text-rendering: revert-layer;
text-rendering: unset;
```

### Values

- `auto`
  - : The browser makes educated guesses about when to optimize for speed, legibility, and geometric precision while drawing text. For differences in how this value is interpreted by the browser, see the compatibility table.

    The `auto` value is a good default for balancing quality and performance, especially for extended bodies of plain text.

- `optimizeSpeed`
  - : The browser emphasizes rendering speed over legibility and geometric precision when drawing text. It disables kerning and ligatures.

    The `optimizeSpeed` value is preferable in resource-constrained rendering scenarios, such as slow processors or low battery.

- `optimizeLegibility`
  - : The browser emphasizes legibility over rendering speed and geometric precision. This enables kerning and optional ligatures.

    The `optimizeLegibility` value is preferable for texts that are large in size but short in content, such as headers or banners, to enhance their readability. It could also be used for high-quality professional typography such as published articles. It's not recommended for typical articles due to potential performance impacts.

- `geometricPrecision`
  - : The browser emphasizes geometric precision over rendering speed and legibility. Certain aspects of fonts — such as kerning — don't scale linearly. So this value can make text using those fonts look good.

    In SVG, when text is scaled up or down, browsers calculate the final size of the text (which is determined by the specified font size and the applied scale) and request a font of that computed size from the platform's font system. But if you request a font size of, say, 9 with a scale of 140%, the resulting font size of 12.6 doesn't explicitly exist in the font system, so the browser rounds the font size to 12 instead. This results in stair-step scaling of text.

    But the `geometricPrecision` property — when fully supported by the rendering engine — lets you scale your text fluidly. For large scale factors, you might see less-than-beautiful text rendering, but the size is what you would expect—neither rounded up nor down to the nearest font size supported by Windows or Linux.

    The `geometricPrecision` value optimizes neither readability nor performance. It usually makes sense in SVG, where you want your graphic to scale faithfully without distorting the text dimensions.

    > [!NOTE]
    > WebKit precisely applies the specified value, but Gecko treats the value the same as `optimizeLegibility`.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-rendering)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-rendering)

## Examples

### Automatic application of optimizeLegibility

This demonstrates how `optimizeLegibility` is used by browsers automatically when the `font-size` is smaller than `20px`.

#### HTML

```html
<p class="small">LYoWAT - ff fi fl ffl</p>
<p class="big">LYoWAT - ff fi fl ffl</p>
```

#### CSS

```css
.small {
  font:
    19.9px "Constantia",
    "Times New Roman",
    "Georgia",
    "Palatino",
    serif;
}
.big {
  font:
    20px "Constantia",
    "Times New Roman",
    "Georgia",
    "Palatino",
    serif;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-rendering)

### optimizeSpeed vs. optimizeLegibility

This example shows the difference between the appearance of `optimizeSpeed` and `optimizeLegibility` (in your browser; other browsers may vary).

#### HTML

```html
<p class="speed">LYoWAT - ff fi fl ffl</p>
<p class="legibility">LYoWAT - ff fi fl ffl</p>
```

#### CSS

```css
p {
  font:
    1.5em "Constantia",
    "Times New Roman",
    "Georgia",
    "Palatino",
    serif;
}

.speed {
  text-rendering: optimizeSpeed;
}
.legibility {
  text-rendering: optimizeLegibility;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-rendering)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-rendering)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-rendering)

## See also

- [Drawing text in a `<canvas>`](../web-api/Web-API-Canvas_API-Tutorial-Drawing_text--78ce47e210.md)
- [CSS Text Decoration](Web-CSS-Guides-Text_decoration--09f979270d.md) CSS module
- Related CSS properties
  - [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) (and its longhand properties, such as [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md), [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md), and [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md))
  - [text-emphasis](Web-CSS-Reference-Properties-text-emphasis--bc3ba8132d.md) (and its longhand properties, including [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color), [text-emphasis-position](Web-CSS-Reference-Properties-text-emphasis-position--3ded1f672e.md), and [text-emphasis-style](Web-CSS-Reference-Properties-text-emphasis-style--100ef7d291.md))
  - [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
  - [text-transform](Web-CSS-Reference-Properties-text-transform--7f83027f0e.md)

- The [SVG](../web-svg/Web-SVG--08f1599d21.md) [text-rendering](../web-svg/Web-SVG-Reference-Attribute-text-rendering--f02552c883.md) attribute
- [SVG and CSS](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-SVG_and_CSS--c29a83cbd4.md)
