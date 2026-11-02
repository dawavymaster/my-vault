---
title: MDN — NavigationActivation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationActivation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 833e442feb28e850e1edd889f1d9335b00a99458b470bd90c1dbeb7d5366f0b2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — NavigationActivation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) · [Navigation API](Web-API-Navigation_API--51e1e0df0f.md) · [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationActivation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationactivation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationactivation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NavigationActivation`

## Reference text

The **`NavigationActivation`** interface of the [Navigation API](Web-API-Navigation_API--51e1e0df0f.md) represents a recent cross-document navigation. It contains the navigation type and outgoing and inbound document history entries.

This object is accessed via the [PageSwapEvent.activation](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent/activation) and [Navigation.activation](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/activation) properties. Note that, in each case, the `NavigationActivation` represents a different navigation:

- `Navigation.activation` represents information about the navigation to the current page.
- `PageSwapEvent.activation` represents information about the navigation to the next page.

## Instance properties

- [entry](https://developer.mozilla.org/en-US/docs/Web/API/NavigationActivation/entry) *[read-only]*
  - : Contains a [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) object representing the history entry for the inbound ("to") document in the navigation. This is equivalent to the [Navigation.currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) property at the moment the inbound document was activated.
- [from](https://developer.mozilla.org/en-US/docs/Web/API/NavigationActivation/from) *[read-only]*
  - : Contains a [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) object representing the history entry for the outgoing ("from") document in the navigation.
- [navigationType](https://developer.mozilla.org/en-US/docs/Web/API/NavigationActivation/navigationType) *[read-only]*
  - : Contains a string indicating the type of navigation.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationActivation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationActivation)

## See also

- [Navigation API](Web-API-Navigation_API--51e1e0df0f.md)
- [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)
