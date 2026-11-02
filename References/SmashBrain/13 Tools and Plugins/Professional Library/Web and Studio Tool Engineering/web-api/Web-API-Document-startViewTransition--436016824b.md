---
title: 'MDN — Document: startViewTransition() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/startViewTransition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68a8549a6b728c3e823af4d67a90b1433be128befbdcfac2d8232df560dc032f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 352
---

# MDN — Document: startViewTransition() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element: startViewTransition() method](Web-API-Element-startViewTransition--b51cd64b9a.md) · [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) · [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md) · [Using view transition types](Web-API-View_Transition_API-Using_types--9234027e49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/startViewTransition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/startviewtransition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/startviewtransition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.startViewTransition`

## Reference text

The **`startViewTransition()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface starts a new same-document ([SPA](https://developer.mozilla.org/en-US/docs/Glossary/SPA)), document-scoped [view transition](Web-API-View_Transition_API--5fc7f2d06c.md) and returns a [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object to represent it.

The sequence of steps followed when `startViewTransition()` is invoked is explained in [the view transition process](Web-API-View_Transition_API-Using--c38cdedf20.md) section.

## Syntax

```js-nolint
startViewTransition()
startViewTransition(updateCallback)
startViewTransition(options)
```

### Parameters

- `updateCallback` *[optional]*
  - : A callback function invoked to update the DOM during the SPA view transition process. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). The callback is invoked once the API has taken a snapshot of the current page. When the promise returned by the callback fulfills, the view transition begins in the next frame. If the promise returned by the callback rejects, the transition is abandoned.
- `options` *[optional]*
  - : An object containing options to configure the view transition. It can include the following properties:
    - `update` *[optional]*
      - : The same `updateCallback` function described above. Defaults to `null`.
    - `types` *[optional]*
      - : An array of strings representing the types applied to the view transition. [View transition types](Web-API-View_Transition_API-Using_types--9234027e49.md) enable selective application of CSS styles or JavaScript logic based on the type of transition occurring. Defaults to an empty array.

### Return value

A [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object instance.

## Examples

See [View transition API > Examples](Web-API-View_Transition_API--5fc7f2d06c.md) for a list of full examples.

### Basic usage

In this same-document view transition, we check if the browser supports view transitions.
If there's no support, we set the background color using a fallback method which is applied immediately.
Otherwise, we can safely call `document.startViewTransition()` with animation rules that we define in CSS.

```html
<main>
  <section></section>
  <button id="change-color">Change color</button>
</main>
```

We are setting the `animation-duration` to 2 seconds using the [::view-transition-group](../web-css/Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md) pseudo-element.

```css
html {
  --bg: indigo;
}
main {
  display: flex;
  flex-direction: column;
  gap: 5px;
}
section {
  background-color: var(--bg);
  height: 60px;
  border-radius: 5px;
}
::view-transition-group(root) {
  animation-duration: 2s;
}
```

```js
const colors = ["darkred", "darkslateblue", "darkgreen"];
const colBlock = document.querySelector("section");
let count = 0;
const updateColor = () => {
  colBlock.style = `--bg: ${colors[count]}`;
  count = count !== colors.length - 1 ? ++count : 0;
};
const changeColor = () => {
  // Fallback for browsers that don't support View Transitions:
  if (!document.startViewTransition) {
    updateColor();
    return;
  }

  // With View Transitions:
  const transition = document.startViewTransition(() => {
    updateColor();
  });
};
const changeColorButton = document.querySelector("#change-color");
changeColorButton.addEventListener("click", changeColor);
changeColorButton.addEventListener("keypress", changeColor);
```

If view transitions are supported, clicking the button will transition the color from one to another over 2 seconds.
Otherwise, the background color is set using a fallback method, without any animation.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/startViewTransition)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/startViewTransition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/startViewTransition)

## See also

- [Document.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeViewTransition)
- [Element.startViewTransition()](Web-API-Element-startViewTransition--b51cd64b9a.md)
- [:active-view-transition](../web-css/Web-CSS-Reference-Selectors--active-view-transition--2811f14e30.md) pseudo-class
- [:active-view-transition-type()](../web-css/Web-CSS-Reference-Selectors--active-view-transition-type--7a151784fc.md) pseudo-class
- [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)
- [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md)
- [Using view transition types](Web-API-View_Transition_API-Using_types--9234027e49.md)
- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
