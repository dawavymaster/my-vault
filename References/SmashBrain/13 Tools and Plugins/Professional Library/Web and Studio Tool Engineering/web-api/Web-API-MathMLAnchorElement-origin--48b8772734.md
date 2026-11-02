---
title: 'MDN — MathMLAnchorElement: origin property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/origin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 144846faf4514f6ce7f3af294da32382a3516018ed992007767e7b6b9d20b54d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
upstream_status:
- experimental
---

# MDN — MathMLAnchorElement: origin property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MathMLAnchorElement](Web-API-MathMLAnchorElement--a5546238a4.md) · [URL: origin property](Web-API-URL-origin--416bc30485.md) · [<a>](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/origin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/origin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/origin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MathMLAnchorElement.origin`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/origin)

The **`origin`** read-only property of the [MathMLAnchorElement](Web-API-MathMLAnchorElement--a5546238a4.md) interface returns a string containing the Unicode serialization of the origin of the [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) element's `href`.

The exact structure varies depending on the type of URL:

- For URLs using the `ftp:`, `http:`, `https:`, `ws:`, and `wss:` schemes, the [protocol](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/protocol) followed by `//`, followed by the [host](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/host). Same as `host`, the [port](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/port) is only included if it's not the default for the protocol.
- For URLs using `file:` scheme, the value is browser dependent.
- For URLs using the `blob:` scheme, the origin of the URL following `blob:`, but only if that URL uses the `http:`, `https:`, or `file:` scheme. For example, `blob:https://mozilla.org` will have `https://mozilla.org`.

For all other cases, the string `"null"` is returned.

See [URL.origin](Web-API-URL-origin--416bc30485.md) for more information.

## Value

A string.

## Examples

### Basic usage

Given this MathML:

```html
<math>
  <a id="myAnchor" href="https://example.com/subsection#examples"> ... </a>
</math>
```

you can get the `origin` of the anchor like this:

```js
const mathAnchor = document.getElementById("myAnchor");
mathAnchor.origin; // returns 'https://example.com'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/origin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/origin)

## See also

- The MathML [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) element
