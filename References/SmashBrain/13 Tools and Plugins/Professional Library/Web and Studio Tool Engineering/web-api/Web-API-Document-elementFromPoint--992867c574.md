---
title: 'MDN — Document: elementFromPoint() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/elementFromPoint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 97f0afdd86732cd7ecd5a70d665713aaf06a0fceab669c14a600ca3d1d1d6372
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 284
---

# MDN — Document: elementFromPoint() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: caretPositionFromPoint() method](Web-API-Document-caretPositionFromPoint--14e525f16e.md) · [Element](Web-API-Element--269bf6482f.md) · [`pointer-events` CSS property](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/elementFromPoint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/elementfrompoint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/elementfrompoint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.elementFromPoint`

## Reference text

The **`elementFromPoint()`**
method, available on the [Document](Web-API-Document--50ea3a2869.md) object, returns the topmost [Element](Web-API-Element--269bf6482f.md) at the specified coordinates
(relative to the viewport).

If the element at the specified point belongs to another document (for example, the
document of an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)), that document's parent element is returned
(the `<iframe>` itself). If the element at the given point is anonymous
or XBL generated content, such as a textbox's scroll bars, then the first non-anonymous
ancestor element (for example, the textbox) is returned.

Elements with [pointer-events](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) set to `none` will be ignored,
and the element below it will be returned.

If the method is run on another document (like an `<iframe>`'s
subdocument), the coordinates are relative to the document where the method is being
called.

If the specified point is outside the visible bounds of the document or either
coordinate is negative, the result is `null`.

If you need to find the specific position inside the element, use
[Document.caretPositionFromPoint()](Web-API-Document-caretPositionFromPoint--14e525f16e.md).

## Syntax

```js-nolint
elementFromPoint(x, y)
```

### Parameters

- `x`
  - : The horizontal coordinate of a point, relative to the left edge of the current
    [viewport](../glossary/Glossary-Viewport--80a2af57d9.md).
- `y`
  - : The vertical coordinate of a point, relative to the top edge of the current
    viewport.

### Return value

The topmost [Element](Web-API-Element--269bf6482f.md) object located at the specified coordinates.

## Examples

This example creates two buttons which let you set the current color of the paragraph
element located under the coordinates `(2, 2)`.

### HTML

```html
<p id="para1">Some text here</p>
<button>Blue</button>
<button>Red</button>
```

The HTML provides the paragraph whose color will be affected, as well as two buttons:
one to change the color to blue, and another to change the color to red.

### JavaScript

```js
function changeColor(newColor) {
  const elem = document.elementFromPoint(2, 2);
  elem.style.color = newColor;
}

document.querySelectorAll("button").forEach((button) => {
  button.addEventListener("click", (event) => {
    changeColor(event.target.textContent.toLowerCase());
  });
});
```

The `changeColor()` method obtains the element located at the specified
point, then sets that element's current foreground [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property to the
color specified by the `newColor` parameter.

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/elementFromPoint)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/elementFromPoint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/elementFromPoint)

## See also

- [Document.elementsFromPoint()](https://developer.mozilla.org/en-US/docs/Web/API/Document/elementsFromPoint)
