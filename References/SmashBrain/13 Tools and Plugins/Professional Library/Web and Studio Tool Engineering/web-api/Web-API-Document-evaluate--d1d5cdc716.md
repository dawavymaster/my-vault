---
title: 'MDN — Document: evaluate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/evaluate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 442daaba35f883e34a38232d90cd5a118bab6964b10befe4f68d98768ec5263d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 837
---

# MDN — Document: evaluate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: getElementById() method](Web-API-Document-getElementById--c9318a2dca.md) · [XPathResult](Web-API-XPathResult--01eddaee6e.md) · [XPath](../web-xml/Web-XML-XPath--ac7adad541.md) · [Introduction to using XPath in JavaScript](../web-xml/Web-XML-XPath-Guides-Introduction_to_using_XPath_in_JavaScript--c089d8e7f7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/evaluate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/evaluate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/evaluate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.evaluate`

## Reference text

The **`evaluate()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface selects elements based on the [XPath](../web-xml/Web-XML-XPath--ac7adad541.md)
expression given in parameters.

XPath expressions can be evaluated on both HTML and XML documents.

## Syntax

```js-nolint
evaluate(xpathExpression, contextNode, namespaceResolver, resultType, result)
```

### Parameters

- `xpathExpression`
  - : A string representing the _xpath_ to be evaluated.
- `contextNode`
  - : The _context node_ for the query.
    It's common to pass `document` as the context node.
- `namespaceResolver` *[optional]*
  - : A function that will be passed any namespace prefixes
    and should return a string representing the namespace URI associated with that prefix.
    It will be used to resolve prefixes within the _xpath_ itself,
    so that they can be matched with the document.
    The value `null` is common for HTML documents or when no namespace prefixes are used.
    If omitted, it defaults to `null`.
- `resultType` *[optional]*
  - : An integer that corresponds to the type of `XPathResult` to return.
    If omitted, it defaults to `ANY_TYPE` (`0`).
    The following values are possible:
    - `ANY_TYPE` (`0`)
      - : Whatever type naturally results from the given expression.
    - `NUMBER_TYPE` (`1`)
      - : A result set containing a single number. Useful, for example, in an
        _xpath_ expression using the `count()` function.
    - `STRING_TYPE` (`2`)
      - : A result set containing a single string.
    - `BOOLEAN_TYPE` (`3`)
      - : A result set containing a single boolean value. Useful, for example, an
        _xpath_ expression using the `not()` function.
    - `UNORDERED_NODE_ITERATOR_TYPE` (`4`)
      - : A result set containing all the nodes matching the expression. The nodes
        in the result set are not necessarily in the same order they appear in
        the document.
        > [!NOTE]
        > Results of this type contain references to nodes in the document.
        > Modifying a node will invalidate the iterator.
        > After modifying a node, attempting to iterate through the results will result in an error.
    - `ORDERED_NODE_ITERATOR_TYPE` (`5`)
      - : A result set containing all the nodes matching the expression. The nodes
        in the result set are in the same order they appear in the document.
        > [!NOTE]
        > Results of this type contain references to nodes in the document.
        > Modifying a node will invalidate the iterator.
        > After modifying a node, attempting to iterate through the results will result in an error.
    - `UNORDERED_NODE_SNAPSHOT_TYPE` (`6`)
      - : A result set containing snapshots of all the nodes matching the
        expression. The nodes in the result set are not necessarily in the same
        order they appear in the document.
        > [!NOTE]
        > Results of this type are snapshots, which are essentially lists of matched nodes.
        > You can make changes to the document by altering snapshot nodes.
        > Modifying the document doesn't invalidate the snapshot;
        > however, if the document is changed, the snapshot may not correspond to the current state of the document,
        > since nodes may have moved, been changed, added, or removed.
    - `ORDERED_NODE_SNAPSHOT_TYPE` (`7`)
      - : A result set containing snapshots of all the nodes matching the
        expression. The nodes in the result set are in the same order they
        appear in the document.
        > [!NOTE]
        > Results of this type are snapshots, which are essentially lists of matched nodes.
        > You can make changes to the document by altering snapshot nodes.
        > Modifying the document doesn't invalidate the snapshot;
        > however, if the document is changed, the snapshot may not correspond to the current state of the document,
        > since nodes may have moved, been changed, added, or removed.
    - `ANY_UNORDERED_NODE_TYPE` (`8`)
      - : A result set containing any single node that matches the expression. The
        node is not necessarily the first node in the document that matches the
        expression.
    - `FIRST_ORDERED_NODE_TYPE` (`9`)
      - : A result set containing the first node in the document that matches the
        expression.

- `result` *[optional]*
  - : An existing `XPathResult` to use for the results. If set to `null` or omitted, the method will create and return a new `XPathResult`.

### Return value

An [XPathResult](Web-API-XPathResult--01eddaee6e.md) linking to the selected nodes. If `result` was `null`, it is a new object,
if not, it is the same object as the one passed as the `result` parameter.

## Examples

### Finding all H2 headings by XPath

```js
const headings = document.evaluate(
  "/html/body//h2",
  document,
  null,
  XPathResult.ANY_TYPE,
  null,
);
/* Search the document for all h2 elements.
 * The result will likely be an unordered node iterator. */
let thisHeading = headings.iterateNext();
let alertText = "Level 2 headings in this document are:\n";
while (thisHeading) {
  alertText += `${thisHeading.textContent}\n`;
  thisHeading = headings.iterateNext();
}
alert(alertText); // Alerts the text of all h2 elements
```

Note, in the above example, a more verbose _xpath_ is preferred over common shortcuts
such as `//h2`. Generally, more specific _xpath_ selectors, as in the above
example, usually give a significant performance improvement, especially on very large
documents. This is because the evaluation of the query does not waste time
visiting unnecessary nodes. Using // is generally slow as it visits _every_
node from the root and all subnodes looking for possible matches.

Further optimization can be achieved by careful use of the context parameter. For
example, if you know the content you are looking for is somewhere inside the body tag,
you can use this:

```js
document.evaluate(".//h2", document.body, null, XPathResult.ANY_TYPE, null);
```

Notice in the above `document.body` has been used as the context instead of
`document` so the _xpath_ starts from the body element. (In this example, the
`"."` is important to indicate that the querying should start from the
context node, document.body. If the "." was left out (leaving `//h2`) the
query would start from the root node (`html`) which would be more
wasteful.)

See [Introduction to using XPath in JavaScript](../web-xml/Web-XML-XPath-Guides-Introduction_to_using_XPath_in_JavaScript--c089d8e7f7.md) for more information.

### Getting element by xml:id

This function is a replacement for [Document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md) for when you need to search by `xml:id` instead.

```js
function getElementByIdWrapper(xmlDoc, id) {
  return xmlDoc.evaluate(
    `//*[@xml:id="${id}"]`,
    xmlDoc,
    () => "http://www.w3.org/XML/1998/namespace",
    XPathResult.FIRST_ORDERED_NODE_TYPE,
    null,
  ).singleNodeValue;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/evaluate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/evaluate)

## See also

- [Document.createExpression()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createExpression)
- [XPathResult](Web-API-XPathResult--01eddaee6e.md)
