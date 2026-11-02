---
title: MDN — Ink API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Ink_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e4e8f6335f0e501ae8277bbd4ee70b3d54d9b9269151c17403b5315d7c4980d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 483
upstream_status:
- experimental
---

# MDN — Ink API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DelegatedInkTrailPresenter](Web-API-DelegatedInkTrailPresenter--6b4e96a11e.md) · [DelegatedInkTrailPresenter: updateInkTrailStartPoint() method](Web-API-DelegatedInkTrailPresenter-updateInkTrailStartPoint--43b1899a76.md) · [Pointer events](Web-API-Pointer_events--0fa76f2be1.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Ink_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ink_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ink_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Ink`

## Reference text

[MDN DefaultAPISidebar — Ink API](https://developer.mozilla.org/en-US/docs/Web/API/Ink_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Ink_API)

The Ink API allows browsers to directly make use of available OS-level compositors when drawing pen strokes in an inking app feature, thereby reducing latency and increasing performance.

## Concepts and usage

Inking on the web refers to app features that involve using [pointer events](Web-API-Pointer_events--0fa76f2be1.md) to draw a smooth pen stroke — for example, a drawing app or document signing feature.

Pointers events are usually sent first to the browser process, which then forwards these events to the JavaScript event loop to execute the associated handler functions and render the result in the app. The time delay between the start and finish of this process can be significant, resulting in latency between the user initiating drawing (for example, with a stylus or mouse), and the stroke showing up on the screen.

The Ink API significantly reduces this latency by allowing browsers to bypass the JavaScript event loop entirely. Where possible, browsers will pass such rendering instructions directly to OS-level compositors. If the underlying operating system does not have a specialized OS-level compositor to use for this purpose, browsers will use their own optimized rendering code. This is not as powerful as a compositor, but it still confers some improvements.

> [!NOTE]
> Compositors are part of the rendering machinery that draws the UI to the screen in a browser or operating system. See [Inside look at modern web browser (part 3)](https://developer.chrome.com/blog/inside-browser-part3/) for some interesting insights into how a compositor functions inside a web browser.

The entry point is the [Navigator.ink](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/ink) property, which returns an [Ink](https://developer.mozilla.org/en-US/docs/Web/API/Ink) object for the current document. The [Ink.requestPresenter()](https://developer.mozilla.org/en-US/docs/Web/API/Ink/requestPresenter) method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [DelegatedInkTrailPresenter](Web-API-DelegatedInkTrailPresenter--6b4e96a11e.md) object instance. This instructs the OS-level compositor to render ink strokes between pointer event dispatches in the next available frame in each case.

## Interfaces

- [Ink](https://developer.mozilla.org/en-US/docs/Web/API/Ink) *[experimental]*
  - : Provides access to [DelegatedInkTrailPresenter](Web-API-DelegatedInkTrailPresenter--6b4e96a11e.md) objects for the application to use to render the strokes.
- [DelegatedInkTrailPresenter](Web-API-DelegatedInkTrailPresenter--6b4e96a11e.md) *[experimental]*
  - : Instructs the OS-level compositor to render ink strokes between pointer event dispatches.

### Extensions to other interfaces

- [Navigator.ink](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/ink) *[read-only]* *[experimental]*
  - : Returns an [Ink](https://developer.mozilla.org/en-US/docs/Web/API/Ink) object for the current document.

## Examples

### Drawing an ink trail

In this example, we draw a trail onto a 2D canvas. Near the start of the code, we call [Ink.requestPresenter()](https://developer.mozilla.org/en-US/docs/Web/API/Ink/requestPresenter), passing it the canvas as the presentation area for it to take care of and storing the promise it returns in the `presenter` variable.

Later on, in the `pointermove` event listener, the new position of the trailhead is drawn onto the canvas each time the event fires. In addition, the [DelegatedInkTrailPresenter](Web-API-DelegatedInkTrailPresenter--6b4e96a11e.md) object returned when the `presenter` promise fulfills has its [updateInkTrailStartPoint()](Web-API-DelegatedInkTrailPresenter-updateInkTrailStartPoint--43b1899a76.md) method invoked; this is passed:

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
  (await presenter).updateInkTrailStartPoint(evt, style);
});

window.addEventListener("pointerdown", () => {
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
});

canvas.width = window.innerWidth;
canvas.height = window.innerHeight;
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Ink_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Ink_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Ink_API)
