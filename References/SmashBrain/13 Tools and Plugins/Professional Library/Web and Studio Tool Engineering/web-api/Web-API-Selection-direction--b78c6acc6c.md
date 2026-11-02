---
title: 'MDN — Selection: direction property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Selection/direction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ba8b169618c37f6cf2ea30580c82cbd78f724237782139d679bc943b189683c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 331
---

# MDN — Selection: direction property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: selectionchange event](Web-API-Document-selectionchange_event--6971dcaf48.md) · [Selection](Web-API-Selection--72c9e5cc5c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Selection/direction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection/direction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection/direction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Selection.direction`

## Reference text

The **`direction`** read-only property of the [Selection](Web-API-Selection--72c9e5cc5c.md) interface is a string that provides the direction of the current selection.

The value is determined by the order in which the user chooses the boundary points of the selection.
For example, a user might make a selection by clicking a starting boundary point, dragging the cursor, and releasing at an end boundary point.
If the end boundary point is later in the document than the start point, then the direction is "forwards", while the direction is "backwards" if the end point is before the start point within the document.
The value is "directionless" if no direction is implied by the user. For example, if the user made the selection by double-clicking on a word or element, or the selection was made programmatically.

The direction does not change if a selection's range is mutated, for example, using methods like [Range.selectNode()](https://developer.mozilla.org/en-US/docs/Web/API/Range/selectNode).

## Value

A string describing the type of the current selection.
Possible values are:

- `backward`
  - : The selection is backwards.
- `forward`
  - : The selection is forwards.
- `none`
  - : No selection has been made, or the selection is directionless.

## Examples

This example allows you to test how the `direction` property works by logging the current direction of text selected within a paragraph.

### HTML

The HTML just displays a paragraph element with some text that you can select.

```html
<p id="text-box">
  Select text in this paragraph to see the selection direction.
</p>
```

Note that there is also a "hidden" logging box (and associated code), following the pattern in the [Display a single entry log](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Page_structures/Live_samples#displaying_a_single_entry_log) guide for writing live samples.

```css hidden
#log {
  height: 50px;
  padding: 0.5rem;
  margin: 5px;
  border: 1px solid black;
}
```

```html hidden
<pre id="log"></pre>
```

### JavaScript

```js hidden
const logElement = document.querySelector("#log");

function log(text) {
  logElement.innerText = text;
}
```

The code checks whether the `direction` property is defined, and if so, adds a listener for the [`selectionchange` event](Web-API-Document-selectionchange_event--6971dcaf48.md), which gets the current selection and logs its direction.
If the property is not supported, the code logs this fact and hides the text for selection.

```js
const input = document.getElementById("text-box");

if ("direction" in Selection.prototype) {
  document.addEventListener("selectionchange", () => {
    const selection = window.getSelection();
    log(`Selection direction: ${selection.direction}`);
  });
} else {
  log("direction property not defined");
  input.hidden = true;
}
```

### Result

If the property is supported, select text using double click, and select-drag-release in different directions.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection/direction)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection/direction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection/direction)

## See also

- [Selection](Web-API-Selection--72c9e5cc5c.md)
