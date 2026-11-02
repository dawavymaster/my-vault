---
title: 'MDN — Element: getAttributeNS() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0643b5676ae87e12231a9e61079e1e4d67623d7d3e15f6a9e3c3e81e79ee59ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — Element: getAttributeNS() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttribute() method](Web-API-Element-getAttribute--fb77ab1e84.md) · [Element: setAttributeNS() method](Web-API-Element-setAttributeNS--e37f453f4a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getattributens/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getattributens/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.getAttributeNS`

## Reference text

The **`getAttributeNS()`** method of the [Element](Web-API-Element--269bf6482f.md) interface returns the string value of the specified namespaced attribute of the specified element. It returns `null` if the element doesn't have an attribute with the given name in the namespace.

If you are working with HTML documents and you don't need to specify the requested attribute as being part of a specific namespace, use the [getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md) method instead.

## Syntax

```js-nolint
getAttributeNS(namespace, localName)
```

### Parameters

- `namespace`
  - : A string specifying the namespace of the attribute, or `null` for no explicit namespace.
- `localName`
  - : A string specifying the name of the attribute.

### Return value

A string containing the attribute's value, or `null` if the element doesn't have an attribute with the given name.

## Examples

The following SVG document reads the value of the `foo` attribute in a
custom namespace.

```xml
<svg xmlns="http://www.w3.org/2000/svg"
    xmlns:test="http://www.example.com/2014/test" width="40" height="40">

  <circle id="target" cx="12" cy="12" r="10" stroke="#444444"
      stroke-width="2" fill="none" test:foo="Hello namespaced attribute!"/>

  <script>
    const ns = 'http://www.example.com/2014/test';
    const circle = document.getElementById('target');

    console.log(`attribute test:foo: "${circle.getAttributeNS(ns, 'foo')}"`);
  </script>
</svg>
```

In an HTML document, the attribute has to be accessed with `test:foo` since
namespaces are not supported.

```html
<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:test="http://www.example.com/2014/test"
  width="40"
  height="40">
  <circle
    id="target"
    cx="12"
    cy="12"
    r="10"
    stroke="#444444"
    stroke-width="2"
    fill="none"
    test:foo="Foo value" />
</svg>
```

```js
const ns = "http://www.example.com/2014/test";
const circle = document.getElementById("target");
console.log(`Attribute value: ${circle.getAttribute("test:foo")}`);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNS)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNS)

## See also

- [Element.hasAttributeNS()](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttributeNS)
- [Element.setAttributeNS()](Web-API-Element-setAttributeNS--e37f453f4a.md)
- [Element.removeAttributeNS()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttributeNS)
