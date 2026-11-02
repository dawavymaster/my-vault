---
title: MDN — PageSwapEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4ef074c2330a65d25711aa8cb1d214abce899e6cb7729613801be871e2943505
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — PageSwapEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NavigationActivation](Web-API-NavigationActivation--226c6d270e.md) · [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) · [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pageswapevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pageswapevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PageSwapEvent`

## Reference text

The **`PageSwapEvent`** event object is made available inside handler functions for the [pageswap](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageswap_event) event.

The `pageswap` event is fired when you navigate across documents, when the previous document is about to unload. During a cross-document navigation, the `PageSwapEvent` event object allows you to manipulate the related [view transition](Web-API-View_Transition_API--5fc7f2d06c.md) (providing access to the relevant [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object) from the document being navigated _from_, if a view transition was triggered by the navigation. It also provides access to information on the navigation type and current and destination documents.

## Constructor

- [PageSwapEvent()](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent/PageSwapEvent)
  - : Creates a new `PageSwapEvent` object instance.

## Instance properties

- [activation](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent/activation) *[read-only]*
  - : Contains a [NavigationActivation](Web-API-NavigationActivation--226c6d270e.md) object containing the navigation type and current and destination document history entries for a same-origin navigation. If the navigation has a cross-origin URL anywhere in the redirect chain, it returns `null`.
- [viewTransition](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent/viewTransition) *[read-only]*
  - : Contains a [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object representing the active view transition for the cross-document navigation.

## Examples

```js
window.addEventListener("pageswap", async (e) => {
  // Only run this if an active view transition exists
  if (e.viewTransition) {
    const currentUrl = e.activation.from?.url
      ? new URL(e.activation.from.url)
      : null;
    const targetUrl = new URL(e.activation.entry.url);

    // Going from profile page to homepage
    // ~> The big img and title are the ones!
    if (isProfilePage(currentUrl) && isHomePage(targetUrl)) {
      // Set view-transition-name values on the elements to animate
      document.querySelector(`#detail main h1`).style.viewTransitionName =
        "name";
      document.querySelector(`#detail main img`).style.viewTransitionName =
        "avatar";

      // Remove view-transition-names after snapshots have been taken
      // Stops naming conflicts resulting from the page state persisting in BFCache
      await e.viewTransition.finished;
      document.querySelector(`#detail main h1`).style.viewTransitionName =
        "none";
      document.querySelector(`#detail main img`).style.viewTransitionName =
        "none";
    }

    // Going to profile page
    // ~> The clicked items are the ones!
    if (isProfilePage(targetUrl)) {
      const profile = extractProfileNameFromUrl(targetUrl);

      // Set view-transition-name values on the elements to animate
      document.querySelector(`#${profile} span`).style.viewTransitionName =
        "name";
      document.querySelector(`#${profile} img`).style.viewTransitionName =
        "avatar";

      // Remove view-transition-names after snapshots have been taken
      // Stops naming conflicts resulting from the page state persisting in BFCache
      await e.viewTransition.finished;
      document.querySelector(`#${profile} span`).style.viewTransitionName =
        "none";
      document.querySelector(`#${profile} img`).style.viewTransitionName =
        "none";
    }
  }
});
```

> [!NOTE]
> See [List of Chrome DevRel team members](https://view-transitions.chrome.dev/profiles/mpa/) for the live demo this code is taken from.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent)

## See also

- [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)
