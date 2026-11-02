---
title: MDN — SVGAElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b508d88a82faf2be45ef555a1ade6709f23f83c4f12fd3587542513aa5ef0086
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 398
---

# MDN — SVGAElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [Using interest invokers](Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) · [SVGAElement: search property](Web-API-SVGAElement-search--44109ecec9.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgaelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgaelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGAElement`

## Reference text

The **`SVGAElement`** interface provides access to the properties of an [a](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md) element, as well as methods to manipulate them.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement)

## Instance properties

_This interface also inherits properties from its parent, [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement)._

- [SVGAElement.download](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/download)
  - : A string indicating that the linked resource is intended to be downloaded rather than displayed in the browser.
- [SVGAElement.hash](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/hash) *[experimental]*
  - : A string representing the fragment identifier, including the leading hash mark (`#`), if any, in the referenced URL.
- [SVGAElement.host](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/host) *[experimental]*
  - : A string representing the hostname and port (if it's not the default port) in the referenced URL.
- [SVGAElement.hostname](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/hostname) *[experimental]*
  - : A string representing the hostname in the referenced URL.
- [SVGAElement.href](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/href) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) that reflects the [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) or [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]* attribute.
- [SVGAElement.hreflang](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/hreflang)
  - : A string indicating the language of the linked resource.
- [SVGAElement.interestForElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/interestForElement) *[experimental]* [Upstream template: non-standard_inline]
  - : Gets or sets the target element of an [interest invoker](Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md), in cases where the associated [a](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md) element is specified as an interest invoker.
- [SVGAElement.origin](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/origin) *[read-only]* *[experimental]*
  - : Returns a string containing the origin of the URL — that is, its scheme, its domain and its port.
- [SVGAElement.pathname](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/pathname) *[experimental]*
  - : A string containing an initial `/` followed by the path of the URL, not including the query string or fragment.
- [SVGAElement.password](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/password) *[experimental]*
  - : A string containing the password specified before the domain name.
- [SVGAElement.ping](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/ping)
  - : A string that reflects the `ping` attribute, containing a space-separated list of URLs to which, when the hyperlink is followed, [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests with the body `PING` will be sent by the browser (in the background). Typically used for tracking.
- [SVGAElement.port](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/port) *[experimental]*
  - : A string representing the port component, if any, of the referenced URL.
- [SVGAElement.protocol](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/protocol) *[experimental]*
  - : A string representing the protocol component, including trailing colon (`:`), of the referenced URL.
- [SVGAElement.referrerPolicy](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/referrerPolicy)
  - : A string specifying which [referrer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) to send when fetching the [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL).
- [SVGAElement.rel](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/rel)
  - : A string reflecting the `rel` SVG attribute, specifying the relationship of the link's target.
- [SVGAElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/relList)
  - : A [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) reflecting the `rel` SVG attribute, as a list of tokens.
- [SVGAElement.search](Web-API-SVGAElement-search--44109ecec9.md) *[experimental]*
  - : A string representing the URL's query string, if any, including the leading question mark (`?`).
- [SVGAElement.target](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/target) *[read-only]*
  - : It corresponds to the [target](../web-svg/Web-SVG-Reference-Attribute-target--5f8dfd85b0.md) attribute of the given element.
- [SVGAElement.type](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/type)
  - : A string that reflects the `type` attribute, indicating the MIME type of the linked resource.
- [SVGAElement.username](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/username) *[experimental]*
  - : A string containing the username specified before the domain name.

## Instance methods

_This interface has no methods but inherits methods from its parent, [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement)._

## Example

In the example below, the [target](../web-svg/Web-SVG-Reference-Attribute-target--5f8dfd85b0.md) attribute of the [a](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md) element is set to `_blank` and when the link is clicked, it logs to notify whether the condition is met or not.

```js
const linkRef = document.querySelector("a");
linkRef.target = "_self";

linkRef.onclick = () => {
  if (linkRef.target === "_blank") {
    console.log("BLANK!");
    linkRef.target = "_self";
  } else {
    console.log("SORRY! not _blank");
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement)

## See also

- SVG [a](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md) element
