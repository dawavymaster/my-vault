---
title: 'MDN — MathMLAnchorElement: hreflang property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/hreflang
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f1248469146345347a0533f070f8fa754c3401e4d21aafb75e8ca04f6a276a30
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
upstream_status:
- experimental
---

# MDN — MathMLAnchorElement: hreflang property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MathMLAnchorElement](Web-API-MathMLAnchorElement--a5546238a4.md) · [<a>](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/hreflang) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/hreflang/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/hreflang/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MathMLAnchorElement.hreflang`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/hreflang)

The **`hreflang`** property of the [MathMLAnchorElement](Web-API-MathMLAnchorElement--a5546238a4.md) interface is a string that is the language of the linked resource.

It reflects the `hreflang` attribute of the [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) element.

Web browsers and search engines may use this information to understand the language of the linked content better, but they are not required to follow it. The value provided for the `hreflang` attribute must adhere to the [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag) format. If not, it is ignored.

Web browsers do not rely solely on the `hreflang` attribute after fetching the linked resource. Instead, they use language information directly associated with the resource (e.g., through HTTP headers) to determine its language.

## Value

A string that contains a language tag, or the empty string (`""`) if there is no `hreflang` attribute.

## Examples

### Basic usage

Given this MathML:

```html
<math>
  <a id="myAnchor" href="https://example.com#examples" hreflang="en-CA">
    ...
  </a>
</math>
```

you can get the `hreflang` of the anchor like this:

```js
const mathAnchor = document.getElementById("myAnchor");
mathAnchor.hreflang; // returns 'en-CA'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/hreflang)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/hreflang)

## See also

- The MathML [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) element
