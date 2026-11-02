---
title: MDN — `::first-line` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-line
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de8890c76470d0c78a9666ead575e35771c3d04bc52780f90b59ae09728ac926
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 325
---

# MDN — `::first-line` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md) · [`background` CSS property](Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-attachment` CSS property](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md) · [`background-clip` CSS property](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-line) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_first-line/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_first-line/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.first-line`

## Reference text

The **`::first-line`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) applies styles to the first line of a [block container](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md).

[MDN InteractiveExample — CSS Demo: ::first-line](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-line)

```css interactive-example
p::first-line {
  font-size: 1.2rem;
  font-weight: bold;
  text-decoration: underline;
}
```

```html interactive-example
<p>
  In warm ocean waters around the world, you may see a strange sight: A fish
  leaping from the water and soaring dozens of meters before returning to the
  ocean's depths. Early Mediterranean sailors thought these flying fish returned
  to the shore at night to sleep, and therefore called this family of marine
  fish Exocoetidae.
</p>
```

The effects of `::first-line` are limited by the length and content of the first line of text in the element. The length of the first line depends on many factors, including the width of the element, the width of the document, and the font size of the text. `::first-line` has no effect when the first child of the element, which would be the first part of the first line, is an inline block-level element, such as an inline table.

> [!NOTE]
> [Selectors Level 3](https://drafts.csswg.org/selectors-3/#first-line) introduced the double-colon notation (`::`) to distinguish [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) from the single-colon (`:`) [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md). Browsers accept both `::first-line` and `:first-line`, which was introduced in CSS2.

For the purposes of CSS [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md), the `::first-line` pseudo-element is like an inline-level element meaning that in a left-justified first line, the background may not extend all the way to the right margin.

## Allowable properties

Only a small subset of CSS properties can be used with the `::first-line` pseudo-element:

- All font-related properties: [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md), [font-kerning](Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md), [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style), [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md), [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md), [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md), [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md), [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md), [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md), [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md), [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md), [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings), [font-language-override](Web-CSS-Reference-Properties-font-language-override--0ef008fab5.md), [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight), [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), [font-size-adjust](Web-CSS-Reference-Properties-font-size-adjust--fd95e51551.md), [font-stretch](https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch), and [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family)
- All background-related properties: [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md), [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin), [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md), [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md), [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md), [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md), and [background-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/background-blend-mode)
- The [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property
- [word-spacing](Web-CSS-Reference-Properties-word-spacing--59776ec869.md), [letter-spacing](Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md), [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md), [text-transform](Web-CSS-Reference-Properties-text-transform--7f83027f0e.md), and [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md)
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md), [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md), [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md), [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md), and [vertical-align](Web-CSS-Reference-Properties-vertical-align--9e126d3125.md).

## Syntax

```css
::first-line {
  /* ... */
}
```

## Examples

### Styling first line of a paragraph

#### HTML

```html
<p>
  Styles will only be applied to the first line of this paragraph. After that,
  all text will be styled like normal. See what I mean?
</p>

<span>
  The first line of this text will not receive special styling because it is not
  a block-level element.
</span>
```

#### CSS

```css hidden
* {
  font-size: 20px;
  font-family: sans-serif;
}
```

```css
::first-line {
  color: blue;
  font-weight: bold;

  /* WARNING: DO NOT USE THESE */
  /* Many properties are invalid in ::first-line pseudo-elements */
  margin-left: 20px;
  text-indent: 20px;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-line)

### Styling the first line of an SVG text element

In this example, we style the first line of an SVG [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) element using the `::first-line` pseudo-element.

> [!NOTE]
> At time of writing this feature has [limited support](#browser_compatibility).

#### HTML

```html-nolint
<svg viewBox="0 0 320 150">
  <text y="20">Here is an English paragraph
that is broken into multiple lines
in the source code so that it can
be more easily read and edited
in a text editor.
  </text>
</svg>
```

#### CSS

In order to make the SVG `<text>` element wrap to multiple lines, we use the [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md) CSS property. We then select the first line using the `::first-line` pseudo-element.

```css hidden
text {
  font-size: 20px;
  font-family: sans-serif;
}
```

```css
text {
  white-space: break-spaces;
}

text::first-line {
  fill: blue;
  font-weight: bold;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-line)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-line)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-line)

## See also

- [::first-letter](Web-CSS-Reference-Selectors--first-letter--b51f54cb53.md)
- [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)
