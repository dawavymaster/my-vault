---
title: MDN — `text-orientation` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-orientation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6fb98d561d0cfd1a3e3bf1c59ae8569d33519303a919c38a26edd252a65829a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — `text-orientation` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [`direction` CSS property](Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`text-combine-upright` CSS property](Web-CSS-Reference-Properties-text-combine-upright--fc1e237a01.md) · [`unicode-bidi` CSS property](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) · [`writing-mode` CSS property](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-orientation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-orientation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-orientation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.text-orientation`

## Reference text

The **`text-orientation`** [CSS](Web-CSS--2f6ea8623d.md) property sets the orientation of the text characters in a line. It only affects text in vertical mode (when [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) is not `horizontal-tb`). It is useful for controlling the display of languages that use vertical script, and also for making vertical table headers.

[MDN InteractiveExample — CSS Demo: text-orientation](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-orientation)

```css interactive-example-choice
writing-mode: vertical-rl;
text-orientation: mixed;
```

```css interactive-example-choice
writing-mode: vertical-rl;
text-orientation: upright;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    <p>
      In another moment down went Alice after it, never once considering how in
      the world she was to get out again.
    </p>
  </div>
</section>
```

## Syntax

```css
/* Keyword values */
text-orientation: mixed;
text-orientation: upright;
text-orientation: sideways-right;
text-orientation: sideways;
text-orientation: use-glyph-orientation;

/* Global values */
text-orientation: inherit;
text-orientation: initial;
text-orientation: revert;
text-orientation: revert-layer;
text-orientation: unset;
```

### Values

This property is specified as one of the following keyword values:

- `mixed`
  - : Rotates the characters of horizontal scripts 90° clockwise. Lays out the characters of vertical scripts naturally. Default value.
- `upright`
  - : Lays out the characters of horizontal scripts naturally (upright), as well as the glyphs for vertical scripts. Note that this keyword causes all characters to be considered as left-to-right: the used value of [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) is forced to be `ltr`.
- `sideways`
  - : Causes characters to be laid out as they would be horizontally, but with the whole line rotated 90° clockwise.
- `sideways-right`
  - : An alias to `sideways` that is kept for compatibility purposes.
- `use-glyph-orientation`
  - : On SVG elements, this keyword leads to use the value of the deprecated SVG properties `glyph-orientation-vertical` and `glyph-orientation-horizontal`.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-orientation)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-orientation)

## Examples

### HTML

```html
<p>Lorem ipsum dolet semper quisquam.</p>
```

### CSS

```css
p {
  writing-mode: vertical-rl;
  text-orientation: upright;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-orientation)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-orientation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-orientation)

## See also

- The other vertical-script related CSS properties: [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [text-combine-upright](Web-CSS-Reference-Properties-text-combine-upright--fc1e237a01.md), and [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md).
- [CSS Logical properties](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md)
- [Styling vertical text (Chinese, Japanese, Korean and Mongolian)](https://www.w3.org/International/articles/vertical-text/)
- Extensive browsers support test results: <https://w3c.github.io/i18n-tests/results/horizontal-in-vertical.html#text_orientation>
