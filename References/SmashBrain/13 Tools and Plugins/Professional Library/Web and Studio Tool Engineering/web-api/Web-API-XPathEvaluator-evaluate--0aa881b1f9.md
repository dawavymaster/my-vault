---
title: 'MDN — XPathEvaluator: evaluate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator/evaluate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3d24ce5ca4ee3552c2362b80eb1f6bb1df7ffa49b1ce0b40404958648f9ccda6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — XPathEvaluator: evaluate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: lookupNamespaceURI() method](Web-API-Node-lookupNamespaceURI--1b1e7f97ea.md) · [XPathResult](Web-API-XPathResult--01eddaee6e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator/evaluate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xpathevaluator/evaluate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xpathevaluator/evaluate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XPathEvaluator.evaluate`

## Reference text

The `evaluate()` method of the [XPathEvaluator](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator) interface
executes an XPath expression on the given node or document and returns an
[XPathResult](Web-API-XPathResult--01eddaee6e.md).

## Syntax

```js-nolint
evaluate(expression, contextNode)
evaluate(expression, contextNode, resolver)
evaluate(expression, contextNode, resolver, type)
evaluate(expression, contextNode, resolver, type, result)
```

### Parameters

- `expression`
  - : A string representing the XPath expression to be parsed and
    evaluated.
- `contextNode`
  - : A [Node](Web-API-Node--b814dc1657.md) representing the context to use for evaluating the expression.
- `resolver` *[optional]*
  - : A [Node](Web-API-Node--b814dc1657.md), `null`, or any object implementing the [lookupNamespaceURI](Web-API-Node-lookupNamespaceURI--1b1e7f97ea.md) method. Permits translation of all prefixes, including the `xml` namespace
    prefix, within the XPath expression into appropriate namespace URIs.
- `type` *[optional]*
  - : Specifies the type of result to be returned by evaluating the expression. This must
    be one of the [XPathResult](Web-API-XPathResult--01eddaee6e.md).
- `result` *[optional]*
  - : Allows you to specify a result object which may be reused and returned by this method.
    If this is specified as `null` or the implementation does not reuse the
    specified result, a new result object will be returned.

### Return value

An [XPathResult](Web-API-XPathResult--01eddaee6e.md) object representing the result of evaluating the XPath
expression.

### Exceptions

#### INVALID_EXPRESSION_ERR

If the expression is not legal according to the rules of the
[XPathEvaluator](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator), a [DOMException](Web-API-DOMException--e2b088cb9e.md) of type
`INVALID_EXPRESSION_ERR` is raised.

#### TYPE_ERR

In case result cannot be converted to the specified type, a
[DOMException](Web-API-DOMException--e2b088cb9e.md) of type `TYPE_ERR` is raised.

#### NAMESPACE_ERR

If the expression contains namespace prefixes which cannot be resolved by the specified
`XPathNSResolver`, a [DOMException](Web-API-DOMException--e2b088cb9e.md) of type
`NAMESPACE_ERROR` is raised.

#### WRONG_DOCUMENT_ERR

If the provided context node is from a document that is not supported by the
[XPathEvaluator](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator), a [DOMException](Web-API-DOMException--e2b088cb9e.md) of type
`WRONG_DOCUMENT_ERR` is raised.

#### NOT_SUPPORTED_ERR

If the provided context node is not a type permitted as an XPath context node or the
request type is not permitted by the [XPathEvaluator](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator), a
[DOMException](Web-API-DOMException--e2b088cb9e.md) of type `NOT_SUPPORTED_ERR` is raised.

## Examples

The following example shows the use of the `evaluate()` method.

### HTML

```html
<div>XPath example</div>
<div>Number of &lt;div&gt;s: <output></output></div>
```

### JavaScript

```js
const evaluator = new XPathEvaluator();
const result = evaluator.evaluate(
  "//div",
  document,
  null,
  XPathResult.ORDERED_NODE_SNAPSHOT_TYPE,
);
document.querySelector("output").textContent = result.snapshotLength;
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator/evaluate)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator/evaluate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XPathEvaluator/evaluate)
