---
title: MDN — ViewTransition
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c30daec20ce76a1392001dacaf44482a1e31d0e7de05877ed79fa13a4b4c151
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 415
---

# MDN — ViewTransition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: startViewTransition() method](Web-API-Document-startViewTransition--436016824b.md) · [Element](Web-API-Element--269bf6482f.md) · [ViewTransition: finished property](Web-API-ViewTransition-finished--62e119c58a.md) · [ViewTransition: types property](Web-API-ViewTransition-types--d1a6bc4513.md) · [ViewTransition: waitUntil() method](Web-API-ViewTransition-waitUntil--b428414195.md) · [ViewTransitionTypeSet](Web-API-ViewTransitionTypeSet--120212ebdd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtransition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtransition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ViewTransition`

## Reference text

The **`ViewTransition`** interface of the [View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View%20Transition%20API) represents an active view transition, and provides functionality to react to the transition reaching different states (e.g., ready to run the animation, or animation finished) or skip the transition altogether.

This object type is made available in the following ways:

- Via the [Document.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeViewTransition) property. This provides a consistent way to access the active view transition in any context, without having to worry about saving it for easy access later on.
- In the case of same-document (SPA) transitions, it is also returned by the [document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md) method.
- In the case of cross-document (MPA) transitions, it is also made available:
  - In the outgoing page via the [pageswap](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageswap_event) event object's [PageSwapEvent.viewTransition](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent/viewTransition) property.
  - In the inbound page via the [pagereveal](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagereveal_event) event object's [PageRevealEvent.viewTransition](https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent/viewTransition) property.

When a view transition is triggered by a `startViewTransition()` call (or a page navigation in the case of MPA transitions), a sequence of steps is followed as explained in [The view transition process](Web-API-View_Transition_API-Using--c38cdedf20.md). This also explains when the different promises fulfill.

## Instance properties

- [ViewTransition.finished](Web-API-ViewTransition-finished--62e119c58a.md) *[read-only]*
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills once the transition animation is finished, and the new page view is visible and interactive to the user.
- [ViewTransition.ready](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/ready) *[read-only]*
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills once the pseudo-element tree is created and the transition animation is about to start.
- [ViewTransition.transitionRoot](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/transitionRoot) *[read-only]* *[experimental]*
  - : A reference to the root [Element](Web-API-Element--269bf6482f.md) of the view transition scope.
- [ViewTransition.types](Web-API-ViewTransition-types--d1a6bc4513.md) *[read-only]*
  - : A [ViewTransitionTypeSet](Web-API-ViewTransitionTypeSet--120212ebdd.md) that allows the types set on the view transition to be accessed and modified.
- [ViewTransition.updateCallbackDone](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/updateCallbackDone) *[read-only]*
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills when the promise returned by the [document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md) method's callback fulfills.

## Instance methods

- [skipTransition()](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/skipTransition)
  - : Skips the animation part of the view transition, but doesn't skip running the [document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md) callback that updates the DOM.
- [waitUntil()](Web-API-ViewTransition-waitUntil--b428414195.md) *[experimental]*
  - : Delays finishing the view transition and the destruction of the associated pseudo-element tree until a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) passed into the method has resolved.

## Examples

In the following SPA example, the [ViewTransition.ready](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/ready) promise is used to trigger a custom circular reveal view transition emanating from the position of the user's cursor on click, with animation provided by the [Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Animations%20API).

```js
// Store the last click event
let lastClick;
addEventListener("click", (event) => (lastClick = event));

function spaNavigate(data) {
  // Fallback for browsers that don't support this API:
  if (!document.startViewTransition) {
    updateTheDOMSomehow(data);
    return;
  }

  // Get the click position, or fallback to the middle of the screen
  const x = lastClick?.clientX ?? innerWidth / 2;
  const y = lastClick?.clientY ?? innerHeight / 2;
  // Get the distance to the furthest corner
  const endRadius = Math.hypot(
    Math.max(x, innerWidth - x),
    Math.max(y, innerHeight - y),
  );

  // Create a transition:
  const transition = document.startViewTransition(() => {
    updateTheDOMSomehow(data);
  });

  // Wait for the pseudo-elements to be created:
  transition.ready.then(() => {
    // Animate the root's new view
    document.documentElement.animate(
      {
        clipPath: [
          `circle(0 at ${x}px ${y}px)`,
          `circle(${endRadius}px at ${x}px ${y}px)`,
        ],
      },
      {
        duration: 500,
        easing: "ease-in",
        // Specify which pseudo-element to animate
        pseudoElement: "::view-transition-new(root)",
      },
    );
  });
}
```

This animation also requires the following CSS, to turn off the default CSS animation and stop the old and new view states from blending in any way (the new state "wipes" right over the top of the old state, rather than transitioning in):

```css
::view-transition-image-pair(root) {
  isolation: auto;
}

::view-transition-old(root),
::view-transition-new(root) {
  animation: none;
  mix-blend-mode: normal;
  display: block;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition)

## See also

- [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)
- [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md)
- [Using view transition types](Web-API-View_Transition_API-Using_types--9234027e49.md)
- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
