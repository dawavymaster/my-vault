---
title: 'MDN — Element: setAttributeNS() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a78505525d1137a62370861513412f4cee9d24a2c8545e4d4489de52103cd33e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 528
---

# MDN — Element: setAttributeNS() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttributeNS() method](Web-API-Element-getAttributeNS--a7e44bd6f7.md) · [Element: setAttribute() method](Web-API-Element-setAttribute--94bc409c95.md) · [HTMLIFrameElement: srcdoc property](Web-API-HTMLIFrameElement-srcdoc--ee287cc05a.md) · [HTMLScriptElement: src property](Web-API-HTMLScriptElement-src--99b43d4259.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/setattributens/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/setattributens/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.setAttributeNS`

## Reference text

> [!WARNING]
> This method can take attribute values that are parsed as HTML, a script, or as a script URL, depending on the attribute.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, if the value originally came from an attacker.
>
> You can mitigate this risk by always passing the appropriate trusted type object ([TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md), [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript), or [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL)) instead of strings for those attributes that require them, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](Web-API-Element-setAttribute--94bc409c95.md) in [Element.setAttribute()](Web-API-Element-setAttribute--94bc409c95.md) for more information.

The **`setAttributeNS()`** method of the [Element](Web-API-Element--269bf6482f.md) interface adds a new attribute or changes the value of an attribute with the given namespace and name.

If you are working with HTML documents and you don't need to specify the requested attribute as being part of a specific namespace, use the [setAttribute()](Web-API-Element-setAttribute--94bc409c95.md) method instead.

## Syntax

```js-nolint
setAttributeNS(namespaceURI, qualifiedName, value)
```

### Parameters

- `namespaceURI`
  - : A string specifying the namespace of the attribute to set, or the empty string.

- `qualifiedName`
  - : A string identifying the attribute by its qualified name, which has the format `prefix:localName` or `localName`, where the parts are defined as:
    - `prefix`
      - : A "short alias" for the namespace.
        The prefix is optional, but if it is specified the `namespaceURI` parameter must also be specified.
        If the prefix is set to `xml` or `xmlns`, the `namespaceURI` must be set to `http://www.w3.org/XML/1998/namespace` or `http://www.w3.org/2000/xmlns/`, respectively.

    - `localName`
      - : The local name of the attribute.

- `value`
  - : A trusted type or string containing the value to assign to the attribute.

    Trusted type instances must be passed for the following attributes when trusted types are enforced:
    - Event handler content attributes, such as `onclick` and `onload`, require a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript).
    - [HTMLIFrameElement.srcdoc](Web-API-HTMLIFrameElement-srcdoc--ee287cc05a.md) require a [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instance.
    - [HTMLScriptElement.src](Web-API-HTMLScriptElement-src--99b43d4259.md) require a [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) instance.
    - [SVGScriptElement.href](Web-API-SVGScriptElement-href--d4ebeff237.md) require a [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) instance.

    Trusted types are not enforced for other attributes, so a string or any trusted type may be passed.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NamespaceError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [`namespaceURI`](#namespaceuri) value is:
    - not a valid namespace URI.
    - set to the empty string when `prefix` has a value.
    - not the value `http://www.w3.org/XML/1998/namespace` or `http://www.w3.org/2000/xmlns/` when [`prefix`](#prefix) is set to `xml` or `xmlns`, respectively.
- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either the [`prefix`](#prefix) or [`localName`](#localname) is not valid:
    - The `prefix` must have at least one character, and cannot contain ASCII whitespace, `NULL`, `/`, or `>` (U+0000, U+002F, or U+003E, respectively).
    - The `localName` must have at least one character, and may not contain ASCII whitespace, `NULL`, `/`, `=` or `>` (U+0000, U+002F, U+003D, or U+003E, respectively).

    > [!NOTE]
    > Earlier versions of the specification were more restrictive, requiring that the `qualifiedName` be a valid [XML name](https://www.w3.org/TR/xml/#dt-name).

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if [`value`](#value) is passed a string instead of a trusted type object (for those attributes that require them) when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Examples

### Basic usage

```js
let d = document.getElementById("d1");
d.setAttributeNS(
  "http://www.mozilla.org/ns/specialspace",
  "spec:align",
  "center",
);
```

### Trusted types

The [Setting unsafe attributes](Web-API-Element-setAttribute--94bc409c95.md) example in `setAttribute()` shows how you might use `setAttributeNS()` with the [trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNS)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNS)

## See also

- [Element.hasAttributeNS()](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttributeNS)
- [Element.getAttributeNS()](Web-API-Element-getAttributeNS--a7e44bd6f7.md)
- [Element.removeAttributeNS()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttributeNS)
- [Element.setAttribute()](Web-API-Element-setAttribute--94bc409c95.md)
