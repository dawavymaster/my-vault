---
title: 'MDN — HTMLScriptElement: innerText property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/innerText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 70ca2f0a28646c629503e6631b1529b5bb48cc10085969d7bc0c2f9c386974aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — HTMLScriptElement: innerText property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) · [HTMLScriptElement: src property](Web-API-HTMLScriptElement-src--99b43d4259.md) · [HTMLScriptElement: text property](Web-API-HTMLScriptElement-text--4af21fa022.md) · [HTMLScriptElement: textContent property](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/innerText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/innertext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/innertext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLScriptElement.innerText`

## Reference text

> [!WARNING]
> This property represents the text content of a script element, which may be executable depending on the script type.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by always assigning [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

The **`innerText`** property of the [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) interface represents the text content of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
It behaves in the same way as the [textContent](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md) and [text](Web-API-HTMLScriptElement-text--4af21fa022.md) properties.

## Value

Getting the property returns a string containing the scripts's text.

Setting the property accepts either a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) object or a string.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the property is set to a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Description

The **`innerText`** property of the [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) interface represents the text content inside the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.

For an executable script (that is, a script whose [type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/type) indicates that it is a module or classic script), this text is inline executable code.
For other types it might represent an import map, speculation rules, or some other kind of data block.

Note that if the [src](Web-API-HTMLScriptElement-src--99b43d4259.md) property is set the content of the `innerText` property is ignored.

The `innerText` property is also defined on [HTMLElement](Web-API-HTMLElement-innerText--7175173c90.md) and can hence be used with other elements.
When used with other elements, the property does not expect or enforce the assignment of a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript).

### Security considerations

See [security considerations](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md) in [HTMLScriptElement.textContent](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md) (the considerations are the same for `text`, `textContent` and `innerText` properties).

## Examples

See the [examples](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md) in [HTMLScriptElement.textContent](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/innerText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/innerText)

## See also

- [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md)
