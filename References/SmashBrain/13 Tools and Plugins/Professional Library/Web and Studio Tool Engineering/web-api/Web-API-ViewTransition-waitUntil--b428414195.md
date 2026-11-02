---
title: 'MDN — ViewTransition: waitUntil() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/waitUntil
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c12e6e8d6533e9ca95835ffd8a08430d04ed73382517f04dee3c0b162855d7d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 944
upstream_status:
- experimental
---

# MDN — ViewTransition: waitUntil() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: startViewTransition() method](Web-API-Document-startViewTransition--436016824b.md) · [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) · [ViewTransition: finished property](Web-API-ViewTransition-finished--62e119c58a.md) · [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md) · [Window: requestAnimationFrame() method](Web-API-Window-requestAnimationFrame--4318688d87.md) · [ARIA: aria-live attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/waitUntil) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtransition/waituntil/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtransition/waituntil/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ViewTransition.waitUntil`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/waitUntil)

The **`waitUntil()`** method of the [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) interface delays finishing the view transition and the destruction of the associated pseudo-element tree until a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) passed into the method has resolved.

## Syntax

```js-nolint
waitUntil(promise)
```

### Parameters

- `promise`
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that, when resolved, causes the view transition to finish and the associated pseudo-element tree to be destroyed. This can be any promise.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

When a same-document view transition is started (typically via [Document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md)), the browser automatically constructs a [pseudo-element tree](Web-API-View_Transition_API-Using--c38cdedf20.md) to display and animate outgoing and inbound changes to the DOM. This tree is constructed when the view transition starts animating and is destroyed when the animations associated with all view transition pseudo-elements reach the finished state ([finished](Web-API-ViewTransition-finished--62e119c58a.md) is resolved).

This works well for most use-cases, but there are some that benefit from the pseudo-tree persisting beyond the animation finish state. This can be achieved using the `waitUntil()` method, which is passed a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) as an argument. Calling `waitUntil()` causes the pseudo-tree to persist until the promise is resolved. At this point, the `finished` promise also resolves.

Repeated calls to `waitUntil()` specifying multiple different promises will delay the finish state until all the given promises are resolved.

Use cases include:

- Combining a view transition with [scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md). When the transition animation is controlled by a scroll progress or view progress timeline, the subtree should persist when the animations finish since scrolling back should be able to animate the pseudo-elements in reverse.
- Combining a view transition with [requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md). When you're updating the state of your elements in `requestAnimationFrame()` callbacks, the view transition system does not know how long to persist the pseudo-element tree for, and will destroy it immediately as soon as the CSS animations are finished.
- Any situation in which you want to delay the view transition finishing until an event has occurred. You might for example want to start the view transition on `pointerdown` and not finish it until `pointerup`.

## Examples

### Basic usage

This example demonstrates basic usage of the `waitUntil()` method to delay a view transition started by a button or key press from finishing until the button or key press ends.

#### HTML

We include a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element containing page content, which includes a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element and a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element that when pressed will change the displayed content. The paragraph includes an [`aria-live`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) attribute so that DOM updates are announced to screen reader users.

```html live-sample___basic-waituntil
<div class="page">
  <p class="content" aria-live="polite">Hello! This is the first page.</p>
  <button>Change page</button>
</div>
```

We also include a second `<p>` element to log status messages into:

```html live-sample___basic-waituntil
<p class="log"></p>
```

#### CSS

First, we apply a [view-transition-name](../web-css/Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) of `page` to our `<div>` element so that we can target just this area with the view transition animations rather than the entire MDN page.

```css live-sample___basic-waituntil
.page {
  view-transition-name: page;
}
```

Next, we set an [animation-delay](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md) on the [::view-transition-new()](../web-css/Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md) pseudo-element (note how we are specifying the `page` tree rather than the default `root` tree). This delays the new DOM content's default fade-in transition by `0.25` seconds, so it fades in slightly after the old DOM content fades out.

```css live-sample___basic-waituntil
::view-transition-new(page) {
  animation-delay: 0.25s;
}
```

Now we set a custom [animation-duration](../web-css/Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md) and [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) on the [::view-transition-old()](../web-css/Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md) and [::view-transition-new()](../web-css/Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md) element. This has the effect of making the default fade-out and fade-in animations last for `0.5` seconds, and sets the content `opacity` to `0.5` until the view transition is finished.

```css live-sample___basic-waituntil
::view-transition-old(page),
::view-transition-new(page) {
  animation-duration: 0.5s;
  opacity: 0.5;
}
```

```css hidden live-sample___basic-waituntil
html {
  font-family: "Helvetica", "Arial";
}

body {
  margin: 0;
  display: flex;
  flex-flow: column;
  align-items: center;
}

h1 {
  text-align: center;
}

.content {
  font-size: 2.5rem;
  font-weight: bold;
  letter-spacing: -1px;
  text-align: center;
}
```

#### JavaScript

Our script starts by grabbing references to the content paragraph, button, and log paragraph.

```js live-sample___basic-waituntil
const content = document.querySelector(".content");
const btn = document.querySelector("button");
const log = document.querySelector(".log");
```

Next, we set event listeners on the button so that on `pointerdown`/`keypress`, the `btnHandler()` custom function is run. We specify the `keypress` handler to only fire `once`, otherwise it will fire multiple times when a key is long pressed, which cycles between views constantly and isn't the behavior we want.

```js live-sample___basic-waituntil
btn.addEventListener("pointerdown", btnHandler);
btn.addEventListener("keypress", btnHandler, {
  once: true,
});
```

The `btnHandler()` function invokes [Document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md) to start the view transition, first running a custom function called `updatePage()` that performs the DOM updates that will be animated. Next, we create a variable called `resolveTransition` and a new [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) called `p`. We set `resolveTransition` equal to the promise callback's `resolve` function, so that when `resolveTransition()` is called, as we do inside the subsequent `pointerup` and `keyup` event listeners, the promise is resolved. Note that we have to reapply the `keypress` handler each time the `keyup` handler fires, as it only fires once each time.

We run `waitUntil()`, passing it the promise `p` as an argument. This means that the view transition will persist until `p` is resolved on `pointerup`. To prove this, we use the [ViewTransition.finished](Web-API-ViewTransition-finished--62e119c58a.md) promise to run a `showLog()` function once the transition is finished, which will print a message into the log paragraph.

```js live-sample___basic-waituntil
function btnHandler() {
  const transition = document.startViewTransition(() => {
    updatePage();

    let resolveTransition;

    const p = new Promise((resolve) => {
      resolveTransition = resolve;
    });

    window.addEventListener("pointerup", () => {
      resolveTransition();
    });

    window.addEventListener("keyup", () => {
      resolveTransition();
      btn.addEventListener("keypress", btnHandler, {
        once: true,
      });
    });

    transition.waitUntil(p);
    transition.finished.then(() => showLog());
  });
}
```

Next, we define the `updatePage()` function, which updates the page DOM. It toggles between setting the content paragraph `textContent` equal to the first and the second `pageContent` array elements.

```js live-sample___basic-waituntil
const pageContent = [
  "Hello! This is the first page.",
  "Well, this is the second page.",
];

function updatePage() {
  if (content.textContent === pageContent[0]) {
    content.textContent = pageContent[1];
  } else {
    content.textContent = pageContent[0];
  }
}
```

Finally, we define the `showLog()` function — this sets the log paragraph's `textContent` to "View transition finished", waits for one second, then sets it back to an empty string.

```js live-sample___basic-waituntil
function showLog() {
  log.textContent = "View transition finished";
  setTimeout(() => {
    log.textContent = "";
  }, 1000);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/waitUntil)

Try long pressing on the button with your keyboard, mouse, or other pointing device — you'll see that the cross-fade transition animation occurs, but the content remains grayed out (due to the `opacity: 0.5` set on the view transition pseudo-elements) until you end the long press. This is because the `p` promise referenced inside the `waitUntil()` call is not resolved, and therefore, the view transition is not finished, until the `pointerup`/`keyup` events are fired.

The "View transition finished" log message also doesn't appear until the view transition is finished, because the function that handles this is tied to the `ViewTransition.finished` promise.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/waitUntil)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/waitUntil)

## See also

- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
