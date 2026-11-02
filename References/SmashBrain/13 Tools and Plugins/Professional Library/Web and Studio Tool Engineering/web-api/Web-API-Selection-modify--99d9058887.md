---
title: 'MDN — Selection: modify() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Selection/modify
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2ed8352dc2e5cc909458deed88af69a2161a4b102259b4cc5d1520c6412c36f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — Selection: modify() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Selection](Web-API-Selection--72c9e5cc5c.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Selection/modify) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection/modify/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection/modify/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Selection.modify`

## Reference text

The **`Selection.modify()`** method applies a change to the
current selection or cursor position, using simple textual commands.

## Syntax

```js-nolint
modify(alter, direction, granularity)
```

### Parameters

- `alter`
  - : The type of change to apply. Specify `"move"` to move the current cursor
    position or `"extend"` to extend the current selection.
- `direction`
  - : The direction in which to adjust the current selection. You can specify
    `"forward"` or `"backward"` to adjust in the appropriate
    direction based on the language at the selection point. If you want to adjust in a
    specific direction, you can specify `"left"` or `"right"`.
- `granularity`
  - : The distance to adjust the current selection or cursor position. You can move by
    `"character"`, `"word"`, `"sentence"`,
    `"line"`, `"paragraph"`, `"lineboundary"`,
    `"sentenceboundary"`, `"paragraphboundary"`, or
    `"documentboundary"`.

> [!NOTE]
> Firefox does **not** implement
> `"sentence"`, `"paragraph"`, `"sentenceboundary"`,
> `"paragraphboundary"`, or `"documentboundary"`. WebKit and Blink
> do.

> [!NOTE]
> Starting in Firefox 5, the `"word"`
> granularity no longer includes the following space, regardless of the default platform
> behavior. This makes the behavior more consistent, as well as making it work the same
> way WebKit used to work, but unfortunately they have recently changed their behavior.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

This example demonstrates the various `granularity` options for modifying a
selection. Click somewhere inside the example (optionally selecting some text), and then
click the button to expand the selection.

### HTML

```html
<p>
  Click somewhere in this example. Then click the button below to expand the
  selection. Watch what happens!
</p>
<p>
  Et harum quidem rerum facilis est et expedita distinctio. Nam libero tempore,
  cum soluta nobis est eligendi optio cumque nihil impedit quo minus id quod
  maxime placeat facere possimus, omnis voluptas assumenda est, omnis dolor
  repellendus.
</p>

<label for="granularity">Granularity:</label>
<select id="granularity">
  <option value="character">Character</option>
  <option value="word">Word</option>
  <option value="sentence">Sentence</option>
  <option value="line">Line</option>
  <option value="paragraph">Paragraph</option>
  <option value="lineboundary">Line Boundary</option>
  <option value="sentenceboundary">Sentence Boundary</option>
  <option value="paragraphboundary">Paragraph Boundary</option>
  <option value="documentboundary">Document Boundary</option>
</select>

<br /><br />

<button>Extend selection</button>
```

### JavaScript

```js
let select = document.querySelector("select");
let button = document.querySelector("button");

button.addEventListener("click", modify);

function modify() {
  let selection = window.getSelection();
  selection.modify("extend", "forward", select.value);
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection/modify)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection/modify)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection/modify)

## See also

- [Selection](Web-API-Selection--72c9e5cc5c.md), the interface it belongs to.
