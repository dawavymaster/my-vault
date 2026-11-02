---
title: MDN — HTMLAnchorElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3b26394275efe0a0b93492a56402cd46925125da5367efe0dbcfb81c2db1fc9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 698
---

# MDN — HTMLAnchorElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [HTMLAnchorElement: href property](Web-API-HTMLAnchorElement-href--9b9303a967.md) · [HTMLAnchorElement: referrerPolicy property](Web-API-HTMLAnchorElement-referrerPolicy--1f24fec318.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlanchorelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlanchorelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLAnchorElement`

## Reference text

The **`HTMLAnchorElement`** interface represents hyperlink elements and provides special properties and methods (beyond those of the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) object interface that they inherit from) for manipulating the layout and presentation of such elements. This interface corresponds to [`<a>`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element; not to be confused with [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md), which is represented by [`HTMLLinkElement`](Web-API-HTMLLinkElement--1bb580b98a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLAnchorElement.attributionSourceId](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/attributionSourceId)
  - : A non-negative integer representing the attribution source identifier used for [Private Click Measurement](https://privacycg.github.io/private-click-measurement/). Valid values are from `0` to `255`.
- [HTMLAnchorElement.attributionSrc](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/attributionSrc) *[secure context required]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Gets and sets the [`attributionsrc`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute on an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element programmatically, reflecting the value of that attribute. `attributionsrc` specifies that you want the browser to send an [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible) header. On the server-side this is used to trigger sending an [Attribution-Reporting-Register-Source](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Source) header in the response, to register a navigation-based attribution source.
- [HTMLAnchorElement.download](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/download)
  - : A string indicating that the linked resource is intended to be downloaded rather than displayed in the browser. The value represents the proposed name of the file. If the name is not a valid filename of the underlying OS, the browser will adapt it.
- [HTMLAnchorElement.hash](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/hash)
  - : A string representing the fragment identifier, including the leading hash mark (`#`), if any, in the referenced URL.
- [HTMLAnchorElement.host](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/host)
  - : A string representing the hostname and port (if it's not the default port) in the referenced URL.
- [HTMLAnchorElement.hostname](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/hostname)
  - : A string representing the hostname in the referenced URL.
- [HTMLAnchorElement.href](Web-API-HTMLAnchorElement-href--9b9303a967.md)
  - : A string that is the result of parsing the [`href`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) HTML attribute relative to the document, containing a valid URL of a linked resource.
- [HTMLAnchorElement.hreflang](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/hreflang)
  - : A string that reflects the [`hreflang`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) HTML attribute, indicating the language of the linked resource.
- [HTMLAnchorElement.interestForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/interestForElement) *[experimental]* [Upstream template: non-standard_inline]
  - : Gets or sets the target element of an interest invoker, in cases where the associated [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element is specified as an [interest invoker](Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md).
- [HTMLAnchorElement.origin](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/origin) *[read-only]*
  - : Returns a string containing the origin of the URL, that is its scheme, its domain and its port.
- [HTMLAnchorElement.password](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/password)
  - : A string containing the password specified before the domain name.
- [HTMLAnchorElement.pathname](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/pathname)
  - : A string containing an initial `/` followed by the path of the URL, not including the query string or fragment.
- [HTMLAnchorElement.ping](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/ping)
  - : A space-separated list of URLs. When the link is followed, the browser will send [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests with the body PING to the URLs.
- [HTMLAnchorElement.port](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/port)
  - : A string representing the port component, if any, of the referenced URL.
- [HTMLAnchorElement.protocol](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/protocol)
  - : A string representing the protocol component, including trailing colon (`:`), of the referenced URL.
- [HTMLAnchorElement.referrerPolicy](Web-API-HTMLAnchorElement-referrerPolicy--1f24fec318.md)
  - : A string that reflects the [`referrerpolicy`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) HTML attribute indicating which referrer to use.
- [HTMLAnchorElement.rel](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/rel)
  - : A string that reflects the [`rel`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) HTML attribute, specifying the relationship of the target object to the linked object.
- [HTMLAnchorElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/relList) *[read-only]*
  - : Returns a [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) that reflects the [`rel`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) HTML attribute, as a list of tokens.
- [HTMLAnchorElement.search](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/search)
  - : A string representing the search element, including leading question mark (`?`), if any, of the referenced URL.
- [HTMLAnchorElement.target](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/target)
  - : A string that reflects the [`target`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) HTML attribute, indicating where to display the linked resource.
- [HTMLAnchorElement.text](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/text)
  - : A string being a synonym for the [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) property.
- [HTMLAnchorElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/type)
  - : A string that reflects the [`type`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) HTML attribute, indicating the MIME type of the linked resource.
- [HTMLAnchorElement.username](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/username)
  - : A string containing the username specified before the domain name.

### Obsolete properties

- `HTMLAnchorElement.charset` *[deprecated]*
  - : A string representing the character encoding of the linked resource.
- `HTMLAnchorElement.coords` *[deprecated]*
  - : A string representing a comma-separated list of coordinates.
- `HTMLAnchorElement.name` *[deprecated]*
  - : A string representing the anchor name.
- `HTMLAnchorElement.rev` *[deprecated]*
  - : A string representing that the [`rev`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) HTML attribute, specifying the relationship of the link object to the target object.
- `HTMLAnchorElement.shape` *[deprecated]*
  - : A string representing the shape of the active area.

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLAnchorElement.toString()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/toString)
  - : Returns a string containing the whole URL. It is a synonym for [HTMLAnchorElement.href](Web-API-HTMLAnchorElement-href--9b9303a967.md), though it can't be used to modify the value.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement)

## See also

- The HTML element implementing this interface: [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)
