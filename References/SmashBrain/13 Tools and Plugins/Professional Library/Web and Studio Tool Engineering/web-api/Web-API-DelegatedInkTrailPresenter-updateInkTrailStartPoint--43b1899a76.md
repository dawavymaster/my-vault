---
title: 'MDN — DelegatedInkTrailPresenter: updateInkTrailStartPoint() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter/updateInkTrailStartPoint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 93b2a3cfcb5f09cd13fc69d4bb5e15b1bf72e4459d420bcbc76cedf226d820e6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 286
upstream_status:
- experimental
---

# MDN — DelegatedInkTrailPresenter: updateInkTrailStartPoint() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DelegatedInkTrailPresenter](Web-API-DelegatedInkTrailPresenter--6b4e96a11e.md) · [PointerEvent](Web-API-PointerEvent--df12ce172a.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter/updateInkTrailStartPoint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/delegatedinktrailpresenter/updateinktrailstartpoint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/delegatedinktrailpresenter/updateinktrailstartpoint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DelegatedInkTrailPresenter.updateInkTrailStartPoint`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter/updateInkTrailStartPoint)

The **`updateInkTrailStartPoint()`** method of the [DelegatedInkTrailPresenter](Web-API-DelegatedInkTrailPresenter--6b4e96a11e.md) interface indicates which [PointerEvent](Web-API-PointerEvent--df12ce172a.md) was used as the last rendering point for the current frame, allowing the OS-level compositor to render a delegated ink trail ahead of the next pointer event being dispatched.

## Syntax

```js-nolint
updateInkTrailStartPoint(event, style)
```

### Parameters

- `event` *[optional]*
  - : A [PointerEvent](Web-API-PointerEvent--df12ce172a.md).
- `style`
  - : An object defining the trail style, which contains the following properties:
    - `color`
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) containing a valid CSS color code, indicating the color the presenter will use when rendering the ink trail.
    - `diameter`
      - : A number representing the diameter the presenter will use when rendering the ink trail.

### Return value

`undefined`.

### Exceptions

- `Error` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : An error is thrown and the operation is aborted if the:
    - `color` property does not contain a valid CSS color code.
    - `diameter` property is not a number or less than 1.
    - [presentationArea](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter/presentationArea) element is removed from the document before or during rendering.

## Examples

### Drawing an ink trail

In this example, we draw a trail onto a 2D canvas. Near the start of the code, we call [Ink.requestPresenter()](https://developer.mozilla.org/en-US/docs/Web/API/Ink/requestPresenter), passing it the canvas as the presentation area for it to take care of and storing the promise it returns in the `presenter` variable.

Later on, in the `pointermove` event listener, the new position of the trailhead is drawn onto the canvas each time the event fires. In addition, the [DelegatedInkTrailPresenter](Web-API-DelegatedInkTrailPresenter--6b4e96a11e.md) object returned when the `presenter` promise fulfills has its `updateInkTrailStartPoint()` method invoked; this is passed:

- The last trusted pointer event representing the rendering point for the current frame.
- A `style` object containing color and diameter settings.

The result is that a delegated ink trail is drawn ahead of the default browser rendering on the app's behalf, in the specified style, until the next time it receives a `pointermove` event.

#### HTML

```html
<canvas id="my-canvas"></canvas>
<div id="div">Delegated ink trail should match the color of this div.</div>
```

#### CSS

```css
div {
  background-color: lime;
  position: fixed;
  top: 1rem;
  left: 1rem;
}
```

#### JavaScript

```js
const canvas = document.getElementById("my-canvas");
const ctx = canvas.getContext("2d");
const presenter = navigator.ink.requestPresenter({ presentationArea: canvas });
let moveCnt = 0;
let style = { color: "lime", diameter: 10 };

function getRandomInt(min, max) {
  min = Math.ceil(min);
  max = Math.floor(max);
  return Math.floor(Math.random() * (max - min + 1)) + min;
}

canvas.addEventListener("pointermove", async (evt) => {
  const pointSize = 10;
  ctx.fillStyle = style.color;
  ctx.fillRect(evt.pageX, evt.pageY, pointSize, pointSize);
  if (moveCnt === 20) {
    const r = getRandomInt(0, 255);
    const g = getRandomInt(0, 255);
    const b = getRandomInt(0, 255);

    style = { color: `rgb(${r} ${g} ${b} / 100%)`, diameter: 10 };
    moveCnt = 0;
    document.getElementById("div").style.backgroundColor =
      `rgb(${r} ${g} ${b} / 60%)`;
  }
  moveCnt += 1;
  await presenter.updateInkTrailStartPoint(evt, style);
});

window.addEventListener("pointerdown", () => {
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
});

canvas.width = window.innerWidth;
canvas.height = window.innerHeight;
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter/updateInkTrailStartPoint)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter/updateInkTrailStartPoint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter/updateInkTrailStartPoint)
