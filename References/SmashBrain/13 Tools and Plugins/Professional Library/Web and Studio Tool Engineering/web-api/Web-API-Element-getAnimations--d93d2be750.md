---
title: 'MDN — Element: getAnimations() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/getAnimations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69376da8143e5a368eb8908ee767c1ae4c89146111135567bd3c518c89306085
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 555
---

# MDN — Element: getAnimations() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Element](Web-API-Element--269bf6482f.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [CSS animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) · [CSS transitions](../web-css/Web-CSS-Guides-Transitions--20447be368.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAnimations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getanimations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getanimations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.getAnimations`

## Reference text

The `getAnimations()` method of the [Element](Web-API-Element--269bf6482f.md) interface returns an array of all [Animation](Web-API-Animation--17408d4e35.md) objects affecting this element, or that are scheduled to do so in the future.
It can optionally return [Animation](Web-API-Animation--17408d4e35.md) objects either for descendant elements and their [pseudo-elements](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) or just for the specified pseudo-element.

> [!NOTE]
> This array includes [CSS Animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md), [CSS Transitions](../web-css/Web-CSS-Guides-Transitions--20447be368.md), and [Web Animations](Web-API-Web_Animations_API--b6261b54ec.md).

## Syntax

```js-nolint
getAnimations()
getAnimations(options)
```

### Parameters

- `options` *[optional]*
  - : An options object containing the following properties:
    - `subtree`
      - : A boolean value, which if `true`, causes animations that target descendants of _Element_ to be returned as well.
        This includes animations that target any CSS [pseudo-elements](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) attached to _Element_ or one of its descendants.
        Defaults to `false`.
    - `pseudoElement`
      - : A string that specifies a [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) to be the target element, such as [`::after`](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md).

    Note that specifying both `pseudoElement` and `subtree` is equivalent to specifying just `pseudoElement`.

### Return value

An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [Animation](Web-API-Animation--17408d4e35.md) objects, each representing an animation currently targeting the [Element](Web-API-Element--269bf6482f.md).

If the `{ subtree: true }` parameter is specified, the returned value also includes animation objects targeting descendant elements, including pseudo-elements.
If `options.pseudoElement` is specified, the return value includes just the animation objects that match the selected pseudo-element.

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : An invalid pseudo-element was passed in the [`options.pseudoElement`](#pseudoelement) parameter.

## Examples

### Wait for all animations on an element and its descendants

The following code snippet will wait for all animations on `elem` and its descendants to finish before removing the element from the document.

```js
Promise.all(
  elem.getAnimations({ subtree: true }).map((animation) => animation.finished),
).then(() => elem.remove());
```

### Get animations for a pseudo-element target

This example displays a progress bar using a pseudo-element.
It uses `getAnimations()` to return the animations for the pseudo-element, starts them, and then removes the progress bar once the animation is complete.

Note that the code uses a fallback approach to get the animations in case the `pseudoElement` option is not supported.
There is also hidden code to display a "Restart" button.

#### HTML

```html
<div class="progress-bar" id="bar"></div>
```

#### CSS

The CSS styles the progress bar element to animate across the width of its container in 3 seconds.
The animation is initially paused so that we can start it in JavaScript.

```css
.progress-bar {
  width: 100%;
  height: 20px;
  background: #eeeeee;
  border-radius: 4px;
  overflow: hidden;
}

.progress-bar::after {
  content: "";
  display: block;
  height: 100%;
  width: 0%;
  background: #4f46e5;
  border-radius: 4px;
  animation: fill-progress 3s ease-in-out forwards paused;
}

@keyframes fill-progress {
  from {
    width: 0%;
  }
  to {
    width: 100%;
  }
}
```

#### JavaScript

First we define a function to get the animations associated with a specified element and pseudo-element.
It calls `getAnimations()` with the [`pseudoElement`](#pseudoelement) option, and if that doesn't return any animations, falls back to filtering the animations returned by [`subtree`](#subtree).

```js
function getAnimationsForPseudo(element, pseudo) {
  // Try the spec-compliant way first (Firefox)
  try {
    const anims = element.getAnimations({ pseudoElement: pseudo });
    // If it returned something, the option is supported, so return the result
    if (anims.length > 0) return anims;
  } catch (e) {
    // invalid selector etc
    return [];
  }

  // Fallback for browsers that only support subtree
  return element
    .getAnimations({ subtree: true })
    .filter((anim) => anim.effect?.pseudoElement === pseudo);
}
```

We use this function to get all the animations associated with the progress bar pseudo element.
The code iterates through the animations to start them, and then removes the progress bar when all animations have finished.
Note that we run the code in `requestAnimationFrame()` to ensure that the animation is ready to run before our JavaScript is executed.

```js
const bar = document.getElementById("bar");

requestAnimationFrame(() => {
  const anims = getAnimationsForPseudo(bar, "::after");
  anims.forEach((a) => a.play());
  Promise.all(anims.map((a) => a.finished)).then(() => bar.remove());
});
```

```html hidden
<button id="reset" type="button">Restart</button>
```

```js hidden
const reload = document.querySelector("#reset");

reload.addEventListener("click", () => {
  window.location.reload(true);
});
```

#### Result

The bar should progress across the width of its container and then disappear.
You can restart it by pressing the "Restart" button.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAnimations)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAnimations)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAnimations)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [CSS Animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md)
- [CSS Transitions](../web-css/Web-CSS-Guides-Transitions--20447be368.md)
- [Document.getAnimations()](https://developer.mozilla.org/en-US/docs/Web/API/Document/getAnimations) - Fetch all animations in the document
- [Animation](Web-API-Animation--17408d4e35.md)
