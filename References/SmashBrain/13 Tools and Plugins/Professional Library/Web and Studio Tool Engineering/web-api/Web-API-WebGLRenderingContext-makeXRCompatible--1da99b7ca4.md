---
title: 'MDN — WebGLRenderingContext: makeXRCompatible() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/makeXRCompatible
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 57d30faf837828204aa0a636aee676593fdf248912f1dc2d04731754e92c181d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 623
---

# MDN — WebGLRenderingContext: makeXRCompatible() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Navigator: xr property](Web-API-Navigator-xr--6f28c46d14.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRSystem: requestSession() method](Web-API-XRSystem-requestSession--c25747df65.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/makeXRCompatible) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/makexrcompatible/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/makexrcompatible/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.makeXRCompatible`

## Reference text

*[worker availability: see upstream page]*

The [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) method
**`makeXRCompatible()`** ensures that the rendering context
described by the `WebGLRenderingContext` is ready to render the scene for the
immersive [WebXR](Web-API-WebXR_Device_API--c6e2cceb99.md) device on which it
will be displayed. If necessary, the [WebGL](Web-API-WebGL_API--9deccaa3de.md)
layer may reconfigure the context to be ready to render to a different device than it
originally was.

This is useful if you have an application which can start out being presented on a
standard 2D display but can then be transitioned to a 3D immersion system.

## Syntax

```js-nolint
makeXRCompatible()
```

### Parameters

None.

### Return value

A
[`Promise`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
which successfully resolves once the WebGL context is ready to be used for rendering [WebXR](Web-API-WebXR_Device_API--c6e2cceb99.md) content.

### Exceptions

This method doesn't throw traditional exceptions; instead, the promise rejects with one
of the following errors as the value passed into the rejection handler:

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if switching the context over to the WebXR-compatible context failed.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the WebGL context has been lost or there is no available WebXR device.

## Usage notes

Because `makeXRCompatible()` may involve replacing the underlying WebGL
context with a new one that uses the new rendering hardware, the existing contents of
the context may be lost and, therefore, would need to be re-rendered. This is why the
[`webglcontextlost`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event)
and
[`webglcontextrestored`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event)
events are used: the first gives you the opportunity to discard anything you won't need
anymore, while the second gives you the opportunity to load resources and prepare to
render the scene in its new context.

While this method is available through the [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md)
interface, it's actually defined by the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) rather than by WebGL.

## Examples

This example demonstrates code logic you might find in a game that starts up using
WebGL to display menus and other UI, and uses WebGL to render gameplay, but has a button
on its main menu that offers an option to start the game in WebXR mode.

### HTML

The HTML for the buttons looks like this:

```html
<button class="green button" type="button">Start Game</button>
<button class="blue button use-webxr" type="button">
  Start Game (VR mode)
</button>
```

The first button starts the game, continuing to present the game onscreen as usual. The
second button will be used to start the game in `immersive-vr` mode. Note the
inclusion of a `use-webxr` class on the VR mode button. This is important,
which we'll explore shortly.

### JavaScript

The code that handles starting up graphics, switching to VR mode, and so forth looks
like this:

```js
const outputCanvas = document.querySelector(".output-canvas");
const gl = outputCanvas.getContext("webgl");
let xrSession = null;
let usingXR = false;
let currentScene = "scene1";
const glStartButton = document.querySelector(".green.button");
const xrStartButton = document.querySelector(".use-webxr");

loadSceneResources(currentScene);

glStartButton.addEventListener("click", handleStartButtonClick);
xrStartButton.addEventListener("click", handleStartButtonClick);

outputCanvas.addEventListener("webglcontextlost", (event) => {
  /* The context has been lost but can be restored */
  event.canceled = true;
});

/* When the GL context is reconnected, reload the resources for the
   current scene. */
outputCanvas.addEventListener("webglcontextrestored", (event) => {
  loadSceneResources(currentScene);
});

async function onStartedXRSession(xrSession) {
  try {
    await gl.makeXRCompatible();
  } catch (err) {
    switch (err) {
      case AbortError:
        showSimpleMessageBox(
          "Unable to transfer the game to your XR headset.",
          "Cancel",
        );
        break;
      case InvalidStateError:
        showSimpleMessageBox(
          "You don't appear to have a compatible XR headset available.",
          "Cancel",
        );
        break;
      default:
        handleFatalError(err);
        break;
    }
    xrSession.end();
  }
}

async function handleStartButtonClick(event) {
  if (event.target.classList.contains("use-webxr") && navigator.xr) {
    try {
      xrSession = await navigator.xr.requestSession("immersive-vr");
      usingXR = true;
    } catch (err) {
      xrSession = NULL;
      usingXR = false;
    }
  }
  startGame();
}

function startGame() {
  currentScene = "scene1";
  loadSceneResources(currentScene);

  /* and so on */
}
```

This works by having two buttons, one which starts the game normally and the other
which starts the game in VR mode. These both use the
`handleStartButtonClick()` function as their event handler. The function
determines that the button clicked was the one requesting `immersive-vr` mode
by checking to see if the button has the `use-webxr` class on it. If the
button clicked by the user has that class (and we've confirmed that WebXR is available
by ensuring that the [navigator.xr](Web-API-Navigator-xr--6f28c46d14.md) property exists), we use
[requestSession()](Web-API-XRSystem-requestSession--c25747df65.md) to request a new WebXR
session and set the `usingXR` flag to `true`.

If the other button was clicked, we ensure that `xrSession` is
`NULL` and clear `usingXR` to `false`.

Then the `startGame()` function is called to trigger the beginning of
gameplay.

Handlers are provided for both
[`webglcontextlost`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event)
and
[`webglcontextrestored`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event);
in the first case, we make sure we're aware that the state can be recovered, while in
the latter we actually reload the scene to ensure we have the correct resources for the
current screen or headset configuration.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/makeXRCompatible)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/makeXRCompatible)
