---
title: 'MDN — Attr: namespaceURI property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Attr/namespaceURI
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af7c304ccf66b1e9fa1d74c9ea3541139eea408a0a3913ce94a6be18513a5f0a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
---

# MDN — Attr: namespaceURI property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Attr: localName property](Web-API-Attr-localName--6fdd4bb29d.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: namespaceURI property](Web-API-Element-namespaceURI--f5974ad9cb.md) · [Element: setAttributeNS() method](Web-API-Element-setAttributeNS--e37f453f4a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Attr/namespaceURI) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/attr/namespaceuri/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/attr/namespaceuri/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Attr.namespaceURI`

## Reference text

The read-only **`namespaceURI`** property of the [Attr](Web-API-Attr--cccf5b5864.md) interface returns the namespace URI of the attribute,
or `null` if the element is not in a namespace.

The namespace URI is set at the [Attr](Web-API-Attr--cccf5b5864.md) creation and cannot be changed.
An attribute with a namespace can be created using [Element.setAttributeNS()](Web-API-Element-setAttributeNS--e37f453f4a.md).

> [!NOTE]
> An attribute does not inherit its namespace from the element it is attached to.
> If an attribute is not explicitly given a namespace, it has no namespace.

The browser does not handle or enforce namespace validation per se. It is up to the JavaScript
application to do any necessary validation. Note, too, that the namespace prefix, once it
is associated with a particular attribute node, cannot be changed.

## Value

A string containing the URI of the namespace, or `null` if the attribute is not in a namespace.

## Example

The following example shows the result for a prefixed attribute on an HTML element and on an SVG element.
As HTML doesn't handle namespaces, it will always return `null` in that case.
In the case of the SVG element, it will return the URI of the XML namespace, `http://www.w3.org/XML/1998/namespace`.

### HTML

```html
<svg xml:lang="en-US" class="struct" height="1" width="1">Click me</svg>
<label xml:lang="en-US" class="struct"></label>

<p>
  <button>Show value for &lt;svg&gt;</button>
  <button>Show value for &lt;label&gt;</button>
</p>

<p>
  Namespace URI of the attribute <code>xml:lang</code>:
  <output id="result">None.</output>
</p>
```

### JavaScript

```js
const elements = document.querySelectorAll(".struct");
const buttons = document.querySelectorAll("button");
const outputEl = document.querySelector("#result");

let i = 0;
for (const button of buttons) {
  const element = elements[i];
  button.addEventListener("click", () => {
    const attribute = element.attributes[0];
    outputEl.value = attribute.namespaceURI;
  });
  i++;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Attr/namespaceURI)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Attr/namespaceURI)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Attr/namespaceURI)

## See also

- The properties [Attr.name](https://developer.mozilla.org/en-US/docs/Web/API/Attr/name), returning the qualified name of the attribute, [Attr.localName](Web-API-Attr-localName--6fdd4bb29d.md), the local part of the name, and [Attr.prefix](https://developer.mozilla.org/en-US/docs/Web/API/Attr/prefix), the namespace prefix.
- The [Element.namespaceURI](Web-API-Element-namespaceURI--f5974ad9cb.md) property, equivalent to this one but for an [Element](Web-API-Element--269bf6482f.md).
- The [Element.setAttributeNS()](Web-API-Element-setAttributeNS--e37f453f4a.md) method, creating an attribute with a given namespace.
