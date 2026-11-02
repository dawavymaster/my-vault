---
title: MDN — Using view transition types
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using_types
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2a1a779a03f619f0508dec0944ca4c3712dc27c025eb6b459db505a16dab4cea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1624
---

# MDN — Using view transition types

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: startViewTransition() method](Web-API-Document-startViewTransition--436016824b.md) · [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) · [ViewTransition: types property](Web-API-ViewTransition-types--d1a6bc4513.md) · [ViewTransitionTypeSet](Web-API-ViewTransitionTypeSet--120212ebdd.md) · [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md) · [`@keyframes` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using_types) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/view_transition_api/using_types/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/view_transition_api/using_types/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using_types)

View transition types provide a mechanism by which different **types** can be specified for active view transitions. CSS can then be used to apply different animations to DOM elements when their content updates, depending on the transition type specified. For example, you might want to apply different animations to an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element in an image gallery app as the displayed image changes depending on whether you are moving forward or backward in the sequence, deleting an image, or adding an image into the sequence.

This article shows how to use types along with same-document view transitions and cross-document view transitions.

## Examples

We'll demonstrate what you need to know about view transition types by walking through code contained in the following three examples:

- [SPA transition types gallery](https://mdn.github.io/dom-examples/view-transitions/spa-gallery-transition-types/) ([source code](https://github.com/mdn/dom-examples/tree/main/view-transitions/spa-gallery-transition-types)): An SPA image gallery that uses transition types to apply different transition animations when the images are moved between using the prev button, next button, and by clicking directly on an image.
- [MPA transition types example](https://mdn.github.io/dom-examples/view-transitions/mpa-chapter-nav-transition-types/) ([source code](https://github.com/mdn/dom-examples/tree/main/view-transitions/mpa-chapter-nav-transition-types)): A story app with a chapter on each page. Demonstrates how to apply view transition animations across pages selectively with a transition type.
- [MPA multiple transition types example](https://mdn.github.io/dom-examples/view-transitions/mpa-chapter-nav-multiple-transition-types/) ([source code](https://github.com/mdn/dom-examples/tree/main/view-transitions/mpa-chapter-nav-multiple-transition-types)): Builds on the previous example by demonstrating how to apply different view transition animations across pages selectively with different transition types. The transition type is determined on-the-fly with JavaScript during the navigation.

We won't explain how all the code works, just the bits relevant to view transition types. We've provided comments in the code to explain what each part is doing.

## Using types with SPA view transitions

To apply different types to SPA view transitions, we pass the type names into the [Document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md) method call that kicks off the transition. The method can accept an object as a parameter containing an `update` callback function that handles the DOM updates you want to animate, and a `types` array containing strings representing the type names.

Let's look at an example from our [SPA transition types gallery](https://mdn.github.io/dom-examples/view-transitions/spa-gallery-transition-types/):

```js
document.startViewTransition({
  update() {
    displayedImage.src = `${baseURL}${images[newId].filename}`;
    displayedImage.alt = images[newId].alt;
    displayedImage.setAttribute("data-id", newId);
    caption.textContent = images[newId].alt;
  },
  types: ["backwards"],
});
```

When the "Previous" button is pressed, this code is run — the callback function updates the displayed image to display the previous image in the sequence (including updating its alt text, `data-id` representing the sequence number, and caption), and the `types` array specifies that the view transition should be run with a type of `backwards`.

> [!NOTE]
> The types set on the view transition in the `types` array can be accessed via the [types](Web-API-ViewTransition-types--d1a6bc4513.md) property of the [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object returned by the `startViewTransition()` method. The `types` property is a [ViewTransitionTypeSet](Web-API-ViewTransitionTypeSet--120212ebdd.md). This is a [Set-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md), which means you can modify the types applied to a view transition on-the-fly using methods available on it such as `clear()`, `add()`, and `delete()`.

### Applying custom animations in CSS

Over in the CSS, we can customize styles for the active transition using the [:active-view-transition](../web-css/Web-CSS-Reference-Selectors--active-view-transition--2811f14e30.md) and [:active-view-transition-type()](../web-css/Web-CSS-Reference-Selectors--active-view-transition-type--7a151784fc.md) pseudo-classes. Respectively, these allow you to create selectors that match when any view transition is active, or only when a view transition with a certain type is active.

First of all, we define a bunch of styles that are applied when a view transition is active, regardless of its type, selected using `:active-view-transition`. In this nested block, we apply a [view-transition-name](../web-css/Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) value of `none` to the document [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) to turn view transitions off for most of the document. We then apply `view-transition-name` values of `image` and `caption` to the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) and [figcaption](../web-html/Web-HTML-Reference-Elements-figcaption--21bee4bf12.md) elements respectively, so changes to their DOM state are captured in separate snapshots and they can be animated independently.

Finally, we use the [::view-transition-old()](../web-css/Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md) and [::view-transition-new()](../web-css/Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md) pseudo-elements to apply specific animations to the `caption` outgoing and incoming view. We want these animations to be applied to the `<figcaption>` regardless of the specified type.

```css
html:active-view-transition {
  :root {
    view-transition-name: none;
  }
  .displayed-img {
    view-transition-name: image;
  }
  figcaption {
    view-transition-name: caption;
  }

  &::view-transition-old(caption) {
    animation-name: fade-out;
  }
  &::view-transition-new(caption) {
    animation-name: fade-in;
    animation-delay: 0.6s;
  }
}
```

The next stage is to apply different animations to the `image` outgoing and incoming views, depending on whether the `type` of the active view transition is `forwards` (the "Next" button was pressed), `backwards` (the "Previous" button was pressed), or `upwards` (a thumbnail image was clicked). This is done using three `:active-view-transition-type()` rulesets, each applying different [animation-name](../web-css/Web-CSS-Reference-Properties-animation-name--ab72a78739.md) values to the `::view-transition-old()` and `::view-transition-new()` pseudo-elements for each separate type:

```css
html:active-view-transition-type(forwards) {
  &::view-transition-old(image) {
    animation-name: slide-out-to-left;
  }
  &::view-transition-new(image) {
    animation-name: slide-in-from-right;
  }
}

html:active-view-transition-type(backwards) {
  &::view-transition-old(image) {
    animation-name: slide-out-to-right;
  }
  &::view-transition-new(image) {
    animation-name: slide-in-from-left;
  }
}

html:active-view-transition-type(upwards) {
  &::view-transition-old(image) {
    animation-name: slide-out-to-top;
  }
  &::view-transition-new(image) {
    animation-name: slide-in-from-top;
    animation-delay: 0.6s;
  }
}
```

In the case of the `::view-transition-new(image)` animation for the `upwards` type, we've also included an [animation-delay](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md) value of `0.6s` to stop the new content sliding in from the top of the screen until the old content has finished sliding out. It looks strange if the two overlap, in this case.

Further down the stylesheet, we set the [animation-duration](../web-css/Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md) of all animations in all groups to `0.6s`, which explains why the delay set earlier was `0.6s`:

```css
::view-transition-group(*) {
  animation-duration: 0.6s;
}
```

> [!NOTE]
> For brevity, we've not shown all of the [@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) definition code for the animations referenced above. You can find these in the [source code](https://github.com/mdn/dom-examples/tree/main/view-transitions/spa-gallery-transition-types).

## Using types with cross-document view transitions via `@view-transition`

To apply different types to cross-document view transitions, you can set them in the [`types`](../web-css/Web-CSS-Reference-At-rules--view-transition--1102a144e3.md) descriptor of the [@view-transition](../web-css/Web-CSS-Reference-At-rules--view-transition--1102a144e3.md) at-rule, which contains one or more types separated by commas.

For example, in our [MPA transition types example](https://mdn.github.io/dom-examples/view-transitions/mpa-chapter-nav-transition-types/), the `@view-transition` at-rule in the shared stylesheet looks like this:

```css
@view-transition {
  navigation: auto;
  types: slide;
}
```

Over in the CSS, we can customize the animations applied to the active view transition based on its type in the same way as we did in the SPA example:

```css
html:active-view-transition-type(slide) {
  :root {
    view-transition-name: none;
  }
  section {
    view-transition-name: chapter;
  }
  &::view-transition-old(chapter) {
    animation-name: slide-out-to-left;
  }
  &::view-transition-new(chapter) {
    animation-name: slide-in-from-right;
  }
}
```

Here we apply several styles when the active view transition has a `type` of `slide` using the `:active-view-transition-type(slide)` selector. We apply a `view-transition-name` of `none` to the `:root` element to stop any snapshot capture, and then override it with a `view-transition-name` of `chapter` set on the page `<section>` element — this is the only part of the documents we want to apply a view transition to.

Next, we use `::view-transition-old(chapter)` and `::view-transition-new(chapter)` to apply custom animations to the `<section>` as its content transitions between pages.

## Applying different cross-document types using `pageswap` and `pagereveal` events

The above works OK, but it's not ideal — when a new page is navigated to, the old page content always disappears to the left, and the new page content always appears from the right. This animation is fine when you are moving to a later chapter, but (at least, for users of left-to-right languages like English) it feels counter-intuitive when moving to an earlier chapter. For later-to-earlier chapter movements, it would be better to reverse the animation direction.

To apply different types to the active view transition based on different navigation types, we need to manipulate the [types](Web-API-ViewTransition-types--d1a6bc4513.md) property of the corresponding `ViewTransition` object. This is available in the:

- [PageSwapEvent.viewTransition](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent/viewTransition) event object property of the [pageswap](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageswap_event) event in the case of the outgoing page.
- [PageRevealEvent.viewTransition](https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent/viewTransition) event object property of the [pagereveal](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagereveal_event) event in the case of the incoming page.

The [MPA multiple transition types example](https://mdn.github.io/dom-examples/view-transitions/mpa-chapter-nav-multiple-transition-types/) demonstrates how to use this technique. This is similar to the previous example, but with some notable differences, which we'll explain below.

### Determining the animation type via JavaScript

Let's look at the shared JavaScript file. First of all, we define a custom function, `determineTransitionType()`, which looks at the URL of the outgoing page and incoming page and from those determines whether the navigation type is `backwards` (moving to an earlier chapter) or `forwards` (moving to a later chapter).

The chapter pages are named sequentially (`index.html`, then `index2.html`, `index3.html`, etc.), therefore, we compare the number contained in the filenames to see whether the navigation is `backwards` (outgoing page number is higher than incoming page number) or forwards (outgoing page number is lower than incoming page number).

The code you use to determine the type to apply will depend on your project. You can find detailed comments explaining how the below code works in our [source code](https://github.com/mdn/dom-examples/tree/main/view-transitions/mpa-chapter-nav-multiple-transition-types).

```js
const determineTransitionType = (oldNavigationEntry, newNavigationEntry) => {
  const currentURL = oldNavigationEntry.url;
  const destinationURL = newNavigationEntry.url;

  function determinePageIndex(url) {
    const array = url.split("/");
    const slug = array[array.length - 1];
    if (slug.indexOf("html") === -1) {
      return 0;
    }
    const pageIndex = slug.replace("index", "").replace(".html", "");
    if (pageIndex === "") {
      return 0;
    }
    return parseInt(pageIndex, 10);
  }

  const currentPageIndex = determinePageIndex(currentURL);
  const destinationPageIndex = determinePageIndex(destinationURL);

  if (currentPageIndex > destinationPageIndex) {
    return "backwards";
  } else if (currentPageIndex < destinationPageIndex) {
    return "forwards";
  }
};
```

Next, we use a [pageswap](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageswap_event) event listener to set the transition type for the outgoing page. Inside the event handler function, we grab the old and new navigation entries from the event object's [activation](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent/activation) property, pass these to the `determineTransitionType()` function to determine the type, then assign the type to the view transition using the [ViewTransition.types](Web-API-ViewTransition-types--d1a6bc4513.md) property's `add()` method.

```js
window.addEventListener("pageswap", async (e) => {
  const transitionType = determineTransitionType(
    e.activation.from,
    e.activation.entry,
  );

  console.log(`pageSwap: ${transitionType}`);
  e.viewTransition.types.add(transitionType);
});
```

Finally, we use a [pagereveal](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagereveal_event) event listener to set the transition type for the incoming page. Inside the event handler function, we grab the old and new navigation entries from the [Navigation.activation](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/activation) property and pass these to the `determineTransitionType()` function to determine the type. We assign the type to the view transition using the [ViewTransition.types](Web-API-ViewTransition-types--d1a6bc4513.md) property's `add()` method, unless the type is `undefined`, in which case we skip that step.

```js
window.addEventListener("pagereveal", async (e) => {
  const transitionType = determineTransitionType(
    navigation.activation.from,
    navigation.activation.entry,
  );

  console.log(`pageReveal: ${transitionType}`);
  if (transitionType !== undefined) {
    e.viewTransition.types.add(transitionType);
  }
});
```

> [!NOTE]
> The `determineTransitionType()` function can return `undefined` if neither the `backwards` nor `forwards` conditions are true. This can occur if the user reloads the page, in which case the current page and destination page are the same page, therefore the index values are the same.

### Applying custom animations in CSS

Now we've got an appropriate type set on the active view transition depending on the navigation type, we can set different animations for each type in our CSS, in the same way as we saw in previous examples:

```css
html:active-view-transition {
  nav {
    view-transition-name: none;
  }
  section {
    view-transition-name: chapter;
  }
}

html:active-view-transition-type(forwards) {
  &::view-transition-old(chapter) {
    animation-name: slide-out-to-left;
  }
  &::view-transition-new(chapter) {
    animation-name: slide-in-from-right;
  }
}

html:active-view-transition-type(backwards) {
  &::view-transition-old(chapter) {
    animation-name: slide-out-to-right;
  }
  &::view-transition-new(chapter) {
    animation-name: slide-in-from-left;
  }
}
```

Note also that we have removed the `types` descriptor from the `@view-transition` at-rule in the shared CSS. We need the `navigation` descriptor to enable cross-document view transitions, but we are handling types in our JavaScript, so we don't need to set them here.

```css
@view-transition {
  navigation: auto;
}
```

## See also

- [View transition API](Web-API-View_Transition_API--5fc7f2d06c.md)
- [Handle multiple view transition styles with view transition types (SPA)](https://developer.chrome.com/docs/web-platform/view-transitions/same-document#view-transition-types) on developer.chrome.com (2024)
- [View transition types in cross-document view transitions](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document#view-transition-types) on developer.chrome.com (2024)
