---
title: MDN — VisualViewport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c10f129c6ea2ea2c5e3b411e2e98e50a108f9e8a85d40bf507dc1b8a7bd9ef00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1126
---

# MDN — VisualViewport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSOM view API](Web-API-CSSOM_view_API--f7773632ba.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [Window](Web-API-Window--0813be973f.md) · [Window: scrollX property](Web-API-Window-scrollX--0f6030106d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/visualviewport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/visualviewport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.VisualViewport`

## Reference text

The **`VisualViewport`** interface of the [CSSOM view API](Web-API-CSSOM_view_API--f7773632ba.md) represents the visual viewport for a given window. For a page containing frames, each [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) , as well as the containing page, will have a unique window object.
Each window on a page will have a unique `VisualViewport` representing the properties associated with that window.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport)

## Instance properties

_Also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [VisualViewport.offsetLeft](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/offsetLeft) *[read-only]*
  - : Returns the offset of the left edge of the visual viewport from the left edge of the layout viewport in CSS pixels.
- [VisualViewport.offsetTop](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/offsetTop) *[read-only]*
  - : Returns the offset of the top edge of the visual viewport from the top edge of the layout viewport in CSS pixels.
- [VisualViewport.pageLeft](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/pageLeft) *[read-only]*
  - : Returns the x coordinate of the visual viewport relative to the initial containing block origin of the top edge in CSS pixels.
- [VisualViewport.pageTop](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/pageTop) *[read-only]*
  - : Returns the y coordinate of the visual viewport relative to the initial containing block origin of the top edge in CSS pixels.
- [VisualViewport.width](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/width) *[read-only]*
  - : Returns the width of the visual viewport in CSS pixels.
- [VisualViewport.height](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/height) *[read-only]*
  - : Returns the height of the visual viewport in CSS pixels.
- [VisualViewport.scale](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/scale) *[read-only]*
  - : Returns the pinch-zoom scaling factor applied to the visual viewport.

## Instance methods

_Also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

## Events

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the relevant `oneventname` property of this interface.

- [resize](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/resize_event)
  - : Fired when the visual viewport is resized.
    Also available via the `onresize` property.
- [scroll](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/scroll_event)
  - : Fired when the visual viewport is scrolled.
    Also available via the `onscroll` property.
- [scrollend](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/scrollend_event)
  - : Fired when a scrolling operation on the visual viewport ends.
    Also available via the `onscrollend` property.

## Description

The mobile web contains two viewports, the layout viewport and the visual viewport. The layout viewport covers all the elements on a page and the visual viewport is what is actually visible on the screen. When the user pinch-zooms into the page, the visual viewport shrinks but the layout viewport is unchanged. User-interface features like the on-screen keyboard (OSK) can shrink the visual viewport without affecting the layout viewport.

What happens when a web page element needs to be visible on screen regardless of the visible portion of a web page? For example, what if you need a set of image controls to remain on screen regardless of the pinch-zoom level of the device? Current browsers vary in how they handle this. The visual viewport lets web developers solve this by positioning elements relative to what's shown on-screen.

You can get a window's visual viewport using [Window.visualViewport](https://developer.mozilla.org/en-US/docs/Web/API/Window/visualViewport).

> [!NOTE]
> Only the top-level window has a visual viewport that's distinct from the layout viewport.
> Therefore, it's generally only the `VisualViewport` object of the top-level window that's useful.
> For an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), visual viewport metrics like [VisualViewport.width](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/width) always correspond to layout viewport metrics like [document.documentElement.clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth).

## Examples

### Getting visual viewport information during scrolling and zooming

Our [visual viewport](https://mdn.github.io/dom-examples/visual-viewport-api/) example provides a basic demonstration of how the different visual viewport features work, including the three event types. Load the page in supporting desktop and mobile browsers and try scrolling around the page and pinch-zooming. On `resize` and `scroll`, the information box is repositioned to keep the same position relative to the visual viewport, and the viewport and scroll information it shows is updated. Also, on `resize` and `scroll` we change the box color to indicate something is happening, changing it back on `scrollend`.

You'll find that on desktop browsers the [Window.scrollX](Web-API-Window-scrollX--0f6030106d.md) and [Window.scrollY](Web-API-Window-scrollY--5acf7278f3.md) values are updated as the window is scrolled — the visual viewport position does not change. On mobile browsers, however, the [VisualViewport.offsetLeft](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/offsetLeft) and [VisualViewport.offsetTop](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/offsetTop) values are generally updated — it is usually the visual viewport that changes rather than the window position.

In the example, the HTML information box is represented by a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) with an `id` of `output` while the CSS is hidden for the sake of brevity.

```html
<p id="instructions">
  Try scrolling around and pinch-zooming to see how the reported values change.
</p>
<div id="output">
  <p id="visual-info"></p>
  <hr />
  <p id="window-info"></p>
</div>
```

In the JavaScript, we start by getting references to the information box we'll be updating as the page is zoomed and scrolled, as well as the two paragraphs contained within it. The first one will contain reported [VisualViewport.offsetLeft](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/offsetLeft) and [VisualViewport.offsetTop](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/offsetTop) values, while the second one will contain reported [Window.scrollX](Web-API-Window-scrollX--0f6030106d.md) and [Window.scrollY](Web-API-Window-scrollY--5acf7278f3.md) values.

```js
const output = document.getElementById("output");
const visualInfo = document.getElementById("visual-info");
const windowInfo = document.getElementById("window-info");
```

Next, we define the two key functions we'll run when the events fire:

- The `scrollUpdater()` function will be executed on `resize` and `scroll`: this function updates the position of the information box relative to the visual viewport by querying the [VisualViewport.offsetTop](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/offsetTop) and [VisualViewport.offsetLeft](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/offsetLeft) properties and using their values to update the values of the relevant [inset properties](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties). We also change the information box's background color to indicate that something is happening, and run the `updateText()` function to update the values shown in the box.
- The `scrollEndUpdater()` function will fire on `scrollend`: this returns the information box to its original color and runs the `updateText()` function to make sure the latest values are shown on `scrollend`.

```js
const scrollUpdater = () => {
  output.style.top = `${visualViewport.offsetTop + 10}px`;
  output.style.left = `${visualViewport.offsetLeft + 10}px`;
  output.style.background = "yellow";
  updateText();
};

const scrollendUpdater = () => {
  output.style.background = "lime";
  updateText();
};
```

The `updateText()` function sets the [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md) of the first paragraph to show the current `VisualViewport.offsetLeft` and `VisualViewport.offsetTop` values, and the `HTMLElement.innerText` of the second paragraph to show the current `Window.scrollX` and `Window.scrollY` values. After defining `updateText()`, we immediately invoke it so that the information box displays correctly on page load.

```js
function updateText() {
  visualInfo.innerText = `Visual viewport left: ${visualViewport.offsetLeft.toFixed(2)}
    top: ${visualViewport.offsetTop.toFixed(2)}`;
  windowInfo.innerText = `Window scrollX: ${window.scrollX.toFixed(2)}
    scrollY: ${window.scrollY.toFixed(2)}`;
}

updateText();
```

We truncated all values to two decimal places using the [Number.toFixed()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number-toFixed--93590a3224.md) method because some browsers render subpixel values, potentially with a large number of decimal places.

Now we set event handler properties on both the visual viewport and the [Window](Web-API-Window--0813be973f.md) object to run the key functions at the appropriate times on both mobile and desktop:

- We set the handlers on `window` so that the information box position and contents will update on conventional window scrolling operations, for example when you scroll the page on a desktop browser.
- We set the handlers on `visualViewport` so that the information box position and contents will update on visual viewport scrolling/zooming operations, for example when you scroll and pinch-zoom the page on a mobile browser.

```js
visualViewport.onresize = scrollUpdater;
visualViewport.onscroll = scrollUpdater;
visualViewport.onscrollend = scrollendUpdater;
window.onresize = scrollUpdater;
window.onscroll = scrollUpdater;
window.onscrollend = scrollendUpdater;
```

The `scrollUpdater()` function will fire on `resize` and `scroll`, while `scrollEndUpdater()` will fire on `scrollend`.

### Hiding an overlaid box on zoom

This example, taken from the [Visual Viewport README](https://github.com/WICG/visual-viewport), shows how to write a bit of code that will hide an overlaid box (which might contain an advert, say) when the user zooms in. This is a nice way to improve the user experience when zooming in on pages. The [full example source](https://github.com/WICG/visual-viewport/blob/gh-pages/examples/hide-on-zoom.html) is also available.

```js
const bottomBar = document.getElementById("bottom-bar");
const viewport = window.visualViewport;

function resizeHandler() {
  bottomBar.style.display = viewport.scale > 1.3 ? "none" : "block";
}

window.visualViewport.addEventListener("resize", resizeHandler);
```

### Simulating position: device-fixed

This example, also taken from the [Visual Viewport README](https://github.com/WICG/visual-viewport), shows how to use this API to simulate `position: device-fixed`, which fixes elements to the visual viewport. The [full example source](https://github.com/WICG/visual-viewport/blob/gh-pages/examples/fixed-to-viewport.html) is also available.

```js
const bottomBar = document.getElementById("bottom-bar");
const viewport = window.visualViewport;
function viewportHandler() {
  const layoutViewport = document.getElementById("layoutViewport");

  // Since the bar is position: fixed we need to offset it by the visual
  // viewport's offset from the layout viewport origin.
  const offsetLeft = viewport.offsetLeft;
  const offsetTop =
    viewport.height -
    layoutViewport.getBoundingClientRect().height +
    viewport.offsetTop;

  // You could also do this by setting style.left and style.top if you
  // use width: 100% instead.
  bottomBar.style.transform = `translate(${offsetLeft}px, ${offsetTop}px) scale(${
    1 / viewport.scale
  })`;
}
window.visualViewport.addEventListener("scroll", viewportHandler);
window.visualViewport.addEventListener("resize", viewportHandler);
```

> [!NOTE]
> This technique should be used with care; emulating `position: device-fixed` in this way can result in the fixed element flickering during scrolling.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport)

## See also

- [Web Viewports Explainer](https://github.com/bokand/bokand.github.io/blob/master/web_viewports_explainer.md) — useful explanation of web viewports concepts, including the difference between visual viewport and layout viewport.
