---
title: MDN — HTMLAreaElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: baab168ab3a7004731c095308c01a124e4e1dffdee072c7f53c3eae2221fdf04
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 531
---

# MDN — HTMLAreaElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [HTMLAreaElement: alt property](Web-API-HTMLAreaElement-alt--15cd09fac6.md) · [HTMLAreaElement: coords property](Web-API-HTMLAreaElement-coords--64103d8f09.md) · [HTMLAreaElement: referrerPolicy property](Web-API-HTMLAreaElement-referrerPolicy--2947d9a2f1.md) · [HTMLAreaElement: search property](Web-API-HTMLAreaElement-search--2d914ee0b2.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLAreaElement`

## Reference text

The **`HTMLAreaElement`** interface provides special properties and methods (beyond those of the regular object [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating the layout and presentation of [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement)

## Instance properties

_Inherits properties from its parent [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLAreaElement.alt](Web-API-HTMLAreaElement-alt--15cd09fac6.md)
  - : A string that reflects the [`alt`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) HTML attribute, containing alternative text for the element.
- [HTMLAreaElement.coords](Web-API-HTMLAreaElement-coords--64103d8f09.md)
  - : A string that reflects the [`coords`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) HTML attribute, containing coordinates to define the hot-spot region.
- [HTMLAreaElement.download](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/download)
  - : A string indicating that the linked resource is intended to be downloaded rather than displayed in the browser. The value represent the proposed name of the file. If the name is not a valid filename of the underlying OS, browser will adjust it accordingly.
- [HTMLAreaElement.hash](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/hash)
  - : A string containing the fragment identifier (including the leading hash mark (#)), if any, in the referenced URL.
- [HTMLAreaElement.host](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/host)
  - : A string containing the hostname and port (if it's not the default port) in the referenced URL.
- [HTMLAreaElement.hostname](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/hostname)
  - : A string containing the hostname in the referenced URL.
- [HTMLAreaElement.href](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/href)
  - : A string containing that reflects the [`href`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) HTML attribute, containing a valid URL of a linked resource.
- [HTMLAreaElement.interestForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/interestForElement) *[experimental]* [Upstream template: non-standard_inline]
  - : Gets or sets the target element of an interest invoker, in cases where the associated [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) element is specified as an [interest invoker](Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md).
- [HTMLAreaElement.noHref](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/noHref) *[deprecated]*
  - : A boolean flag indicating if the area is inactive (`true`) or active (`false`).
- [HTMLAreaElement.origin](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/origin) *[read-only]*
  - : Returns a string containing the origin of the URL, that is its scheme, its domain and its port.
- [HTMLAreaElement.password](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/password)
  - : A string containing the password specified before the domain name.
- [HTMLAreaElement.pathname](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/pathname)
  - : A string containing the path name component, if any, of the referenced URL.
- [HTMLAreaElement.ping](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/ping)
  - : A space-separated list of URLs. When the link is followed, the browser will send [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests with the body PING to the URLs.
- [HTMLAreaElement.port](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/port)
  - : A string containing the port component, if any, of the referenced URL.
- [HTMLAreaElement.protocol](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/protocol)
  - : A string containing the protocol component (including trailing colon `':'`), of the referenced URL.
- [HTMLAreaElement.referrerPolicy](Web-API-HTMLAreaElement-referrerPolicy--2947d9a2f1.md)
  - : A string that reflects the [`referrerpolicy`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) HTML attribute indicating which referrer to use when fetching the linked resource.
- [HTMLAreaElement.rel](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/rel)
  - : A string that reflects the [`rel`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) HTML attribute, indicating relationships of the current document to the linked resource.
- [HTMLAreaElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/relList) *[read-only]*
  - : Returns a [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) that reflects the [`rel`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) HTML attribute, indicating relationships of the current document to the linked resource, as a list of tokens.
- [HTMLAreaElement.search](Web-API-HTMLAreaElement-search--2d914ee0b2.md)
  - : A string containing the search element (including leading question mark `'?'`), if any, of the referenced URL.
- [HTMLAreaElement.shape](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/shape)
  - : A string that reflects the [`shape`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) HTML attribute, indicating the shape of the hot-spot, limited to known values.
- [HTMLAreaElement.target](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/target)
  - : A string that reflects the [`target`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) HTML attribute, indicating the browsing context in which to open the linked resource.
- [HTMLAreaElement.username](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/username)
  - : A string containing the username specified before the domain name.

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLAreaElement.toString()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/toString)
  - : Returns a string containing the whole URL. It is a synonym for [HTMLAreaElement.href](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/href).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement)

## See also

- HTML element implementing this interface: [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md)
