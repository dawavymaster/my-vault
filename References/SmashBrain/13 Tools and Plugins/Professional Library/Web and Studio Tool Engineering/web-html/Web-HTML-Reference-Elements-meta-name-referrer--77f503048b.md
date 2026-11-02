---
title: MDN — `<meta name="referrer">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/referrer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 10a6e800c688524ec4c9b7af92779c8601339ee39297c01f56c78b4474d80584
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 349
---

# MDN — `<meta name="referrer">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Node: appendChild() method](../web-api/Web-API-Node-appendChild--4f942c0924.md) · [`<meta>` HTML metadata element](Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/referrer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/referrer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/referrer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.meta.name.referrer`

## Reference text

The **`referrer`** value for the [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute of the [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) element controls the HTTP [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header of requests sent from the document.
If specified, you define the referrer using a [`content`](Web-HTML-Reference-Elements-meta--bd56857722.md) attribute in the `<meta>` element as a keyword value.

For example, the following `<meta>` element sends the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) of the document as the referrer:

```html
<meta name="referrer" content="origin" />
```

> [!WARNING]
> Dynamically inserting `<meta name="referrer">` (with [document.write()](https://developer.mozilla.org/en-US/docs/Web/API/Document/write) or [appendChild()](../web-api/Web-API-Node-appendChild--4f942c0924.md)) makes the referrer behavior unpredictable.
> When several conflicting policies are defined, the `no-referrer` policy is applied.

## Usage notes

A `<meta name="referrer">` element has the following additional attributes:

- [`content`](Web-HTML-Reference-Elements-meta--bd56857722.md)
  - : Sets the document referrer. You must define this attribute.
    Accepts one of the following values:
    - `no-referrer`
      - : Does not send an HTTP `Referer` header.
    - `origin`
      - : Sends the origin of the document.
    - `no-referrer-when-downgrade`
      - : Sends the full URL when the destination is at least as secure as the current page (HTTP(S)→HTTPS), but sends no referrer when it's less secure (HTTPS→HTTP). This is the default behavior.
    - `origin-when-cross-origin`
      - : Sends the full URL (stripped of parameters) for same-origin requests, but only sends the origin for other cases.
    - `same-origin`
      - : Sends the full URL (stripped of parameters) for same-origin requests. Cross-origin requests will contain no referrer header.
    - `strict-origin`
      - : Sends the origin when the destination is at least as secure as the current page (HTTP(S)→HTTPS), but sends no referrer when it's less secure (HTTPS→HTTP).
    - `strict-origin-when-cross-origin`
      - : Sends the full URL (stripped of parameters) for same-origin requests. Sends the origin when the destination is at least as secure as the current page (HTTP(S)→HTTPS). Otherwise, sends no referrer.
    - `unsafe-URL`
      - : Sends the full URL (stripped of parameters) for same-origin or cross-origin requests.

## Examples

### Removing a referrer from requests

The following `<meta>` element specifies that the document shouldn't send a `Referer` header with HTTP requests from the document:

```html
<meta name="referrer" content="no-referrer" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/referrer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/referrer)

## See also

- HTTP [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header
