---
title: 'MDN — MathMLAnchorElement: href property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/href
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ecf9594ff337107172fb7662cd27f40f6ec766ac5fe81830e03d242a006176ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
upstream_status:
- experimental
---

# MDN — MathMLAnchorElement: href property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MathMLAnchorElement](Web-API-MathMLAnchorElement--a5546238a4.md) · [<a>](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/href) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/href/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/href/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MathMLAnchorElement.href`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/href)

The **`href`** property of the [MathMLAnchorElement](Web-API-MathMLAnchorElement--a5546238a4.md) interface is a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) that returns the absolute URL corresponding to the [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) element's `href` attribute (or an empty string if `href` is unset). Setting this property updates the element's `href` attribute to the provided value.

## Value

A string.

- If the `href` attribute is absent, the value is an empty string (`""`).
- If the `href` attribute is present but is not a valid relative or absolute URL, the value is the attribute's value as-is.
- If the `href` attribute is present and is a valid relative or absolute URL, the value is the absolute URL, resolved relative to the document's base URL. The empty string (`""`) is considered a valid relative URL, resolving to the document's base URL.

## Examples

### Basic usage

Given this MathML:

```html
<math>
  <a id="myAnchor" href="https://example.com#examples"> ... </a>
</math>
```

you can get the `href` of the anchor like this:

```js
const mathAnchor = document.getElementById("myAnchor");
mathAnchor.href; // returns 'https://example.com#examples'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/href)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/href)

## See also

- The MathML [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) element
