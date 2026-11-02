---
title: 'MDN — Navigation: navigate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6aa1ab722f01482b2f82a25b42bd6e555bed12b719ea4508b43b90e16b1e7ced
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 473
---

# MDN — Navigation: navigate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [History API](Web-API-History_API--cb1219a339.md) · [Location](Web-API-Location--bc5c94c778.md) · [Navigation](Web-API-Navigation--f1ceed2eab.md) · [Navigation: navigate event](Web-API-Navigation-navigate_event--be94c3783a.md) · [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/navigate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/navigate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigation.navigate`

## Reference text

The **`navigate()`** method of the
[Navigation](Web-API-Navigation--f1ceed2eab.md) interface navigates to a specific URL, updating any provided state in the history entries list.

## Syntax

```js-nolint
navigate(url)
navigate(url, options)
```

### Parameters

- `url`
  - : The destination URL to navigate to. Note that when calling `navigate()` on another window's `navigation` object, the URL will be resolved relative to the target window's URL, not the calling window's URL. This matches the behavior of the [History API](Web-API-History_API--cb1219a339.md), but not the behavior of the [Location API](Web-API-Location--bc5c94c778.md). Note also that `javascript:` URLs are not allowed for security reasons.
- `options` *[optional]*
  - : An options object containing the following properties:
    - `state` *[optional]*
      - : Developer-defined information to be stored in the associated [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) once the navigation is complete, retrievable via [getState()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/getState). This can be any data type. You might, for example, wish to store a page visit count for analytics purposes, or store UI state details so the view can be shown exactly as the user last left it. Any data stored in `state` must be [structured-cloneable](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).
    - `info` *[optional]*
      - : Developer-defined information to be passed along to the [navigate](Web-API-Navigation-navigate_event--be94c3783a.md) event, made available in [NavigateEvent.info](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/info). This can be any data type. You might, for example, wish to display newly-navigated content with a different animation depending on how it was navigated to (swipe left, swipe right, or go home). A string indicating which animation to use could be passed in as `info`.
    - `history` *[optional]*
      - : An enumerated value that sets the history behavior of this navigation. The available values are:
        - `auto`: The default value; will usually perform a `push` navigation but will perform a `replace` navigation under special circumstances (see the `NotSupportedError` description below).
        - `push`: Will push a new [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) onto the entries list, or fail under special circumstances (see the `NotSupportedError` description below).
        - `replace`: Will replace the current [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md).

### Return value

An object with the following properties:

- `committed`
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will fulfill when the visible URL has changed and a new [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) has been created.
- `finished`
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will fulfill when all promises returned by the `intercept()` handler are fulfilled. This is equivalent to the [NavigationTransition.finished](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition/finished) promise fulfilling, when the [navigatesuccess](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigatesuccess_event) event fires.

Either one of these promises rejects if the navigation has failed for some reason.

### Exceptions

- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `state` parameter contains values that are not structured-cloneable.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the document is not currently active.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `url` parameter is not a valid URL.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The `history` option is set to `push`, and the browser is currently showing the initial `about:blank` document.
    - The `url`'s scheme is `javascript`.

## Examples

### Set up home button

```js
function initHomeBtn() {
  // Get the key of the first loaded entry
  // so the user can always go back to this view.
  const { key } = navigation.currentEntry;
  backToHomeButton.onclick = () => {
    navigation.traverseTo(key);
  };
}
// Intercept navigate events, such as link clicks, and
// replace them with single-page navigations
navigation.addEventListener("navigate", (event) => {
  event.intercept({
    async handler() {
      // Navigate to a different view,
      // but the "home" button will always work.
    },
  });
});
```

### A smart back button

A page-supplied "back" button can take you back, even after reload, by inspecting the previous history entries:

```js
backButtonEl.addEventListener("click", () => {
  if (
    navigation.entries()[navigation.currentEntry.index - 1]?.url ===
    "/product-listing"
  ) {
    navigation.back();
  } else {
    // If the user arrived here in some other way
    // e.g. by typing the URL directly:
    navigation.navigate("/product-listing", { history: "replace" });
  }
});
```

### Using info and state

```js
async function navigateHandler() {
  await navigation.navigate(url, {
    info: { animation: "swipe-right" },
    state: { infoPaneOpen: true },
  }).finished;

  // Update application state
  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigate)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
