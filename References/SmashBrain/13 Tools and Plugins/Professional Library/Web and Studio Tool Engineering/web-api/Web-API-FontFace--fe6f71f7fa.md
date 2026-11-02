---
title: MDN — FontFace
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FontFace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9d632887a477e8ce70ff790f980fe587bfb14f54f5caf9a53e293550cb502aad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 481
---

# MDN — FontFace

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Font Loading API](Web-API-CSS_Font_Loading_API--c0c5f82278.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FontFace: FontFace() constructor](Web-API-FontFace-FontFace--a00713b5cc.md) · [FontFace: display property](Web-API-FontFace-display--09a8a62a78.md) · [FontFaceSet](Web-API-FontFaceSet--82dc585964.md) · [`@font-face` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FontFace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontface/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontface/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FontFace`

## Reference text

*[worker availability: see upstream page]*

The **`FontFace`** interface of the [CSS Font Loading API](Web-API-CSS_Font_Loading_API--c0c5f82278.md) represents a single usable font face.

This interface defines the source of a font face, either a URL to an external resource or a buffer, and font properties such as `style`, `weight`, and so on.
For URL font sources it allows authors to trigger when the remote font is fetched and loaded, and to track loading status.

## Constructor

- [FontFace()](Web-API-FontFace-FontFace--a00713b5cc.md)
  - : Constructs and returns a new `FontFace` object, built from an external resource described by a URL or from an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md).

## Instance properties

- [FontFace.ascentOverride](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/ascentOverride)
  - : A string that retrieves or sets the _ascent metric_ of the font. It is equivalent to the [ascent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/ascent-override) descriptor.
- [FontFace.descentOverride](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/descentOverride)
  - : A string that retrieves or sets the _descent metric_ of the font. It is equivalent to the [descent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/descent-override) descriptor.
- [FontFace.display](Web-API-FontFace-display--09a8a62a78.md)
  - : A string that determines how a font face is displayed based on whether and when it is downloaded and ready to use.
- [FontFace.family](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/family)
  - : A string that retrieves or sets the _family_ of the font. It is equivalent to the [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family) descriptor.
- [FontFace.featureSettings](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/featureSettings)
  - : A string that retrieves or sets infrequently used font features that are not available from a font's variant properties. It is equivalent to the CSS [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings) property.
- [FontFace.lineGapOverride](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/lineGapOverride)
  - : A string that retrieves or sets the _line-gap metric_ of the font. It is equivalent to the [line-gap-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/line-gap-override) descriptor.
- [FontFace.loaded](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/loaded) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the current `FontFace` object when the font specified in the object's constructor is done loading or rejects with a `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md).
- [FontFace.status](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/status) *[read-only]*
  - : Returns an enumerated value indicating the status of the font, one of `"unloaded"`, `"loading"`, `"loaded"`, or `"error"`.
- [FontFace.stretch](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/stretch)
  - : A string that retrieves or sets how the font _stretches_. It is equivalent to the [font-stretch](../web-css/Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md) descriptor.
- [FontFace.style](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/style)
  - : A string that retrieves or sets the _style_ of the font. It is equivalent to the [font-style](../web-css/Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md) descriptor.
- [FontFace.unicodeRange](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/unicodeRange)
  - : A string that retrieves or sets the _range of unicode code points_ encompassing the font. It is equivalent to the [unicode-range](../web-css/Web-CSS-Reference-At-rules--font-face-unicode-range--c102ffd251.md) descriptor.
- [FontFace.variant](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/variant) [Upstream template: non-standard_inline]
  - : A string that retrieves or sets the _variant_ of the font.
- [FontFace.variationSettings](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/variationSettings)
  - : A string that retrieves or sets the _variation settings_ of the font. It is equivalent to the [font-variation-settings](../web-css/Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md) descriptor.
- [FontFace.weight](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/weight)
  - : A string that contains the _weight_ of the font. It is equivalent to the [font-weight](../web-css/Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md) descriptor.
- [FontFace.load()](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/load)
  - : Loads a font based on current object's constructor-passed requirements, including a location or source buffer, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the current FontFace object.

## Examples

The code below defines a font face using data at the URL "my-font.woff" with a few font descriptors.
Just to show how it works, we then define the `stretch` descriptor using a property.

```js
// Define a FontFace
const font = new FontFace("my-font", 'url("my-font.woff")', {
  style: "italic",
  weight: "400",
});

font.stretch = "condensed";
```

Next we load the font using [FontFace.load()](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/load) and use the returned promise to track completion or report an error.

```js
// Load the font
font.load().then(
  () => {
    // Resolved - add font to document.fonts
  },
  (err) => {
    console.error(err);
  },
);
```

To actually _use_ the font we will need to add it to a [FontFaceSet](Web-API-FontFaceSet--82dc585964.md).
We could do that before or after loading the font.

For additional examples see [CSS Font Loading API > Examples](Web-API-CSS_Font_Loading_API--c0c5f82278.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFace)

## See also

- [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md)
