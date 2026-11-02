---
title: MDN — HTMLLinkElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5258df1eec84b16725dc88c3d6506f5ef9be0e4465b8ea0b51737f62900e1da4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 575
---

# MDN — HTMLLinkElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLLinkElement: crossOrigin property](Web-API-HTMLLinkElement-crossOrigin--324111324c.md) · [HTMLLinkElement: imageSizes property](Web-API-HTMLLinkElement-imageSizes--86c7b82e39.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllinkelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllinkelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLLinkElement`

## Reference text

The **`HTMLLinkElement`** interface represents reference information for external resources and the relationship of those resources to a document and vice versa (corresponds to [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element; not to be confused with [`<a>`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md), which is represented by [`HTMLAnchorElement`](Web-API-HTMLAnchorElement--788be217c9.md)). This object inherits all of the properties and methods of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLLinkElement.as](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/as)
  - : A string representing the type of content being loaded by the HTML link when [`rel="preload"`](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) or [`rel="modulepreload"`](../web-html/Web-HTML-Reference-Attributes-rel-modulepreload--64702adf22.md).
- [HTMLLinkElement.blocking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/blocking)
  - : A string indicating that certain operations should be blocked on the fetching of an external resource. It reflects the `blocking` attribute of the [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element.
- [HTMLLinkElement.crossOrigin](Web-API-HTMLLinkElement-crossOrigin--324111324c.md)
  - : A string that corresponds to the CORS setting for this link element. See [CORS settings attributes](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for details.
- [HTMLLinkElement.disabled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/disabled)
  - : A boolean value which represents whether the link is disabled; currently only used with style sheet links.
- [HTMLLinkElement.fetchPriority](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/fetchPriority)
  - : An optional string representing a hint given to the browser on how it should prioritize fetching of a preload relative to other resources of the same type. If this value is provided, it must be one of the possible permitted values: `high` to fetch at a higher priority, `low` to fetch at a lower priority, or `auto` to indicate no preference (which is the default).
- [HTMLLinkElement.href](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/href)
  - : A string representing the URI for the target resource.
- [HTMLLinkElement.hreflang](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/hreflang)
  - : A string representing the language code for the linked resource.
- [HTMLLinkElement.imageSizes](Web-API-HTMLLinkElement-imageSizes--86c7b82e39.md)
  - : A string reflecting the [`imagesizes`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) HTML attribute; a list of comma-separated image conditions and sizes.
- [HTMLLinkElement.imageSrcset](Web-API-HTMLLinkElement-imageSrcset--b31a179d46.md)
  - : A string reflecting the [`imagesrcset`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) HTML attribute; a comma-separated list of image candidate strings.
- [HTMLLinkElement.integrity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/integrity)
  - : A string that contains inline metadata that a browser can use to verify that a fetched resource has been delivered without unexpected manipulation. It reflects the `integrity` attribute of the [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element.
- [HTMLLinkElement.media](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/media)
  - : A string representing a list of one or more media formats to which the resource applies. It reflects the `media` attribute of the [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element.
- [HTMLLinkElement.referrerPolicy](Web-API-HTMLLinkElement-referrerPolicy--84c256ed63.md)
  - : A string that reflects the [`referrerpolicy`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) HTML attribute indicating which referrer to use.
- [HTMLLinkElement.rel](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/rel)
  - : A string representing the forward relationship of the linked resource from the document to the resource.
- [HTMLLinkElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/relList) *[read-only]*
  - : A [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) that reflects the [`rel`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) HTML attribute, as a list of tokens.
- [HTMLLinkElement.sizes](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/sizes) *[read-only]*
  - : A [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) that reflects the [`sizes`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) HTML attribute, as a list of tokens.
- [HTMLLinkElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/sheet) *[read-only]*
  - : Returns the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) object associated with the given element, or `null` if there is none.
- [HTMLLinkElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/type)
  - : A string representing the MIME type of the linked resource.

### Obsolete properties

- [HTMLLinkElement.charset](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/charset) *[deprecated]*
  - : A string representing the character encoding for the target resource.
- [HTMLLinkElement.rev](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/rev) *[deprecated]*
  - : A string representing the reverse relationship of the linked resource from the resource to the document.

    > [!NOTE]
    > Currently the W3C HTML 5.2 spec states that `rev` is no longer obsolete, whereas the WHATWG living standard still has it labeled obsolete. Until this discrepancy is resolved, you should still assume it is obsolete.

- [HTMLLinkElement.target](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/target) *[deprecated]*
  - : A string representing the name of the target frame to which the resource applies.

## Instance methods

_No specific method; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement)

## See also

- The HTML element implementing this interface: [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md).
