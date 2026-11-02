---
title: 'MDN — Window: scroll() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/scroll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 802b8d084dc7d516c6415ed83c86ad0ca705b525298f2a021316f876752f0ede
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 717
---

# MDN — Window: scroll() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: scroll() method](Web-API-Element-scroll--f9f1a15513.md) · [Window](Web-API-Window--0813be973f.md) · [Window: scrollBy() method](Web-API-Window-scrollBy--370015cabe.md) · [Window: scrollTo() method](Web-API-Window-scrollTo--335efd6545.md) · [`@keyframes` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`animation` CSS property](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/scroll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/scroll/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/scroll/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.scroll`

## Reference text

The **`scroll()`** method of the [Window](Web-API-Window--0813be973f.md) interface scrolls the window to a particular place in the document.

## Syntax

```js-nolint
scroll(xCoord, yCoord)
scroll(options)
```

### Parameters

- `xCoord`
  - : The pixel along the horizontal axis of the document that you want displayed in the upper left.
- `yCoord`
  - : The pixel along the vertical axis of the document that you want displayed in the upper left.
- `options`
  - : An object containing the following properties:
    - `top` *[optional]*
      - : Specifies the number of pixels along the Y axis to scroll the window or element.
    - `left` *[optional]*
      - : Specifies the number of pixels along the X axis to scroll the window or element.
    - `behavior` *[optional]*
      - : Determines whether scrolling is instant or animates smoothly. This option is a string that must take one of the following values:
        - `smooth`: The scrolling animates smoothly.
        - `instant`: The scrolling happens instantly in a single jump.
        - `auto`: The scroll behavior is determined by the computed value of the [scroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-behavior) CSS property on the element.

        If omitted, `behavior` defaults to `auto`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an object containing the following property:

- `interrupted`
  - : A boolean value indicating whether the scrolling operation was interrupted (`true`) or not (`false`). Such an interruption typically happens when a programmatic scroll is ongoing, and another programmatic scroll is initiated on the window before the first one finishes.

## Examples

### Basic usage

```js
// Put the 100th vertical pixel at the top of the window
window.scroll(0, 100);
```

Using `options`:

```js
window.scroll({
  top: 100,
  left: 100,
  behavior: "smooth",
});
```

### Responding to the end of the scroll

Our [window methods demo](https://mdn.github.io/dom-examples/scroll-promises/window-methods/) ([see source code](https://github.com/mdn/dom-examples/tree/main/scroll-promises/window-methods)) demonstrates how the promise return value of `scroll()` can be used to respond to the end of a scrolling operation. This technique is mostly useful in cases where the scrolling occurs smoothly over time (achieved by setting the [`behavior`](#behavior) option to `smooth`, or by setting the scrolling element's [scroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-behavior) property to `smooth`).

#### HTML

Our HTML includes several paragraphs of content and a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element toolbar containing [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements that trigger various scrolling operations on the window.

```html
<div>
  <button class="scroll">scroll() to 1000</button>
  <button class="scroll-to">scrollTo() top</button>
  <button class="scroll-by">scrollBy() 200</button>
</div>

<p>...</p>

<p>...</p>

...
```

#### CSS

We give the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) element a [scroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-behavior) property value of `smooth` so that any scroll operations are animated smoothly over time rather than instantly.

```css
:root {
  scroll-behavior: smooth;
}
```

We also create two class selectors; when a `fade-out` or `fade-in` class is applied to an element, an [animation](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md) is applied so that it smoothly fades out or in, respectively. We also define [@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) blocks to define the required [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) changes for those animations.

```css
.fade-out {
  animation: fade-out 0.3s linear both;
}

.fade-in {
  animation: fade-in 0.3s linear both;
}

@keyframes fade-out {
  from {
    opacity: 1;
  }

  to {
    opacity: 0;
  }
}

@keyframes fade-in {
  from {
    opacity: 0;
  }

  to {
    opacity: 1;
  }
}
```

The rest of the CSS is not shown, for brevity.

#### JavaScript

We start by grabbing references to the `<button>` that runs the `scroll()` operation and the toolbar `<div>`:

```js
const scrollBtn = document.querySelector(".scroll");
const toolbar = document.querySelector("div");
```

Next, we define a function called `isInterrupted()`, designed to run in response to a scroll operation finishing, which takes a boolean `interrupted` value as a parameter. It logs a message to the console to say that scrolling is finished and indicate whether the operation was interrupted (`interrupted` is `true`) or not. In addition, if `interrupted` is `true`, it calls an `alert()` to clearly indicate the interruption.

```js
function isInterrupted(interrupted) {
  console.log(`Scroll finished;${interrupted ? " " : " not "}interrupted`);
  if (interrupted) {
    alert("Scroll interrupted!");
  }
}
```

When the button is clicked, we immediately apply the `fade-out` class to the toolbar, causing it to fade out. We then run `scroll(0, 1000)` on the window to scroll its content down 1000 pixels, awaiting its promise resolution as we do so and storing the `result` in a constant. When the promise has resolved, we call `isInterrupted()` to report that the scroll operation has finished and whether it was interrupted. Finally, we apply the `fade-in` class to the toolbar, causing it to fade back in again.

```js
scrollBtn.addEventListener("click", async () => {
  toolbar.className = "fade-out";
  const result = await window.scroll(0, 1000);
  isInterrupted(result.interrupted);
  toolbar.className = "fade-in";
});
```

The code not relevant to `scroll()` is not shown, for brevity.

#### Result

Click the buttons to see the scrolling behavior. Note how the toolbar fades out when a button is pressed, and fades in again once the smooth scrolling is finished. Also try pressing one button and then quickly pressing another button before the first scrolling operation has finished. Note how, in these cases, the scrolling is reported as interrupted.

[Interactive GitHub sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/scroll)

You can also [load the demo in a separate tab](https://mdn.github.io/dom-examples/scroll-promises/window-methods/) and view the [source code](https://github.com/mdn/dom-examples/tree/main/scroll-promises/window-methods).

#### Aside on feature detection

If you run this example in a browser that doesn't support promise-returning scroll operations, the scroll operations are still smooth, but the toolbar doesn't fade out and then fade back in once the operation is finished. The feature detection is handled by a function called `supportsScrollPromises()`, which runs a scroll operation and tests whether its return value is a promise:

```js
function supportsScrollPromises() {
  const test = window.scroll(0, 0);
  return test instanceof Promise;
}
```

Check out the [source code](https://github.com/mdn/dom-examples/blob/main/scroll-promises/window-methods/index.js) to see how the feature detection is used.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/scroll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/scroll)

## See also

- [Window.scrollTo()](Web-API-Window-scrollTo--335efd6545.md)
- [Window.scrollBy()](Web-API-Window-scrollBy--370015cabe.md)
- [Element.scroll()](Web-API-Element-scroll--f9f1a15513.md)
- [Window.scrollByLines()](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollByLines) [Upstream template: non-standard_inline]
- [Window.scrollByPages()](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollByPages) [Upstream template: non-standard_inline]
