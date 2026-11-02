---
title: 'MDN — SVGAnimatedString: baseVal property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString/baseVal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3c79a796090d88bb5772d9f79ec3c48cb89c4109c7120011b77aa7c968991dbe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 402
---

# MDN — SVGAnimatedString: baseVal property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGScriptElement: href property](Web-API-SVGScriptElement-href--d4ebeff237.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [Cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString/baseVal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimatedstring/baseval/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimatedstring/baseval/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGAnimatedString.baseVal`

## Reference text

> [!WARNING]
> The `baseVal` property can be used to set the non-animated value of a reflected attribute.
> In the case of [SVGScriptElement.href.baseVal](Web-API-SVGScriptElement-href--d4ebeff237.md) this property represents the URL of an external script loaded into the SVG script element.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by having a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) that restricts the locations from which scripts can be loaded, and by always assigning [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) objects instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](Web-API-SVGScriptElement-href--d4ebeff237.md) in [SVGScriptElement.href](Web-API-SVGScriptElement-href--d4ebeff237.md) for more information.

The **`baseVal`** property of the [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) interface gets or sets the base value of the given attribute.

This is the value of the reflected attribute before any animations are applied.

## Value

Getting the property returns a string that represents the non-animated value of the reflected attribute, if it has been set.
If the reflected attribute is not specified but has an alternative deprecated version that has been set, then its value will be returned instead.
If neither reflected attribute is set, then the property will return an initial value for the reflected attribute if one exists, and otherwise the empty string (`""`).

The property must be set to a [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) if the reflected attribute's element is an [SVGScriptElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement) and [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md).
For all other cases, the value can be a string (or an object that can be resolved to a string).
The property sets the value of the reflected attribute if it is defined, but will set the alternative deprecated version of the reflected attribute if it is defined and the reflected attribute is not.

Note that [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) or any other trusted type can be set for `baseVal` on any element, because the trusted types resolve to strings.
However [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) _must_ be used for [SVGScriptElement.href.baseVal](Web-API-SVGScriptElement-href--d4ebeff237.md) when trusted types are enforced.

## Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the reflected attribute's element is [SVGScriptElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement), and the property is set to a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md), and no default policy is defined.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString/baseVal)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString/baseVal)
