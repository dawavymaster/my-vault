---
title: 'MDN — Element: namespaceURI property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/namespaceURI
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87c66852fc44fdd8c83198753489575a627445a0e6ace5fc9e03a22e4e383b2a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — Element: namespaceURI property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr: namespaceURI property](Web-API-Attr-namespaceURI--b3990c0dba.md) · [Document: createElementNS() method](Web-API-Document-createElementNS--231977e422.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/namespaceURI) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/namespaceuri/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/namespaceuri/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.namespaceURI`

## Reference text

The **`Element.namespaceURI`** read-only property returns the namespace URI of the element, or `null` if the element is not in a namespace.

## Value

A string, or `null`.

## Examples

In this snippet, an element is being examined for its [localName](https://developer.mozilla.org/en-US/docs/Web/API/Element/localName) and its `namespaceURI`. If the `namespaceURI` returns the XUL namespace and the `localName` returns "browser", then the node is understood to be a XUL `<browser/>`.

```js
if (
  element.localName === "browser" &&
  element.namespaceURI ===
    "http://www.mozilla.org/keymaster/gatekeeper/there.is.only.xul"
) {
  // this is a XUL browser
}
```

## Notes

This is not a computed value that is the result of a namespace lookup based on an examination of the namespace declarations in scope. The namespace URI of a node is frozen at the node creation time.

The namespace URI for HTML elements in HTML documents is [`http://www.w3.org/1999/xhtml`](https://www.w3.org/1999/xhtml/) as in XHTML.

You can create an element with the specified `namespaceURI` using the [`document.createElementNS()`](Web-API-Document-createElementNS--231977e422.md) method.

The DOM does not handle or enforce namespace validation per se. It is up to the DOM application to do any validation necessary. Also note that the namespace prefix, once it is associated with a particular element, cannot be changed.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/namespaceURI)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/namespaceURI)

## See also

- [Element.localName](https://developer.mozilla.org/en-US/docs/Web/API/Element/localName)
- [Element.prefix](https://developer.mozilla.org/en-US/docs/Web/API/Element/prefix)
- [Attr.namespaceURI](Web-API-Attr-namespaceURI--b3990c0dba.md)
