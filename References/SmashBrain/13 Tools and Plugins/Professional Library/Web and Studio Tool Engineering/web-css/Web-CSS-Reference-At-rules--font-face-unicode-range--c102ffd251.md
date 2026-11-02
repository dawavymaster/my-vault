---
title: MDN — `unicode-range` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 521019091c01d12792093fac76db26f3fb129e7fd400cb20996c979e75c85915
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 347
---

# MDN — `unicode-range` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@font-face` CSS at-rule](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) · [`font-display` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) · [`font-stretch` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md) · [`font-style` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md) · [`font-variation-settings` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-face/unicode-range/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-face/unicode-range/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.font-face.unicode-range`

## Reference text

The **`unicode-range`** [CSS](Web-CSS--2f6ea8623d.md) descriptor sets the specific range of characters to be used from a font defined using the [@font-face](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) at-rule and made available for use on the current page. If the page doesn't use any character in this range, the font is not downloaded; if it uses at least one, the whole font is downloaded.

## Syntax

```css
/* <unicode-range> values */
unicode-range: U+26; /* single code point */
unicode-range: U+0-7F;
unicode-range: U+0025-00FF; /* code point range */
unicode-range: U+4??; /* wildcard range */
unicode-range: U+0025-00FF, U+4??; /* multiple values */
```

### Values

- **_single code point_**
  - : A single Unicode character code point, for example `U+26`.
- **_code point range_**
  - : A range of Unicode code points. So for example, `U+0025-00FF` means _include all characters in the range `U+0025` to `U+00FF`_.
- **_wildcard range_**
  - : A range of Unicode code points containing wildcard characters, that is using the `'?'` character, so for example `U+4??` means _include all characters in the range `U+400` to `U+4FF`_.

## Description

The purpose of this descriptor is to allow the font resources to be segmented so that a browser only needs to download the font resource needed for the text content of a particular page. For example, a site with many localizations could provide separate font resources for English, Greek and Japanese. For users viewing the English version of a page, the font resources for Greek and Japanese fonts wouldn't need to be downloaded, saving bandwidth.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)

## Examples

### Using a different font for a single character

In this example, we create a single [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element, with a text string that includes an ampersand that we want to style with a different font. To make it obvious, we will use a sans-serif font, _Helvetica_, for the text, and a serif font, _Times New Roman_, for the ampersand.

In the CSS we are in effect defining a completely separate [@font-face](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) that only includes a single character in it, meaning that only this character will be styled with this font. We could also have done this by wrapping the ampersand in a [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) and applying a different font just to that, but that is an extra element and rule set.

#### HTML

```html
<div>Me & You = Us</div>
```

#### CSS

```css
@font-face {
  font-family: "Ampersand";
  src: local("Times New Roman");
  unicode-range: U+26;
}

div {
  font-size: 4em;
  font-family: "Ampersand", "Helvetica", sans-serif;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)

## See also

- [font-display](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md)
- [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family)
- [font-stretch](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md)
- [font-style](Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md)
- [font-weight](Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md)
- [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings)
- [font-variation-settings](Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md)
- [src](Web-CSS-Reference-At-rules--font-face-src--d9b4737fbe.md)
