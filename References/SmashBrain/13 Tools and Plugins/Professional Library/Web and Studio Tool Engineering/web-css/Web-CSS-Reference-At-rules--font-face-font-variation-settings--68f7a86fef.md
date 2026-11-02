---
title: MDN — `font-variation-settings` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-variation-settings
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 89595f9805a5ad170f9e28c385c56e0832c554b84db130467bac8f24030d80d7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — `font-variation-settings` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@font-face` CSS at-rule](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) · [`font-display` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) · [`font-stretch` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md) · [`font-style` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md) · [`font-weight` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-variation-settings) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-face/font-variation-settings/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-face/font-variation-settings/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.font-face.font-variation-settings`

## Reference text

The **`font-variation-settings`** [CSS](Web-CSS--2f6ea8623d.md) descriptor allows authors to specify low-level OpenType or TrueType font variations in the [@font-face](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) at-rule. The values for this descriptor are the same as the [font-variation-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings) property, except for the global keyword values.

Since this descriptor sets variation values on the font object in the `@font-face` at-rule and not on an entire element, only some glyphs in an element may be rendered using this descriptor.

## Syntax

```css
/* Use the default settings */
font-variation-settings: normal;

/* Set values for OpenType axis names */
font-variation-settings: "xhgt" 0.7;
```

### Values

- `normal`
  - : Text is laid out using default settings.
- `<string> <number>`
  - : When rendering text, the list of OpenType axis names is passed to the text layout engine to enable or disable font features. Each setting is always a [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md) of 4 [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters, followed by a [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) indicating the axis value. If the `<string>` has more or fewer characters or contains characters outside the U+20 - U+7E code point range, the whole property is invalid. The `<number>` can be fractional or negative.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-variation-settings)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-variation-settings)

## Examples

### Setting font weight and stretch in a @font-face rule

```css
@font-face {
  font-family: "OpenTypeFont";
  src: url("open_type_font.woff2") format("woff2");
  font-weight: normal;
  font-style: normal;
  font-variation-settings:
    "wght" 400,
    "wdth" 300;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-variation-settings)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-variation-settings)

## See also

- Other `@font-face` descriptors: [font-display](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md), [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family), [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings), [font-stretch](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md), [font-style](Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md), [font-weight](Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md), [src](Web-CSS-Reference-At-rules--font-face-src--d9b4737fbe.md), [unicode-range](Web-CSS-Reference-At-rules--font-face-unicode-range--c102ffd251.md)
- Related font properties: [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings), [font-variation-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings)
