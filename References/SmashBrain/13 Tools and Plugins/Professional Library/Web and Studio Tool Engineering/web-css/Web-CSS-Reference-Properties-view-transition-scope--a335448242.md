---
title: MDN — `view-transition-scope` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-scope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24256a0d5e6cc57fe895e030dcb40dcc68ef2abf4f52451cd230edbac97518d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 704
upstream_status:
- experimental
---

# MDN — `view-transition-scope` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: startViewTransition() method](../web-api/Web-API-Element-startViewTransition--b51cd64b9a.md) · [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) · [Using element-scoped view transitions](../web-api/Web-API-View_Transition_API-Using_element-scoped--f02bde6b44.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`animation-duration` CSS property](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-scope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/view-transition-scope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/view-transition-scope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.view-transition-scope`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-scope)

The **`view-transition-scope`** [CSS](Web-CSS--2f6ea8623d.md) property enables the discoverability of elements with [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) values set on them (and therefore the creation of view transition [snapshots](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md)) to be isolated to a specific element subtree.

## Syntax

```css
/* Keyword values */
view-transition-scope: none;
view-transition-scope: all;

/* Global values */
view-transition-scope: inherit;
view-transition-scope: initial;
view-transition-scope: revert;
view-transition-scope: revert-layer;
view-transition-scope: unset;
```

### Values

This property is specified as one of the following keyword values:

- `none`
  - : The initial value. Discoverability of elements to snapshot during a view transition is not limited to any specific subtree.
- `all`
  - : Limits the discoverability of elements to snapshot during a view transition to the subtree of the element on which this property is set. Only elements with a non-`none` [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) are considered.

## Description

During [the view transition process](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md), the browser captures snapshots of elements that have a non-`none` [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) set on them. These snapshots are then animated via CSS animations.

One issue that can arise during this process is naming collisions between elements involved in a view transition. You can't have the same [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) set on multiple elements — if you do, the browser throws an `InvalidStateError` when the [Element.startViewTransition()](../web-api/Web-API-Element-startViewTransition--b51cd64b9a.md) method is called to start the transition.

You could solve this problem by setting a `view-transition-name` of [`match-element`](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) on the elements to let the browser auto-assign internal unique names. However, this won't work if you are including multiple components from different sources that you don't control. A naming collision might still occur.

The `view-transition-scope` property allows view transitions to be self-contained. When `view-transition-scope: all` is set on an element, it limits the transition scope to that element and its descendants, which can be used to solve the above problem.

Whenever an [element-scoped view transition](../web-api/Web-API-View_Transition_API-Using_element-scoped--f02bde6b44.md) is triggered, the browser automatically sets `view-transition-scope: all` on the transition root element, ensuring that only elements inside the transition scope are snapshotted and animated.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-scope)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-scope)

## Examples

### Using `view-transition-scope` to isolate snapshots

This example demonstrates how to use `view-transition-scope` to isolate the scope of document-scoped view transitions, enabling the same `view-transition-name` to be used on multiple elements.

#### HTML

The HTML includes a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element to control updating the DOM, plus several components with the class `change-me`, some of which are nested, all wrapped in a [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element.

```html live-sample___vt-scope
<button>Update DOM</button>
<section>
  <div class="change-me"><span>I can change</span></div>
  <div class="change-me">
    <span>I can change</span>
    <div class="change-me"><span>I can change</span></div>
  </div>
  <div class="change-me"><span>I can change</span></div>
</section>
```

#### CSS

We start by setting the same `view-transition-name` on all components. We then set `view-transition-scope: all` on all of them, to isolate the view transition process for each one. Next, we set a longer [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md) on all view transitions with this `view-transition-name` via the [::view-transition-group()](Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md) pseudo-element.

```css hidden live-sample___vt-scope
body {
  font: 1.2em / 1.5 sans-serif;
  width: 50%;
  max-width: 700px;
  margin: 0 auto;
}

section,
.change-me {
  border: 2px solid #666666;
  padding: 10px;
}

section {
  background-color: orange;
}
```

```css live-sample___vt-scope
.change-me {
  background-color: white;
  view-transition-name: para-change;
  view-transition-scope: all;
}

::view-transition-group(para-change) {
  animation-duration: 1s;
}
```

#### JavaScript

The script starts by grabbing references to the button and the `<div>` elements (our components).

```js live-sample___vt-scope
const btn = document.querySelector("button");
const divs = document.querySelectorAll("div");
```

Next, we define a function called `updateDivs()`, which toggles the text content of each component's nested [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element between two values, and also toggles the component's foreground and background colors between two values.

```js live-sample___vt-scope
function updateDivs() {
  divs.forEach((div) => {
    if (div.firstElementChild.textContent === "I can change") {
      div.firstElementChild.textContent = "I have changed";
      div.style.color = "white";
      div.style.backgroundColor = "black";
    } else {
      div.firstElementChild.textContent = "I can change";
      div.style.color = "black";
      div.style.backgroundColor = "white";
    }
  });
}
```

Finally, we add a `click` event listener to the `<button>` element. When the button is clicked, we first check whether `startViewTransition()` exists on the `document` object — if it does not, we run `updateDivs()` and then `return` out of the function. This first part allows browsers that don't support view transitions to still update the DOM without error. Next, we run `updateDivs()` inside a `startViewTransition()` callback to trigger the view transition as the DOM updates.

```js live-sample___vt-scope
btn.addEventListener("click", handleClick);

function handleClick(e) {
  if (!document.startViewTransition) {
    updateDivs();
    return;
  }
  document.startViewTransition(() => {
    updateDivs();
  });
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-scope)

Click the "Update DOM" button to see the view transition. Now try the following:

1. Inspect one of the `<div>` elements.
2. In the Styles panel in your browser's developer tools, uncheck the `view-transition-scope: all;` declaration to disable it.
3. Now switch to the JavaScript Console.
4. Click the "Update DOM" button again.

You should see that the view transition animation is not applied when the DOM changes, and an `InvalidStateError` is reported in the console.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-scope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-scope)

## See also

- [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md)
- [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md)
- [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) guide
- [Using element-scoped view transitions](../web-api/Web-API-View_Transition_API-Using_element-scoped--f02bde6b44.md)
