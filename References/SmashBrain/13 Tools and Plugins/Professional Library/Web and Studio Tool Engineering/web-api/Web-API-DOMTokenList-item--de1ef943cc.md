---
title: 'MDN — DOMTokenList: item() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/item
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 13775cb94eabddfe254998dbf5dadd8bd00bdfe7de5eaf3c3d8deb25dd0f5d9c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — DOMTokenList: item() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md) · [`<span>` HTML content span element](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [Property accessors](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/item) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domtokenlist/item/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domtokenlist/item/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMTokenList.item`

## Reference text

The **`item()`** method of the [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) interface returns an item in the list,
determined by its position in the list, its index.

> [!NOTE]
> This method is equivalent as the [bracket notation](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md).
> So `list.item(i)` is the same as `list[i]`.

## Syntax

```js-nolint
item(index)
```

### Parameters

- `index`
  - : A number representing the index of the item you want to return. If it isn't an integer, only the integer part is considered.

### Return value

A string representing the returned item,
or `null` if the number is greater than or equal to the `length` of the list.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `index` cannot be converted to an integer.

## Examples

In the following example we retrieve the list of classes set on a
[span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element as a `DOMTokenList` using
[Element.classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList). We then retrieve the last item in the list using
`item(tokenList.length - 1)`, and write it into the
`<span>`'s [Node.textContent](Web-API-Node-textContent--bc984df7ef.md).

First, the HTML:

```html
<span class="a b c"></span>
```

Now the JavaScript:

```js
const span = document.querySelector("span");
const classes = span.classList;
const item = classes.item(classes.length - 1);
span.textContent = item;
```

The output looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/item)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/item)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/item)
