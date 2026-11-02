---
title: 'MDN — HTMLFormControlsCollection: namedItem() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection/namedItem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d5f8c2691f7da7c5782538bd394b9bcf5047f07eb8542f9e59456c7a4b01aa5e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — HTMLFormControlsCollection: namedItem() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection/namedItem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformcontrolscollection/nameditem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformcontrolscollection/nameditem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLFormControlsCollection.namedItem`

## Reference text

The **`HTMLFormControlsCollection.namedItem()`** method returns
the [RadioNodeList](https://developer.mozilla.org/en-US/docs/Web/API/RadioNodeList) or the [Element](Web-API-Element--269bf6482f.md) in the collection whose
`name` or `id` match the specified name, or `null` if
no node matches.

Note that this version of `namedItem()` hides the one inherited from
[HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md). Like that one, in JavaScript, using the array bracket
syntax with a [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), like `collection["value"]` is
equivalent to `collection.namedItem("value")`.

## Syntax

```js-nolint
namedItem(name)
[name]
```

### Parameters

- `name`
  - : A string which will be used to match against the `name` or `id` attributes of the controls in this `HTMLFormControlsCollection` object.

### Return value

- A [RadioNodeList](https://developer.mozilla.org/en-US/docs/Web/API/RadioNodeList) if there are multiple elements with the given `name` or `id`,
- An [Element](Web-API-Element--269bf6482f.md) if there is exactly one element with the given `name` or `id`, or
- [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) if no element has the given `name` or `id`.

> [!NOTE]
> The returned [RadioNodeList](https://developer.mozilla.org/en-US/docs/Web/API/RadioNodeList) is live, meaning that its contents automatically update if elements that match the given name are added to or removed from the collection. Furthermore, it may contain non-radio input elements despite the collection's name.

## Examples

### Using namedItem()

#### HTML

```html
<form>
  <label for="yes">Yes</label>
  <input id="yes" name="my-radio" type="radio" />
  <label for="no">No</label>
  <input id="no" name="my-radio" type="radio" />
  <label for="maybe">Maybe</label>
  <input id="maybe" name="my-radio" type="radio" />
  <br />
  <label for="checkbox1">Checkbox</label>
  <input id="checkbox1" name="my-form-control" type="checkbox" />
</form>

<div id="output"></div>
```

```css hidden
div {
  margin: 1rem 0;
}
```

#### JavaScript

```js
const form = document.querySelector("form");
const items = form.elements.namedItem("my-radio");

const output = document.querySelector("#output");
const itemIDs = Array.from(items)
  .map((item) => `"${item.id}"`)
  .join(", ");

const item2 = form.elements.namedItem("my-form-control");
output.textContent = `My items: ${itemIDs}
My single item: "${item2.id}"`;
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection/namedItem)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection/namedItem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection/namedItem)

## See also

- [HTMLCollection.namedItem](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection/namedItem) that it replaces
