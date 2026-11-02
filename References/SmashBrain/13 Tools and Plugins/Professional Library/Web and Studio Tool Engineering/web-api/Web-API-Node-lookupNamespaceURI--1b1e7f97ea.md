---
title: 'MDN — Node: lookupNamespaceURI() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/lookupNamespaceURI
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ac56dc8a13883e6eb75a7332fd98c1e927d7f9dfe25ff921bc1a42ca37d2344
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — Node: lookupNamespaceURI() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: isDefaultNamespace() method](Web-API-Node-isDefaultNamespace--7e8ba7366a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/lookupNamespaceURI) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/lookupnamespaceuri/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/lookupnamespaceuri/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Node.lookupNamespaceURI`

## Reference text

The **`lookupNamespaceURI()`** method of the [Node](Web-API-Node--b814dc1657.md) interface
takes a prefix as parameter and returns the namespace URI associated with it on the given node if found (and
`null` if not). This method's existence allows `Node` objects to be passed as a namespace resolver to [XPathEvaluator.createExpression()](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator/createExpression) and [XPathEvaluator.evaluate()](Web-API-XPathEvaluator-evaluate--0aa881b1f9.md).

## Syntax

```js-nolint
lookupNamespaceURI(prefix)
```

### Parameters

- `prefix`
  - : The prefix to look for. The empty string is equivalent to `null`, meaning the default namespace.
    > [!NOTE]
    > This parameter is not optional, but can be set to `null`.

### Return value

A string containing the namespace URI corresponding to the prefix.

- Always returns `null` if the node is a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), [DocumentType](Web-API-DocumentType--ba83bc53a0.md), [Document](Web-API-Document--50ea3a2869.md) with no [documentElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentElement), or [Attr](Web-API-Attr--cccf5b5864.md) with no associated element.
- If `prefix` is `"xml"`, the return value is always `"http://www.w3.org/XML/1998/namespace"`.
- If `prefix` is `"xmlns"`, the return value is always `"http://www.w3.org/2000/xmlns/"`.
- If the `prefix` is `null`, the return value is the default namespace URI.
- If the prefix is not found, the return value is `null`.

## Example

> [!NOTE]
> This example runs in an HTML document, where `xmlns:` attributes are ignored (except `xmlns:xlink`). Firefox sets all elements' namespace URIs to `null`, while Chrome and Safari appropriately set HTML, SVG, and MathML elements' default namespace URIs. If you want to conduct more meaningful tests, you can open a standalone [SVG](../web-svg/Web-SVG--08f1599d21.md) document and execute scripts in its context.

```html
<div class="hidden">
  <div>Test HTML element</div>
  <svg>
    <text>Test SVG element</text>
  </svg>
  <svg xmlns:xlink="http://www.w3.org/1999/xlink" id="with-xlink">
    <text>Test SVG element with xlink</text>
  </svg>
  <math>Test MathML element</math>
</div>

<table>
  <thead>
    <tr>
      <th><code>prefix</code></th>
      <th><code>&lt;div&gt;</code></th>
      <th><code>&lt;svg&gt;</code></th>
      <th><code>&lt;svg xmlns:xlink&gt;</code></th>
      <th><code>&lt;math&gt;</code></th>
    </tr>
  </thead>
  <tbody></tbody>
</table>
```

```css hidden
.hidden {
  display: none;
}
```

```js
const htmlElt = document.querySelector("div");
const svgElt = document.querySelector("svg");
const svgEltXLink = document.querySelector("#with-xlink");
const mathElt = document.querySelector("math");

const tbody = document.querySelector("tbody");

for (const prefix of ["xmlns", "xml", "html", "svg", "xlink", "", null]) {
  const row = document.createElement("tr");
  tbody.appendChild(row);
  row.appendChild(document.createElement("td")).textContent =
    JSON.stringify(prefix);
  for (const el of [htmlElt, svgElt, svgEltXLink, mathElt]) {
    console.log(el, prefix, el.lookupNamespaceURI(prefix));
    row.appendChild(document.createElement("td")).textContent = String(
      el.lookupNamespaceURI(prefix),
    );
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/lookupNamespaceURI)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/lookupNamespaceURI)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/lookupNamespaceURI)

## See also

- [Node.lookupPrefix](Web-API-Node-lookupPrefix--0ac1a7e28d.md)
- [Node.isDefaultNameSpace](Web-API-Node-isDefaultNamespace--7e8ba7366a.md)
