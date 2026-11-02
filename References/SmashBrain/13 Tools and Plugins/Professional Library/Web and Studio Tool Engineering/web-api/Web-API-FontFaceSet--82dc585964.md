---
title: MDN — FontFaceSet
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e8e83cf5f1a7a32ed6f14d8acc521829b002a2a6ec740d509f1c4a6198af516a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — FontFaceSet

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Font Loading API](Web-API-CSS_Font_Loading_API--c0c5f82278.md) · [FontFace](Web-API-FontFace--fe6f71f7fa.md) · [FontFaceSet: check() method](Web-API-FontFaceSet-check--d6cf24f14f.md) · [Web Workers API](Web-API-Web_Workers_API--375311b38e.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontfaceset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontfaceset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FontFaceSet`

## Reference text

*[worker availability: see upstream page]*

The **`FontFaceSet`** interface of the [CSS Font Loading API](Web-API-CSS_Font_Loading_API--c0c5f82278.md) manages the loading of font-faces and querying of their download status.

A `FontFaceSet` instance is a [`Set`-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) that can hold an ordered set of [FontFace](Web-API-FontFace--fe6f71f7fa.md) objects.

This property is available as [Document.fonts](https://developer.mozilla.org/en-US/docs/Web/API/Document/fonts), or `self.fonts` in [web workers](Web-API-Web_Workers_API--375311b38e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet)

## Instance properties

- [FontFaceSet.status](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/status) *[read-only]*
  - : Indicates the font-face's loading status. It will be one of `'loading'` or `'loaded'`.
- [FontFaceSet.ready](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/ready) *[read-only]*
  - : [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves once font loading and layout operations have completed.
- [FontFaceSet.size](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/size) *[read-only]*
  - : Returns the number of values in the `FontFaceSet`.

### Events

- [loading](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/loading_event)
  - : Fires when a font-face set has started loading.
- [loadingdone](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/loadingdone_event)
  - : Fires when a font face set has finished loading.
- [loadingerror](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/loadingerror_event)
  - : Fires when an error occurred while loading a font-face set.

## Instance methods

- [FontFaceSet.add()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/add)
  - : Adds a font to the font set.
- [FontFaceSet.check()](Web-API-FontFaceSet-check--d6cf24f14f.md)
  - : A boolean value that indicates whether a font is loaded, but doesn't initiate a load when it isn't.
- [FontFaceSet.clear()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/clear)
  - : Removes all manually-added fonts from the font set. [CSS-connected](https://drafts.csswg.org/css-font-loading-3/#css-connected) fonts are unaffected.
- [FontFaceSet.delete()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/delete)
  - : Removes a manually-added font from the font set. [CSS-connected](https://drafts.csswg.org/css-font-loading-3/#css-connected) fonts are unaffected.
- [FontFaceSet.entries()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/entries)
  - : Returns a new iterator with the values for each element in the `FontFaceSet` in insertion order.
- [FontFaceSet.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/forEach)
  - : Executes a provided function for each value in the `FontFaceSet` object.
- [FontFaceSet.has()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/has)
  - : Returns a [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) asserting whether an element is present with the given value.
- [FontFaceSet.keys()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/keys)
  - : An alias for [FontFaceSet.values()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/values).
- [FontFaceSet.load()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/load)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to a list of font-faces for a requested font.
- [FontFaceSet.values()](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/values)
  - : Returns a new iterator object that yields the values for each element in the `FontFaceSet` object in insertion order.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet)
