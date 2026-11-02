---
title: 'MDN — ShadowRoot: getHTML() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/getHTML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7b4e51c0d10eab75dce6a0fdec6526cd4bd5936f5b053312e2785483fcb7563
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — ShadowRoot: getHTML() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: getHTML() method](Web-API-Element-getHTML--e715cb0078.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [Element: setHTMLUnsafe() method](Web-API-Element-setHTMLUnsafe--50ffd99126.md) · [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) · [ShadowRoot: setHTMLUnsafe() method](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md) · [Cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/getHTML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/gethtml/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/gethtml/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ShadowRoot.getHTML`

## Reference text

The **`getHTML()`** method of the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) interface is used to serialize a shadow root's DOM to an HTML string.

The method provides an options argument that enables the serialization of child nodes that are shadow roots.
The options can be used to include nested shadow roots that have been set as [serializable](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/serializable), and/or a specified array of [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) objects, which may be either open or closed.

Without arguments, child nodes that are shadow roots are not serialized, and this method behaves in the same way as reading the value of [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md).

Note that some browsers serialize the `<` and `>` characters as `&lt;` and `&gt;` when they appear in attribute values (see [Browser compatibility](#browser_compatibility)).
This is to prevent a potential security vulnerability ([mutation XSS](https://securitum.com/mutation-xss-via-mathml-mutation-dompurify-2-0-17-bypass.html)) in which an attacker can craft input that bypasses a [sanitization function](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md), enabling a cross-site scripting (XSS) attack.

## Syntax

```js-nolint
getHTML(options)
```

### Parameters

- `options` *[optional]*
  - : An options object with the following optional parameters:
    - `serializableShadowRoots`
      - : A boolean value that specifies whether to include [serializable](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/serializable) shadow roots.
        The default value is `false`.
    - `shadowRoots`
      - : An array of [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) objects to serialize.
        These are included regardless of whether they are marked as `serializable`, or if they are open or closed.
        The default value is an empty array.

### Return value

A string that represents the HTML serialization of the shadow root.

### Exceptions

None.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/getHTML)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/getHTML)

## See Also

- [Element.getHTML()](Web-API-Element-getHTML--e715cb0078.md)
- [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md)
- [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md)
- [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md)
