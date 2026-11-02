---
title: 'MDN — Node: firstChild property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/firstChild
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c5241e2e5d83c7bf788409ebabf8ba1b63d1ce09bb9dbe1162e6a62ec96aed0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
---

# MDN — Node: firstChild property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [Node](Web-API-Node--b814dc1657.md) · [Text](Web-API-Text--2792566aeb.md) · [Handling whitespace](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/firstChild) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/firstchild/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/firstchild/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Node.firstChild`

## Reference text

The read-only **`firstChild`** property of the [Node](Web-API-Node--b814dc1657.md) interface
returns the node's first child in the tree,
or `null` if the node has no children.

If the node is a [Document](Web-API-Document--50ea3a2869.md),
this property returns the first node in the list of its direct children.

> [!NOTE]
> This property returns any type of node that is the first child of this one.
> It may be a [Text](Web-API-Text--2792566aeb.md) or a [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment) node.
> If you want to get the first [Element](Web-API-Element--269bf6482f.md) that is a child of another element,
> consider using [Element.firstElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Element/firstElementChild).

## Value

A [Node](Web-API-Node--b814dc1657.md), or `null` if there are none.

## Example

This example demonstrates the use of `firstChild` and how whitespace nodes
might interfere with using this property.

```html
<p id="para-01">
  <span>First span</span>
</p>
```

```js
const p01 = document.getElementById("para-01");
console.log(p01.firstChild.nodeName);
```

In the above, the console will show '#text'
because a text node is inserted to maintain the whitespace between the end of the
opening `<p>` and `<span>` tags. **Any**
[whitespace](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md)
will create a `#text` node, from a single space to multiple spaces, returns,
tabs, and so on.

Another `#text` node is inserted between the closing
`</span>` and `</p>` tags.

If this whitespace is removed from the source, the #text nodes are not inserted and the
span element becomes the paragraph's first child.

```html
<p id="para-01"><span>First span</span></p>
```

```js
const p01 = document.getElementById("para-01");
console.log(p01.firstChild.nodeName);
```

Now the console will show 'SPAN'.

To avoid the issue with `node.firstChild` returning `#text` or
`#comment` nodes, [Element.firstElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Element/firstElementChild) can be used to
return only the first element node.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/firstChild)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/firstChild)

## See also

- [Element.firstElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Element/firstElementChild)
- [Node.lastChild](https://developer.mozilla.org/en-US/docs/Web/API/Node/lastChild)
