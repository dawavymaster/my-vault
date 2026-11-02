---
title: MDN — `font-style` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1434d13ef616c4d8aa677b7481018c9bf5fc3a4604553e31757add3b46930574
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 330
---

# MDN — `font-style` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@font-face` CSS at-rule](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) · [`font-display` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) · [`font-stretch` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md) · [`font-variation-settings` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md) · [`font-weight` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-face/font-style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-face/font-style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.font-face.font-style`

## Reference text

The **`font-style`** [CSS](Web-CSS--2f6ea8623d.md) descriptor allows authors to specify font styles for the fonts specified in the [@font-face](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) at-rule.

For a particular font family, authors can download various font faces that correspond to the different styles of the same font family and then use the `font-style` descriptor to explicitly specify the font face's style. The values for this CSS descriptor are the same as that of the corresponding [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style) property.

## Syntax

```css
font-style: normal;
font-style: italic;
font-style: oblique;
font-style: oblique 30deg;
font-style: oblique 30deg 50deg;
```

### Values

- `normal`
  - : Selects the normal version of the font-family.
- `italic`
  - : Specifies that font-face is an italicized version of the normal font.
- `oblique`
  - : Specifies that the font-face is an artificially sloped version of the normal font.
- `oblique` with angle
  - : Selects a font classified as `oblique`, and additionally specifies an angle for the slant of the text.
- `oblique` with angle range
  - : Selects a font classified as `oblique`, and additionally specifies a range of allowable angle for the slant of the text. Note that a range is only supported when the `font-style` is `oblique`; for `font-style: normal` or `italic`, no second value is allowed.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-style)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-style)

## Examples

### Specifying an italic font style

As an example, consider the garamond font family, in its normal form, we get the following result:

```css
@font-face {
  font-family: "garamond";
  src: url("garamond.woff2");
}
```

[Source image: unstyled Garamond](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-style/garamondunstyled.jpg)

The italicized version of this text uses the same glyphs present in the unstyled version, but they are artificially sloped by a few degrees.

[Source image: artificially sloped garamond](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-style/garamondartificialstyle.jpg)

On the other hand, if a true italicized version of the font family exists, we can include it in the `src` descriptor and specify the font style as italic, so that it is clear that the font is italicized. True italics use different glyphs and are a bit different from their upright counterparts, having some unique features and generally have a rounded and calligraphic quality. These fonts are specially created by font designers and are **not** artificially sloped.

```css
@font-face {
  font-family: "garamond";
  src: url("garamond-italic.woff2");
  font-style: italic;
}
```

[Source image: italic garamond](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-style/garamonditalic.jpg)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-style)

## See also

- [font-display](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md)
- [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family)
- [font-stretch](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md)
- [font-weight](Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md)
- [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings)
- [font-variation-settings](Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md)
- [src](Web-CSS-Reference-At-rules--font-face-src--d9b4737fbe.md)
- [unicode-range](Web-CSS-Reference-At-rules--font-face-unicode-range--c102ffd251.md)
