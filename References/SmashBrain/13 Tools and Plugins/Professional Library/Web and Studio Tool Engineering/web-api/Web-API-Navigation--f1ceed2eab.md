---
title: MDN — Navigation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 53f37a4263ead4efc22af0c5162a8daf4d0f222b912907300e4bcf5c02030809
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 407
---

# MDN — Navigation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Navigation: back() method](Web-API-Navigation-back--3c06ae1190.md) · [Navigation: forward() method](Web-API-Navigation-forward--f2859c79aa.md) · [Navigation: navigate() method](Web-API-Navigation-navigate--dba3a7074a.md) · [Navigation: navigate event](Web-API-Navigation-navigate_event--be94c3783a.md) · [Navigation: reload() method](Web-API-Navigation-reload--e9b8402e68.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Navigation`

## Reference text

The **`Navigation`** interface of the [Navigation API](https://developer.mozilla.org/en-US/docs/Web/API/Navigation%20API) allows control over all navigation actions for the current `window` in one central place, including initiating navigations programmatically, examining navigation history entries, and managing navigations as they happen.

It is accessed via the [Window.navigation](https://developer.mozilla.org/en-US/docs/Web/API/Window/navigation) property.

The Navigation API only exposes history entries created in the current browsing context that have the same origin as the current page (e.g., not navigations inside embedded [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s, or cross-origin navigations), providing an accurate list of all previous history entries just for your app. This makes traversing the history a much less fragile proposition than with the older [History API](https://developer.mozilla.org/en-US/docs/Web/API/History%20API).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation)

## Instance properties

_Inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [activation](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/activation) *[read-only]*
  - : Returns a [NavigationActivation](Web-API-NavigationActivation--226c6d270e.md) object containing information about the most recent cross-document navigation, which "activated" this Document.
- [canGoBack](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/canGoBack) *[read-only]*
  - : Returns `true` if it is possible to navigate backwards in the navigation history
    (i.e., the [currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) is not the first one in the history entry list),
    and `false` if it is not.
- [canGoForward](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/canGoForward) *[read-only]*
  - : Returns `true` if it is possible to navigate forwards in the navigation history
    (i.e., the [currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) is not the last one in the history entry list),
    and `false` if it is not.
- [currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) *[read-only]*
  - : Returns a [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) object representing the location the user is currently
    navigated to right now.
- [transition](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/transition) *[read-only]*
  - : Returns a [NavigationTransition](Web-API-NavigationTransition--3f8c77522b.md) object representing the status of an in-progress navigation,
    which can be used to track it. Returns `null` if no navigation is currently in progress.

## Instance methods

_Inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [back()](Web-API-Navigation-back--3c06ae1190.md)
  - : Navigates backwards by one entry in the navigation history.
- [entries()](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/entries)
  - : Returns an array of [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) objects representing all existing history entries.
- [forward()](Web-API-Navigation-forward--f2859c79aa.md)
  - : Navigates forwards by one entry in the navigation history.
- [navigate()](Web-API-Navigation-navigate--dba3a7074a.md)
  - : Navigates to a specific URL, updating any provided state in the history entries list.
- [reload()](Web-API-Navigation-reload--e9b8402e68.md)
  - : Reloads the current URL, updating any provided state in the history entries list.
- [traverseTo()](Web-API-Navigation-traverseTo--d78aa8655b.md)
  - : Navigates to a specific [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) identified by [key](Web-API-NavigationHistoryEntry-key--845e75abe5.md).
- [updateCurrentEntry()](Web-API-Navigation-updateCurrentEntry--4df9874f0c.md)
  - : Updates the state of the [currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry); used
    in cases where the state change will be independent from a navigation or reload.

## Events

_Inherits events from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [currententrychange](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currententrychange_event)
  - : Fired when the [Navigation.currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) has changed.
- [navigate](Web-API-Navigation-navigate_event--be94c3783a.md)
  - : Fired when [any type of navigation](https://github.com/WICG/navigation-api#appendix-types-of-navigations) is initiated, allowing you to intercept as required.
- [navigateerror](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigateerror_event)
  - : Fired when a navigation fails.
- [navigatesuccess](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigatesuccess_event)
  - : Fired when a successful navigation has finished.

## Examples

### Moving forwards and backwards in the history

```js
async function backHandler() {
  if (navigation.canGoBack) {
    await navigation.back().finished;
    // Handle any required clean-up after
    // navigation has finished
  } else {
    displayBanner("You are on the first page");
  }
}

async function forwardHandler() {
  if (navigation.canGoForward) {
    await navigation.forward().finished;
    // Handle any required clean-up after
    // navigation has finished
  } else {
    displayBanner("You are on the last page");
  }
}
```

### Traversing to a specific history entry

```js
// On JS startup, get the key of the first loaded page
// so the user can always go back there.
const { key } = navigation.currentEntry;
backToHomeButton.onclick = () => navigation.traverseTo(key);

// Navigate away, but the button will always work.
await navigation.navigate("/another_url").finished;
```

### Navigating and updating state

```js
navigation.navigate(url, { state: newState });
```

Or

```js
navigation.reload({ state: newState });
```

Or if the state is independent from a navigation or reload:

```js
navigation.updateCurrentEntry({ state: newState });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
- [Navigation API live demo](https://mdn.github.io/dom-examples/navigation-api/) ([view demo source](https://github.com/mdn/dom-examples/tree/main/navigation-api))
