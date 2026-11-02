---
title: MDN — PageRevealEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ff116e503a8ae62e13fd83488f86dcaf4ff95c324dac4fd6154243ba4181291
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — PageRevealEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) · [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md) · [Window: requestAnimationFrame() method](Web-API-Window-requestAnimationFrame--4318688d87.md) · [`<head>` HTML document metadata (header) element](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pagerevealevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pagerevealevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PageRevealEvent`

## Reference text

The **`PageRevealEvent`** event object is made available inside handler functions for the [pagereveal](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagereveal_event) event.

During a cross-document navigation, it allows you to manipulate a related [view transition](Web-API-View_Transition_API--5fc7f2d06c.md) (providing access to the relevant [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object) from the document being navigated _to_, if a view transition was triggered by the navigation.

Outside view transitions, this event is also useful for cases such as triggering a startup animation, or reporting a page view. It's equivalent to the first [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md) run after a cross-document navigation, if you were to trigger `requestAnimationFrame()` in the [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) of the document. For example, if you ran the following `reveal()` function in the `<head>`:

```js
function reveal() {
  // Include startup animation here
}
/* This will fire in the first rendered frame after loading */
requestAnimationFrame(() => reveal());

/* This will fire if the page is restored from BFCache */
window.onpagehide = () => requestAnimationFrame(() => reveal());
```

## Constructor

- [PageRevealEvent()](https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent/PageRevealEvent)
  - : Creates a new `PageRevealEvent` object instance.

## Instance properties

- [viewTransition](https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent/viewTransition) *[read-only]*
  - : Contains a [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object representing the active view transition for the cross-document navigation.

## Examples

```js
window.addEventListener("pagereveal", async (e) => {
  // If the "from" history entry does not exist, return
  if (!navigation.activation.from) return;

  // Only run this if an active view transition exists
  if (e.viewTransition) {
    const fromUrl = new URL(navigation.activation.from.url);
    const currentUrl = new URL(navigation.activation.entry.url);

    // Went from profile page to homepage
    // ~> Set VT names on the relevant list item
    if (isProfilePage(fromUrl) && isHomePage(currentUrl)) {
      const profile = extractProfileNameFromUrl(fromUrl);

      // Set view-transition-name values on the elements to animate
      document.querySelector(`#${profile} span`).style.viewTransitionName =
        "name";
      document.querySelector(`#${profile} img`).style.viewTransitionName =
        "avatar";

      // Remove names after snapshots have been taken
      // so that we're ready for the next navigation
      await e.viewTransition.ready;
      document.querySelector(`#${profile} span`).style.viewTransitionName =
        "none";
      document.querySelector(`#${profile} img`).style.viewTransitionName =
        "none";
    }

    // Went to profile page
    // ~> Set VT names on the main title and image
    if (isProfilePage(currentUrl)) {
      // Set view-transition-name values on the elements to animate
      document.querySelector(`#detail main h1`).style.viewTransitionName =
        "name";
      document.querySelector(`#detail main img`).style.viewTransitionName =
        "avatar";

      // Remove names after snapshots have been taken
      // so that we're ready for the next navigation
      await e.viewTransition.ready;
      document.querySelector(`#detail main h1`).style.viewTransitionName =
        "none";
      document.querySelector(`#detail main img`).style.viewTransitionName =
        "none";
    }
  }
});
```

> [!NOTE]
> See [List of Chrome DevRel team members](https://view-transitions.chrome.dev/profiles/mpa/) for the live demo this code is taken from.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent)

## See also

- [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)
