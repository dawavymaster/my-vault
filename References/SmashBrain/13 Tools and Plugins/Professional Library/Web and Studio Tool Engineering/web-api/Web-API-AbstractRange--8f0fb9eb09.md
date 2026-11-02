---
title: MDN — AbstractRange
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b624bfb72b250ef269c5f5e1c9afefdc894d66c64e3bf68411e8f7183dc40ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1435
---

# MDN — AbstractRange

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: appendChild() method](Web-API-Node-appendChild--4f942c0924.md) · [Range](Web-API-Range--ab92e795b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/abstractrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/abstractrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AbstractRange`

## Reference text

The **`AbstractRange`** abstract interface is the base class upon which all [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) range types are defined. A **range** is an object that indicates the start and end points of a section of content within the document.

> [!NOTE]
> As an abstract interface, you will not directly instantiate an object of type `AbstractRange`. Instead, you will use the [Range](Web-API-Range--ab92e795b9.md) or [StaticRange](Web-API-StaticRange--bf584c6670.md) interfaces. To understand the difference between those two interfaces, and how to choose which is appropriate for your needs, consult each interface's documentation.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange)

## Instance properties

- [collapsed](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/collapsed) *[read-only]*
  - : A Boolean value which is `true` if the range is _collapsed_. A collapsed range is a range whose start position and end position are the same, resulting in a zero-character-long range.
- [endContainer](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/endContainer) *[read-only]*
  - : The [Node](Web-API-Node--b814dc1657.md) object in which the end of the range, as specified by the `endOffset` property, is located.
- [endOffset](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/endOffset) *[read-only]*
  - : An integer value indicating the offset, in characters, from the beginning of the node's contents to the last character of the range represented by the range object. This value must be less than the length of the `endContainer` node.
- [startContainer](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/startContainer) *[read-only]*
  - : The DOM [Node](Web-API-Node--b814dc1657.md) in which the beginning of the range, as specified by the `startOffset` property, is located.
- [startOffset](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/startOffset) *[read-only]*
  - : An integer value indicating the offset, in characters, from the beginning of the node's contents to the first character of the contents referred to by the range object. This value must be less than the length of the node indicated in `startContainer`.

## Instance methods

_The `AbstractRange` interface doesn't provide any methods._

## Usage notes

### Range types

All ranges of content within a [document](Web-API-Document--50ea3a2869.md) are described using instances of interfaces based on `AbstractRange`. There are two such interfaces:

- [Range](Web-API-Range--ab92e795b9.md)
  - : The `Range` interface has been around for a long time and has only recently been redefined to be based upon `AbstractRange` as the need arose to define other forms of range data. `Range` provides methods that allow you to alter the range's endpoints, as well as methods to compare ranges, detect intersections between ranges, and so forth.
- [StaticRange](Web-API-StaticRange--bf584c6670.md)
  - : A `StaticRange` is a basic range which cannot be changed once it's been created. Specifically, as the node tree mutates and changes, the range does not. This is useful when you need to specify a range that will only be used once, since it avoids the performance and resource impact of the more complex [Range](Web-API-Range--ab92e795b9.md) interface.

### Contents of elements

When trying to access the contents of an element, keep in mind that the element itself is a node, but so is any text inside it. In order to set a range endpoint within the text of an element, be sure to find the text node inside the element:

```js
const startElem = document.querySelector("p");
const endElem = startElem.querySelector("span");
const range = document.createRange();

range.setStart(startElem, 0);
range.setEnd(endElem, endElem.childNodes[0].length / 2);
const contents = range.cloneContents();

document.body.appendChild(contents);
```

This example creates a new range, `range`, and sets its starting point to the third child node of the first element. The end point is set to be the middle of the first child of the span, and then the range is used to copy the contents of the range.

### Ranges and the hierarchy of the DOM

In order to define a range of characters within a document in a way that is able to span across zero or more node boundaries, and which is as resilient as possible to changes to the DOM, you can't specify the offset to the first and last characters in the [HTML](../glossary/Glossary-HTML--e5274ed210.md). There are a few good reasons for that.

First, after your page is loaded, the browser isn't thinking in terms of HTML. Once it's been loaded, the page is a tree of DOM [Node](Web-API-Node--b814dc1657.md) objects, so you need to specify the beginning and ending locations of a range in terms of nodes and positions within nodes.

Second, in order to support the mutability of the DOM tree as much as possible, you need a way to represent positions relative to nodes in the tree, rather than global positions within the entire document. By defining points within the document as offsets within a given node, those positions remain consistent with the content even as nodes are added to, removed from, or moved around within the DOM tree—within reason. There are fairly obvious limitations (such as if a node is moved to be after the endpoint of a range, or if the content of a node is heavily altered), but it's far better than nothing.

Third, using node-relative positions to define the start and end positions will generally be easier to make perform well. Rather than having to negotiate the DOM figuring out what your global offset refers to, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) (browser) can instead go directly to the node indicated by the starting position and start from there, working its way forward until it reaches the given offset into the ending node.

To illustrate this, consider the HTML below:

```html
<div class="container">
  <div class="header">
    <img src="..." alt="" class="sitelogo" />
    <h1>The Ultimate Website</h1>
  </div>
  <article>
    <section class="entry" id="entry1">
      <h2>Section 1: An interesting thing…</h2>
      <p>A <em>very</em> interesting thing happened on the way to the forum…</p>
      <aside class="callout">
        <h2>Aside</h2>
        <p>An interesting aside to share with you…</p>
      </aside>
    </section>
  </article>
  <pre id="log"></pre>
</div>
```

After loading the HTML and constructing the DOM representation of the document, the resulting DOM tree looks like this:

[Source image: Diagram of the DOM for a simple web page](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/simpledom.svg)

In this diagram, the nodes representing HTML elements are shown in green. Each row beneath them shows the next layer of depth into the DOM tree. Blue nodes are text nodes, containing the text that gets shown onscreen. Each element's contents are linked below it in the tree, potentially spawning a series of branches below as elements include other elements and text nodes.

If you want to create a range that incorporates the contents of the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element whose contents are `"A <em>very</em> interesting thing happened on the way to the forum…"`, you can do so like this:

```js
const pRange = document.createRange();
pRange.selectNodeContents(document.querySelector("#entry1 p"));
```

Since we wish to select the entire contents of the `<p>` element, including its descendants, this works perfectly.

If we wish to instead copy the text "An interesting thing…" from the [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md)'s heading (an [h2](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element) through the end of the letters "ve" in the [em](../web-html/Web-HTML-Reference-Elements-em--dea393b1c3.md) within the paragraph below it, the following code would work:

```js
const range = document.createRange();
const startNode = document.querySelector("section h2").childNodes[0];
range.setStart(startNode, 11);

const endNode = document.querySelector("#entry1 p em").childNodes[0];
range.setEnd(endNode, 2);

const fragment = range.cloneContents();
```

Here an interesting problem arises—we are capturing content from multiple nodes located at different levels of the DOM hierarchy, and then only part of one of them. What should the result look like?

As it turns out, the DOM specification fortunately addresses this exact issue. For example, in this case, we're calling [cloneContents()](https://developer.mozilla.org/en-US/docs/Web/API/Range/cloneContents) on the range to create a new [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) object providing a DOM subtree which replicates the contents of the specified range. To do this, `cloneContents()` constructs all the nodes needed to preserve the structure of the indicated range, but no more than necessary.

In this example, the start of the specified range is found within the text node below the section's heading, which means that the new `DocumentFragment` will need to contain an [h2](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) and, below it, a text node.

The range's end is located below the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element, so that will be needed within the new fragment. So will the text node containing the word "A", since that's included in the range. Finally, an `<em>` and a text node below it will be added below the `<p>` as well.

The contents of the text nodes are then determined by the offsets into those text nodes given when calling [setStart()](Web-API-Range-setStart--e0c9ad29a6.md) and [setEnd()](Web-API-Range-setEnd--5b34d2af9f.md). Given the offset of 11 into the heading's text, that node will contain "An interesting thing…". Similarly, the last text node will contain "ve", given the request for the first two characters of the ending node.

The resulting document fragment looks like this:

[Source image: A DocumentFragment representing the cloned content](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/dom-fragment.svg)

Notice especially that the contents of this fragment are all _below_ the shared common parent of the topmost nodes within it. The parent `<section>` is not needed to replicate the cloned content, so it isn't included.

## Example

Consider this simple HTML fragment of HTML.

```html
<p><strong>This</strong> is a paragraph.</p>
```

Imagine using a [Range](Web-API-Range--ab92e795b9.md) to extract the word "paragraph" from this. The code to do that looks like the following:

```js
const paraNode = document.querySelector("p");
const paraTextNode = paraNode.childNodes[1];

const range = document.createRange();
range.setStart(paraTextNode, 6);
range.setEnd(paraTextNode, paraTextNode.length - 1);

const fragment = range.cloneContents();
document.body.appendChild(fragment);
```

First we get references to the paragraph node itself as well as to the _second_ child node within the paragraph. The first child is the [strong](../web-html/Web-HTML-Reference-Elements-strong--5d2550fe8b.md) element. The second child is the text node " is a paragraph.".

With the text node reference in hand, we create a new `Range` object by calling [createRange()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createRange) on the `Document` itself. We set the starting position of the range to the sixth character of the text node's string, and the end position to the length of the text node's string minus one. This sets the range to encompass the word "paragraph".

We then finish up by calling [cloneContents()](https://developer.mozilla.org/en-US/docs/Web/API/Range/cloneContents) on the `Range` to create a new [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) object which contains the portion of the document encompassed by the range. After that, we use [appendChild()](Web-API-Node-appendChild--4f942c0924.md) to add that fragment at the end of the document's body, as obtained from [document.body](https://developer.mozilla.org/en-US/docs/Web/API/document/body).

The result looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange)
