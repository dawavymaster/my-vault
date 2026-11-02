---
title: 'MDN — XPathResult: resultType property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XPathResult/resultType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 611601a1b8fa661f0f5e93d708106e8ab58ec8f8ff850e8d35dde48667c46ecb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 453
---

# MDN — XPathResult: resultType property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XPathResult](Web-API-XPathResult--01eddaee6e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XPathResult/resultType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xpathresult/resulttype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xpathresult/resulttype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XPathResult.resultType`

## Reference text

*[worker availability: see upstream page]*

The read-only **`resultType`** property of the
[XPathResult](Web-API-XPathResult--01eddaee6e.md) interface represents the type of the result, as defined by
the type constants.

## Value

An integer value representing the type of the result, as defined by the type constants.

## Constants

<table class="no-markdown">
  <thead>
    <tr>
      <th>Result Type Defined Constant</th>
      <th>Value</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>ANY_TYPE</code></td>
      <td><code>0</code></td>
      <td>
        A result set containing whatever type naturally results from evaluation
        of the expression. Note that if the result is a node-set then
        <code>UNORDERED_NODE_ITERATOR_TYPE</code> is always the resulting type.
      </td>
    </tr>
    <tr>
      <td><code>NUMBER_TYPE</code></td>
      <td><code>1</code></td>
      <td>
        A result containing a single number. This is useful for example, in an
        XPath expression using the <code>count()</code> function.
      </td>
    </tr>
    <tr>
      <td><code>STRING_TYPE</code></td>
      <td><code>2</code></td>
      <td>A result containing a single string.</td>
    </tr>
    <tr>
      <td><code>BOOLEAN_TYPE</code></td>
      <td><code>3</code></td>
      <td>
        A result containing a single boolean value. This is useful for example,
        in an XPath expression using the <code>not()</code> function.
      </td>
    </tr>
    <tr>
      <td><code>UNORDERED_NODE_ITERATOR_TYPE</code></td>
      <td><code>4</code></td>
      <td>
        A result node-set containing all the nodes matching the expression. The
        nodes may not necessarily be in the same order that they appear in the
        document.
      </td>
    </tr>
    <tr>
      <td><code>ORDERED_NODE_ITERATOR_TYPE</code></td>
      <td><code>5</code></td>
      <td>
        A result node-set containing all the nodes matching the expression. The
        nodes in the result set are in the same order that they appear in the
        document.
      </td>
    </tr>
    <tr>
      <td><code>UNORDERED_NODE_SNAPSHOT_TYPE</code></td>
      <td><code>6</code></td>
      <td>
        A result node-set containing snapshots of all the nodes matching the
        expression. The nodes may not necessarily be in the same order that they
        appear in the document.
      </td>
    </tr>
    <tr>
      <td><code>ORDERED_NODE_SNAPSHOT_TYPE</code></td>
      <td><code>7</code></td>
      <td>
        A result node-set containing snapshots of all the nodes matching the
        expression. The nodes in the result set are in the same order that they
        appear in the document.
      </td>
    </tr>
    <tr>
      <td><code>ANY_UNORDERED_NODE_TYPE</code></td>
      <td><code>8</code></td>
      <td>
        A result node-set containing any single node that matches the
        expression. The node is not necessarily the first node in the document
        that matches the expression.
      </td>
    </tr>
    <tr>
      <td><code>FIRST_ORDERED_NODE_TYPE</code></td>
      <td><code>9</code></td>
      <td>
        A result node-set containing the first node in the document that matches
        the expression.
      </td>
    </tr>
  </tbody>
</table>

## Examples

The following example shows the use of the `resultType` property.

### HTML

```html
<div>XPath example</div>
<div>Is XPath result a node set: <output></output></div>
```

### JavaScript

```js
const xpath = "//div";
const result = document.evaluate(
  xpath,
  document,
  null,
  XPathResult.ANY_TYPE,
  null,
);
document.querySelector("output").textContent =
  result.resultType >= XPathResult.UNORDERED_NODE_ITERATOR_TYPE &&
  result.resultType <= XPathResult.FIRST_ORDERED_NODE_TYPE;
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XPathResult/resultType)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XPathResult/resultType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XPathResult/resultType)
