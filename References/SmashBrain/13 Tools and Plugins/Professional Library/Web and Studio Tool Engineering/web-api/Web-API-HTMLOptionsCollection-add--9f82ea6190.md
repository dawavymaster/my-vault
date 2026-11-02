---
title: 'MDN — HTMLOptionsCollection: add() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection/add
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 913d5694cf48f3ff713040516a4a3c96b58aed9317868087c300721c993f74c9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
---

# MDN — HTMLOptionsCollection: add() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md) · [`<optgroup>` HTML option group element](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) · [`<option>` HTML option element](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) · [`<select>` HTML select element](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection/add) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloptionscollection/add/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloptionscollection/add/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLOptionsCollection.add`

## Reference text

The **`add()`** method of the [HTMLOptionsCollection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection) interface adds an [HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md) or [HTMLOptGroupElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptGroupElement) to this `HTMLOptionsCollection`.

## Syntax

```js-nolint
add(item)
add(item, before)
```

### Parameters

- `item`
  - : An [HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md) or [HTMLOptGroupElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptGroupElement).
- `before` *[optional]*
  - : An element of the collection, or a numeric 0-based index representing the element that the `item` should be inserted before. If omitted, `null`, or the index does not exist, the new element is appended to the end of the collection.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `item` passed to the method is an ancestor of the element into which it is to be inserted.

## Description

By default, the `add()` appends the [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) or [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) passed as the parameter to the end of the collection. You can define where the added `<option>` or `<optgroup>` should be placed by specifying the `before` parameter. The `before` is the `<option>` element or a numeric `0`-based index of the `<option>` element the added element should precede.

If the `before` parameter is null or out of range (or omitted), the `<option>` or `<optgroup>` will be appended as the last element in the collection, outside of any [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md). If the `<option>` referenced by the `before` parameter is in an [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md), an added `HTMLOptionElement` will be in the same group.

The `<optgroup>` element can only contain `<option>` elements as child nodes. The `add()` method will successfully add an `HTMLOptGroupElement` to the end of the `HTMLOptionsCollection` or between `<optgroup>` elements only. In other words, attempting to add an `HTMLOptGroupElement` before an `<option>` within an `<optgroup>` may silently fail if the `<option>` referenced by the `before` parameter is not the first `<option>` within its `<optgroup>`.

## Examples

```js
const optionList = document.querySelector("select").options;
const firstOption = document.createElement("option");
firstOption.text = "new item";
optionList.add(firstOption, 0); // added as the first item
optionList.add(optionList[0]); // moves the first item to the end
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection/add)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection/add)

## See also

- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md)
- [HTMLOptionsCollection.remove](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection/remove)
- [HTMLOptionsCollection.length](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection/length)
- [HTMLOptionsCollection.selectedIndex](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection/selectedIndex)
