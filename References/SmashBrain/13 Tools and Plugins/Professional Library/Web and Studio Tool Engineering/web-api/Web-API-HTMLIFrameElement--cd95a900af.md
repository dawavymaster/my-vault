---
title: MDN — HTMLIFrameElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c311b1b87dff7eebac2f15070f04888b7f0f66182ae703ce3236439f37220651
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 664
---

# MDN — HTMLIFrameElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [Document](Web-API-Document--50ea3a2869.md) · [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLIFrameElement: allow property](Web-API-HTMLIFrameElement-allow--c76e96109a.md) · [HTMLIFrameElement: contentWindow property](Web-API-HTMLIFrameElement-contentWindow--a6c1627fa9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLIFrameElement`

## Reference text

The **`HTMLIFrameElement`** interface provides special properties and methods (beyond those of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating the layout and presentation of inline frame elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)_.

- [HTMLIFrameElement.align](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/align) *[deprecated]*
  - : A string that specifies the alignment of the frame with respect to the surrounding context.
- [HTMLIFrameElement.allow](Web-API-HTMLIFrameElement-allow--c76e96109a.md)
  - : A string that indicates the [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) specified for this `<iframe>`.
- [HTMLIFrameElement.allowFullscreen](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/allowFullscreen)
  - : A boolean value indicating whether the inline frame is willing to be placed into full screen mode. See [Using fullscreen mode](Web-API-Fullscreen_API--d7f5a06dc0.md) for details.
- [HTMLIFrameElement.allowPaymentRequest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/allowPaymentRequest) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : A boolean value indicating whether the [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md) may be invoked inside a cross-origin iframe.
- [HTMLIFrameElement.browsingTopics](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/browsingTopics) [Upstream template: non-standard_inline] *[deprecated]*
  - : A boolean property specifying that the selected topics for the current user should be sent with the request for the associated [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)'s source. This reflects the `browsingtopics` content attribute value.
- [HTMLIFrameElement.contentDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/contentDocument) *[read-only]*
  - : Returns a [Document](Web-API-Document--50ea3a2869.md), the active document in the inline frame's nested browsing context.
- [HTMLIFrameElement.contentWindow](Web-API-HTMLIFrameElement-contentWindow--a6c1627fa9.md) *[read-only]*
  - : Returns a [WindowProxy](https://developer.mozilla.org/en-US/docs/Glossary/WindowProxy), the window proxy for the nested browsing context.
- [HTMLIFrameElement.credentialless](Web-API-HTMLIFrameElement-credentialless--937056b734.md) *[experimental]*
  - : A boolean value indicating whether the `<iframe>` is credentialless, meaning that its content is loaded in a new, ephemeral context. This context does not have access to the parent context's shared storage and credentials. In return, the [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) (COEP) embedding rules can be lifted, so documents with COEP set can embed third-party documents that do not. See [IFrame credentialless](../web-http/Web-HTTP-Guides-IFrame_credentialless--846f76948f.md) for a deeper explanation.
- [HTMLIFrameElement.csp](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/csp) *[experimental]*
  - : Specifies the Content Security Policy that an embedded document must agree to enforce upon itself.
- [HTMLIFrameElement.featurePolicy](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/featurePolicy) *[read-only]* *[experimental]* [Upstream template: non-standard_inline]
  - : Returns the [FeaturePolicy](https://developer.mozilla.org/en-US/docs/Web/API/FeaturePolicy) interface which provides a simple API for introspecting the [Permissions Policies](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) applied to a specific document.
- [HTMLIFrameElement.frameBorder](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/frameBorder) *[deprecated]*
  - : A string that indicates whether to create borders between frames.
- [HTMLIFrameElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/height)
  - : A string that reflects the [`height`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) HTML attribute, indicating the height of the frame.
- [HTMLIFrameElement.loading](Web-API-HTMLIFrameElement-loading--e1b2d07553.md)
  - : A string providing a hint to the browser that the iframe should be loaded immediately (`eager`) or on an as-needed basis (`lazy`).
    This reflects the [`loading`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) HTML attribute.
- [HTMLIFrameElement.longDesc](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/longDesc) *[deprecated]*
  - : A string that contains the URI of a long description of the frame.
- [HTMLIFrameElement.marginHeight](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/marginHeight) *[deprecated]*
  - : A string being the height of the frame margin.
- [HTMLIFrameElement.marginWidth](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/marginWidth) *[deprecated]*
  - : A string being the width of the frame margin.
- [HTMLIFrameElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/name)
  - : A string that reflects the [`name`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) HTML attribute, containing a name by which to refer to the frame.
- [HTMLIFrameElement.privateToken](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/privateToken) *[experimental]*
  - : A string representation of an options object representing a [private state token](Web-API-Private_State_Token_API-Using--6df4178117.md) operation; this object has the same structure as the `RequestInit` dictionary's [`privateToken`](Web-API-RequestInit--7425107633.md) property. Mirrors the content of the associated `<iframe>` element's [`privateToken`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute.
- [HTMLIFrameElement.referrerPolicy](Web-API-HTMLIFrameElement-referrerPolicy--d03e32903e.md)
  - : A string that reflects the [`referrerPolicy`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) HTML attribute indicating which referrer to use when fetching the linked resource.
- [HTMLIFrameElement.sandbox](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/sandbox) *[read-only]*
  - : Returns a [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) that reflects the [`sandbox`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) HTML attribute, indicating extra restrictions on the behavior of the nested content.
- [HTMLIFrameElement.scrolling](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/scrolling) *[deprecated]*
  - : A string that indicates whether the browser should provide scrollbars for the frame.
- [HTMLIFrameElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/src)
  - : A string that reflects the [`src`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) HTML attribute, containing the address of the content to be embedded. Note that programmatically removing an `<iframe>`'s src attribute (e.g., via [Element.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttribute)) causes `about:blank` to be loaded in the frame in Firefox (from version 65), Chromium-based browsers, and Safari/iOS.
- [HTMLIFrameElement.srcdoc](Web-API-HTMLIFrameElement-srcdoc--ee287cc05a.md)
  - : A [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) or string that represents the HTML document loaded into the frame.
- [HTMLIFrameElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/width)
  - : A string that reflects the [`width`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) HTML attribute, indicating the width of the frame.

## Instance methods

_Also inherits methods from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLIFrameElement.getSVGDocument()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/getSVGDocument)
  - : Returns the embedded SVG as a [Document](Web-API-Document--50ea3a2869.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement)

## See also

- The HTML element implementing this interface: [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
