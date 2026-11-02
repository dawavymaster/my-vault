---
title: 'MDN — Element: startViewTransition() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/startViewTransition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d96490d231c32106dc6318342b2f8a96856b742f9f73ece74469ccfd52b4cfcf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 735
upstream_status:
- experimental
---

# MDN — Element: startViewTransition() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) · [Document: startViewTransition() method](Web-API-Document-startViewTransition--436016824b.md) · [Element](Web-API-Element--269bf6482f.md) · [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) · [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/startViewTransition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/startviewtransition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/startviewtransition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.startViewTransition`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Element/startViewTransition)

The **`startViewTransition()`** method of the [Element](Web-API-Element--269bf6482f.md) interface starts a new same-document ([SPA](https://developer.mozilla.org/en-US/docs/Glossary/SPA)) [element-scoped](Web-API-View_Transition_API-Using_element-scoped--f02bde6b44.md) [view transition](Web-API-View_Transition_API--5fc7f2d06c.md) and returns a [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object to represent it.

The sequence of steps followed when `startViewTransition()` is invoked is explained in [the view transition process](Web-API-View_Transition_API-Using--c38cdedf20.md) section.

## Syntax

```js-nolint
startViewTransition()
startViewTransition(updateCallback)
startViewTransition(options)
```

### Parameters

- `updateCallback` *[optional]*
  - : A callback function invoked to update the element's DOM tree during the SPA view transition process. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). The callback is invoked once the API has taken a snapshot of the current page. When the promise returned by the callback fulfills, the view transition begins in the next frame. If the promise returned by the callback rejects, the transition is abandoned.
- `options` *[optional]*
  - : An object containing options to configure the view transition. It can include the following properties:
    - `update` *[optional]*
      - : The same `updateCallback` function described above. Defaults to `null`.
    - `types` *[optional]*
      - : An array of strings representing the types applied to the view transition. [View transition types](Web-API-View_Transition_API-Using_types--9234027e49.md) enable selective application of CSS styles or JavaScript logic based on the type of transition occurring. Defaults to an empty array.

### Return value

A [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object instance.

## Description

Calling `Element.startViewTransition()` on an element creates a view transition scoped to that element's DOM subtree. Any DOM changes performed inside the `startViewTransition()` callback will transition only if those updates happen inside the calling element's DOM subtree. The element is referred to as the **root** of the view transition, and the DOM subtree is referred to as the **scope** of the view transition.

An element-scoped view transition's [pseudo-element tree](Web-API-View_Transition_API-Using--c38cdedf20.md) is placed inside the transition root element, as shown in the following example, where a view transition is running on a link:

```plain
<a href="#">
  ├─ ::view-transition
  │  └─ ::view-transition-group(root)
  │     └─ ::view-transition-image-pair(root)
  │        ├─ ::view-transition-old(root)
  │        └─ ::view-transition-new(root)
  |
  |
  "Link text"
</a>
```

Element-scoped view transitions have many advantages over their document-scoped counterparts:

- You can run more than one at a time.
- When running, only the view transition's scope ceases to be interactive until the transition is finished; the rest of the page continues to be interactive. Document-scoped view transitions render the entire page non-interactive until the transition is complete.
- The transition pseudo-element tree sits only over the top of the element scope, not the entire page, meaning that you don't get the same issues associated with stacked elements disappearing underneath the updating part of the page when a document-scoped transition animation starts.
- If the contents of the scope are clipped using [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow), they will stay clipped while undergoing a view transition. Document-scoped view transitions spill out of clipping containers because their pseudo-element trees are drawn over the top of the entire page.

## Examples

See [Using element-scoped view transitions](Web-API-View_Transition_API-Using_element-scoped--f02bde6b44.md) for more examples.

### Animating a slideshow

This is a basic example of using an element-scoped view transition to smoothly animate the DOM changes to a slideshow when a button is clicked.

#### HTML

The HTML includes a [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element to represent the slideshow, a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) to press to change the slide content, and some surrounding [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) content.

```html live-sample___basic_usage
<p>
  Lorem ipsum dolor sit amet, consectetur adipisicing elit. Donec a diam lectus.
  Set sit amet ipsum mauris.
</p>
<section>Slide 1</section>
<button>Update slide</button>
<p>
  Maecenas congue ligula as quam viverra nec consectetur ant hendrerit. Donec et
  mollis dolor.
</p>
```

#### CSS

The CSS uses [flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) to center the slide's content and sets the [animation-duration](../web-css/Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md) of the view transition to `1s` via the [::view-transition-group](../web-css/Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md) pseudo-element.

```css hidden live-sample___basic_usage
html {
  font-family: sans-serif;
}
section {
  height: 200px;
  font-size: 2rem;
  background-color: green;
}
button {
  position: absolute;
  top: 5px;
  right: 5px;
}
```

```css live-sample___basic_usage
section {
  display: flex;
  justify-content: center;
  align-items: center;
}
::view-transition-group(root) {
  animation-duration: 1s;
}
```

#### JavaScript

The script starts by grabbing references to the `<section>` and `<button>` elements and adding a `click` event listener to the button.

```js live-sample___basic_usage
const slide = document.querySelector("section");
const btn = document.querySelector("button");
btn.addEventListener("click", handleClick);
```

Next, we define a function called `updateSlide()`, which toggles the content and background color of the slide between two sets of values.

```js live-sample___basic_usage
function updateSlide() {
  if (slide.textContent === "Slide 1") {
    slide.textContent = "Slide 2";
    slide.style.backgroundColor = "orange";
  } else {
    slide.textContent = "Slide 1";
    slide.style.backgroundColor = "green";
  }
}
```

Finally, we define the event handler function, `handleClick()`. When the button is clicked, we first check whether `Element.startViewTransition()` exists, and if not, just run the `updateSlide()` function and `return`. This ensures that the update will still work in non-supporting browsers, albeit without the animation. If `Element.startViewTransition()` is supported, we call it on the `<section>` element, and call `updateSlide()` inside its callback.

```js live-sample___basic_usage
function handleClick() {
  if (!slide.startViewTransition) {
    updateSlide();
    return;
  }

  const transition = slide.startViewTransition(() => {
    updateSlide();
  });
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/startViewTransition)

Click the "Update slide" button to update the slide element DOM and see the view transition.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/startViewTransition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/startViewTransition)

## See also

- [Element.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Element/activeViewTransition)
- [Document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md)
- [:active-view-transition](../web-css/Web-CSS-Reference-Selectors--active-view-transition--2811f14e30.md) pseudo-class
- [:active-view-transition-type()](../web-css/Web-CSS-Reference-Selectors--active-view-transition-type--7a151784fc.md) pseudo-class
- [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)
- [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md)
- [Using view transition types](Web-API-View_Transition_API-Using_types--9234027e49.md)
- [Using element-scoped view transitions](Web-API-View_Transition_API-Using_element-scoped--f02bde6b44.md)
