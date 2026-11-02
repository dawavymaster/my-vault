---
title: MDN — HTMLCollection
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0567a1b0ac2cf336c9dc8566d91fe688439e252eeaead64d0e25a46554f106fc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 417
---

# MDN — HTMLCollection

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: getElementsByClassName() method](Web-API-Document-getElementsByClassName--cd9408fc37.md) · [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) · [NodeList](Web-API-NodeList--2c2c092e66.md) · [The arguments object](../web-javascript/Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.from()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcollection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcollection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLCollection`

## Reference text

The **`HTMLCollection`** interface represents a generic collection (array-like object similar to [arguments](../web-javascript/Web-JavaScript-Reference-Functions-arguments--1186fc355a.md)) of elements (in document order) and offers methods and properties for selecting from the list.

An `HTMLCollection` in the HTML DOM is live; it is automatically updated when the underlying document is changed. For this reason it is a good idea to make a copy (e.g., using [Array.from](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md)) to iterate over if adding, moving, or removing nodes.

This interface is called `HTMLCollection` for historical reasons, because before the modern DOM, collections implementing this interface could only have HTML elements as their items.

This interface was an [attempt to create an unmodifiable list](https://stackoverflow.com/questions/74630989/why-use-domstringlist-rather-than-an-array/74641156#74641156) and only continues to be supported to not break code that's already using it. Modern APIs represent list structures using types based on JavaScript [arrays](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), thus making many array methods available, and at the same time imposing additional semantics on their usage (such as making their items read-only).

These historical reasons do not mean that you as a developer should avoid `HTMLCollection`. You don't create `HTMLCollection` objects yourself, but you get them from APIs such as [Document.getElementsByClassName()](Web-API-Document-getElementsByClassName--cd9408fc37.md), and these APIs are not deprecated. However, be careful of the semantic differences from a real array.

## Instance properties

- [HTMLCollection.length](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection/length) *[read-only]*
  - : Returns the number of items in the collection.

## Instance methods

- [HTMLCollection.item()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection/item)
  - : Returns the specific element at the given zero-based `index` into the list. Returns `null` if the `index` is out of range.

    An alternative to accessing `collection[i]` (which instead returns `undefined` when `i` is out-of-bounds). This is mostly useful for non-JavaScript DOM implementations.

- [HTMLCollection.namedItem()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection/namedItem)
  - : Returns the specific node whose ID or, as a fallback, name matches the string specified by `name`. Matching by name is only done as a last resort, only in HTML, and only if the referenced element supports the `name` attribute. Returns `null` if no node exists by the given name.

    An alternative to accessing `collection[name]` (which instead returns `undefined` when `name` does not exist). This is mostly useful for non-JavaScript DOM implementations.

## Usage in JavaScript

`HTMLCollection` also exposes its members as properties by name and index. HTML IDs may contain `:` and `.` as valid characters, which would necessitate using bracket notation for property access. Currently, an `HTMLCollection` object does not recognize purely numeric IDs, which would cause conflict with the array-style access, though HTML does permit these.

For example, assuming there is one `<form>` element in the document and its `id` is `myForm`:

```js
let elem1, elem2;

// document.forms is an HTMLCollection

elem1 = document.forms[0];
elem2 = document.forms.item(0);

alert(elem1 === elem2); // shows: "true"

elem1 = document.forms.myForm;
elem2 = document.forms.namedItem("myForm");

alert(elem1 === elem2); // shows: "true"

elem1 = document.forms["named.item.with.periods"];
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection)

## See also

- [NodeList](Web-API-NodeList--2c2c092e66.md)
- [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md), [HTMLOptionsCollection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection)
