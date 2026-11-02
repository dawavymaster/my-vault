---
title: 'MDN — Document: referrer property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/referrer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37d83ea2815fdfc9c074e11e830f44f7c14211edd9d3cef7b833f10d59b2d7e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — Document: referrer property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAnchorElement: href property](Web-API-HTMLAnchorElement-href--9b9303a967.md) · [Window: location property](Web-API-Window-location--ecdb89d87d.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Referrer-Policy header](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/referrer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/referrer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/referrer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Document.referrer`

## Reference text

The **`Document.referrer`** property returns the [URI](https://www.w3.org/Addressing/#background) of the page that linked to
this page.

## Value

The value is an empty string if the user navigated to the page directly (not through a
link, but, for example, by using a bookmark). Because this property returns only a
string, it doesn't give you document object model (DOM) access to the referring page.

Inside an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), the `Document.referrer` will initially
be set to the [href](Web-API-HTMLAnchorElement-href--9b9303a967.md) of the parent's
[Window.location](Web-API-Window-location--ecdb89d87d.md) in same-origin requests.
In cross-origin requests, it's the [origin](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/origin) of the parent's `Window.location` by default.
For more information, see the [Referrer-Policy: strict-origin-when-cross-origin](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) documentation.

## Examples

The following will log a string containing the document's referrer.

```js
console.log(document.referrer);
```

If the user navigated to the page via a link like `<a href="https://www.w3.org/">W3</a>`, then it will output the previous domain like `developer.mozilla.org`. If the user navigated to the page directly, it will output an empty string.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/referrer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/referrer)
