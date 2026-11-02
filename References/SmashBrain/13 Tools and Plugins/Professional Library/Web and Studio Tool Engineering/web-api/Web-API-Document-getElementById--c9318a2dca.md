---
title: 'MDN — Document: getElementById() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementById
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 67fde136a0b36145d40e74ad0cf07bd91ff7e81bdeabed383427cbcd2ed0a180
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 445
---

# MDN — Document: getElementById() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: evaluate() method](Web-API-Document-evaluate--d1d5cdc716.md) · [Document: querySelector() method](Web-API-Document-querySelector--9e4e04059a.md) · [Document: querySelectorAll() method](Web-API-Document-querySelectorAll--02146c012d.md) · [Element](Web-API-Element--269bf6482f.md) · [Node: insertBefore() method](Web-API-Node-insertBefore--2ad499840a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementById) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getelementbyid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getelementbyid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.getElementById`

## Reference text

The **`getElementById()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface returns an [Element](Web-API-Element--269bf6482f.md) object representing the element whose [id](https://developer.mozilla.org/en-US/docs/Web/API/Element/id) property matches the specified string. Since element IDs are required to be unique if specified, they're a useful way to get access to a specific element quickly.

If you need to get access to an element which doesn't have an ID, you can use [querySelector()](Web-API-Document-querySelector--9e4e04059a.md) to find the element using any [selector](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20selector).

> [!NOTE]
> IDs should be unique inside a document. If two or more elements in a document have the same ID, this method returns the first element found.

## Syntax

```js-nolint
getElementById(id)
```

> [!NOTE]
> The capitalization of `"Id"` in the name of this method _must_ be correct for the code to function; `getElementByID()` is _not_ valid and will not work, however natural it may seem.

### Parameters

- `id`
  - : The ID of the element to locate. The ID is a case-sensitive string which is unique within the document; only one element should have any given ID.

### Return value

An [Element](Web-API-Element--269bf6482f.md) object describing the DOM element object matching the specified ID, or `null` if no matching element was found in the document.

## Examples

### HTML

```html
<p id="para">Some text here</p>
<button>blue</button>
<button>red</button>
```

### JavaScript

```js
function changeColor(newColor) {
  const elem = document.getElementById("para");
  elem.style.color = newColor;
}

document.querySelectorAll("button").forEach((button) => {
  button.addEventListener("click", (event) => {
    changeColor(event.target.textContent.toLowerCase());
  });
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementById)

## Usage notes

Unlike some other element-lookup methods such as [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md) and [Document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md), `getElementById()` is only available as a method of the global `document` object, and _not_ available as a method on all element objects in the DOM. Because ID values must be unique throughout the entire document, there is no need for "local" versions of the function.

### Example

```html
<div id="parent-id">
  <p>hello word1</p>
  <p id="test1">hello word2</p>
  <p>hello word3</p>
  <p>hello word4</p>
</div>
```

```js
const parentDOM = document.getElementById("parent-id");
const test1 = parentDOM.getElementById("test1");
```

If there is no element with the given `id`, this function returns `null`. Note that the `id` parameter is case-sensitive, so `document.getElementById("Main")` will return `null` instead of the element `<div id="main">` because "M" and "m" are different for the purposes of this method.

Elements not in the document are not searched by `getElementById()`. When creating an element and assigning it an ID, you have to insert the element into the document tree with [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md) or a similar method before you can access it with `getElementById()`:

```js
const element = document.createElement("div");
element.id = "test";
const el = document.getElementById("test"); // el will be null!
```

In non-HTML documents, the DOM implementation must have information on which attributes are of type ID. Attributes with the name "id" are not of type ID unless so defined in the document's DTD. The `id` attribute is defined to be of ID type in the common cases of [XHTML](https://developer.mozilla.org/en-US/docs/Glossary/XHTML), XUL, and others. Implementations that do not know whether attributes are of type ID or not are expected to return `null`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementById)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementById)

## See also

- [Document](Web-API-Document--50ea3a2869.md) reference for other methods and properties you can use to get references to elements in the document.
- [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md) for selectors via queries like `'div.myclass'`
- [Document.evaluate()](Web-API-Document-evaluate--d1d5cdc716.md) - has a utility method for selecting by `xml:id` in [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML) documents
