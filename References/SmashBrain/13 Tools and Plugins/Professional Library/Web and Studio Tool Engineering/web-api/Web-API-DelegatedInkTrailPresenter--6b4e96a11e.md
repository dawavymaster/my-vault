---
title: MDN — DelegatedInkTrailPresenter
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff32a7274987d9a23112cec1cd82b15d0dce4e13352953586704a29057315583
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 245
upstream_status:
- experimental
---

# MDN — DelegatedInkTrailPresenter

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DelegatedInkTrailPresenter: updateInkTrailStartPoint() method](Web-API-DelegatedInkTrailPresenter-updateInkTrailStartPoint--43b1899a76.md) · [Element](Web-API-Element--269bf6482f.md) · [Ink API](Web-API-Ink_API--60a441bb59.md) · [PointerEvent](Web-API-PointerEvent--df12ce172a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/delegatedinktrailpresenter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/delegatedinktrailpresenter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DelegatedInkTrailPresenter`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter)

The **`DelegatedInkTrailPresenter`** interface of the [Ink API](Web-API-Ink_API--60a441bb59.md) provides the ability to instruct the OS-level compositor to render ink strokes between pointer event dispatches.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter)

## Instance properties

- [expectedImprovement](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter/expectedImprovement) *[deprecated]* [Upstream template: Non-standard_Inline] *[read-only]*
  - : Returns a value, in milliseconds, indicating the latency improvement that can be expected using this presenter.
- [presentationArea](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter/presentationArea) *[experimental]* *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) inside which rendering of ink strokes is confined.

## Instance methods

- [updateInkTrailStartPoint()](Web-API-DelegatedInkTrailPresenter-updateInkTrailStartPoint--43b1899a76.md) *[experimental]*
  - : Passes the [PointerEvent](Web-API-PointerEvent--df12ce172a.md) that was used as the last rendering point for the current frame, allowing the OS-level compositor to render a delegated ink trail ahead of the next pointer event being dispatched.

## Example

In this example, we draw a trail onto a 2D canvas. Near the start of the code, we call [Ink.requestPresenter()](https://developer.mozilla.org/en-US/docs/Web/API/Ink/requestPresenter), passing it the canvas as the presentation area for it to take care of and storing the promise it returns in the `presenter` variable.

Later on, in the `pointermove` event listener, the new position of the trailhead is drawn onto the canvas each time the event fires. In addition, the `DelegatedInkTrailPresenter` object returned when the `presenter` promise fulfills has its [updateInkTrailStartPoint()](Web-API-DelegatedInkTrailPresenter-updateInkTrailStartPoint--43b1899a76.md) method invoked; this is passed:

- The last trusted pointer event representing the rendering point for the current frame.
- A `style` object containing color and diameter settings.

The result is that a delegated ink trail is drawn ahead of the default browser rendering on the app's behalf, in the specified style, until the next time it receives a `pointermove` event.

```js
const ctx = canvas.getContext("2d");
let presenter = navigator.ink.requestPresenter({ presentationArea: canvas });
let moveCnt = 0;
let style = { color: "rgb(0 0 255 / 100%)", diameter: 10 };

function getRandomInt(min, max) {
  min = Math.ceil(min);
  max = Math.floor(max);
  return Math.floor(Math.random() * (max - min + 1)) + min;
}

canvas.addEventListener("pointermove", (evt) => {
  const pointSize = 10;
  ctx.fillStyle = "black";
  ctx.fillRect(evt.pageX, evt.pageY, pointSize, pointSize);
  if (moveCnt === 50) {
    let r = getRandomInt(0, 255);
    let g = getRandomInt(0, 255);
    let b = getRandomInt(0, 255);
    style = {
      color: `rgb(${r} ${g} ${b} / 100%)`,
      diameter: 10,
    };
    moveCnt = 0;
    document.getElementById("div").style.backgroundColor =
      `rgb(${r} ${g} ${b} / 100%)`;
  }
  moveCnt += 1;
  presenter.then((v) => {
    v.updateInkTrailStartPoint(evt, style);
  });
});

window.addEventListener("pointerdown", (evt) => {
  evt.pointerId;
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
});

canvas.width = window.innerWidth;
canvas.height = window.innerHeight;
```

> [!NOTE]
> See this example running live — [Delegated ink trail](https://mabian-ms.github.io/delegated-ink-trail.html).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DelegatedInkTrailPresenter)
