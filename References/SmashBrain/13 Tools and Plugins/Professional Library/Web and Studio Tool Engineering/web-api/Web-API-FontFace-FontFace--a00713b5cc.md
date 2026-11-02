---
title: 'MDN — FontFace: FontFace() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FontFace/FontFace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fff329df8648e7767ca66c1ade36b9a8d901c67df4c2658b61f508ddac0bc38b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 218
---

# MDN — FontFace: FontFace() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FontFace](Web-API-FontFace--fe6f71f7fa.md) · [`@font-face` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) · [`font-display` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) · [`font-stretch` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md) · [`font-style` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/FontFace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontface/fontface/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontface/fontface/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.FontFace.FontFace`

## Reference text

*[worker availability: see upstream page]*

The **`FontFace()`** constructor creates a new [FontFace](Web-API-FontFace--fe6f71f7fa.md) object.

## Syntax

```js-nolint
new FontFace(family, source)
new FontFace(family, source, descriptors)
```

### Parameters

- `family`
  - : Specifies a font family name that can be used to match against this font face when styling elements.

    Takes the same type of values as the [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family) descriptor of [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md).
    This value may also be read and set using the [`FontFace.family`](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/family) property.

- `source`
  - : The font source.
    This can be either:
    - A URL to a font face file.
    - Binary font face data in an [`ArrayBuffer`](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) or a [`TypedArray`](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md).

- `descriptors` *[optional]*
  - : A set of optional descriptors passed as an object.
    It can contain any of the descriptors available for `@font-face`:
    - `ascentOverride`
      - : With an allowable value for [@font-face/ascent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/ascent-override).
    - `descentOverride`
      - : With an allowable value for [@font-face/descent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/descent-override).
    - `display`
      - : With an allowable value for [@font-face/font-display](../web-css/Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md).
    - `featureSettings`
      - : With an allowable value for [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings).
    - `lineGapOverride`
      - : With an allowable value for [@font-face/line-gap-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/line-gap-override).
    - `stretch`
      - : With an allowable value for [@font-face/font-stretch](../web-css/Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md).
    - `style`
      - : With an allowable value for [@font-face/font-style](../web-css/Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md).
    - `unicodeRange`
      - : With an allowable value for [@font-face/unicode-range](../web-css/Web-CSS-Reference-At-rules--font-face-unicode-range--c102ffd251.md).
    - `variationSettings`
      - : With an allowable value for [@font-face/font-variation-settings](../web-css/Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md).
    - `weight`
      - : With an allowable value for [@font-face/font-weight](../web-css/Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md).

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when a descriptor string does not match the grammar of the corresponding [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) descriptor, or the specified binary source cannot be loaded.
    This error results in [FontFace.status](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/status) being set to `error`.

## Examples

```js
async function loadFonts() {
  const font = new FontFace("my-font", 'url("my-font.woff")', {
    style: "normal",
    weight: "400",
    stretch: "condensed",
  });
  // wait for font to be loaded
  await font.load();
  // add font to document
  document.fonts.add(font);
  // enable font with CSS class
  document.body.classList.add("fonts-loaded");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/FontFace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/FontFace)

## See also

- [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md)
