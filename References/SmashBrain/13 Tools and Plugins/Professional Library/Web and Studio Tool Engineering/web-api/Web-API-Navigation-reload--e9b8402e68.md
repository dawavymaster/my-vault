---
title: 'MDN — Navigation: reload() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigation/reload
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66d1c35ebe517698eb500d64332b5de0ccdfc7c541c7fd95075301b867f3dd98
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 303
---

# MDN — Navigation: reload() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Navigation](Web-API-Navigation--f1ceed2eab.md) · [Navigation: navigate event](Web-API-Navigation-navigate_event--be94c3783a.md) · [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [Window: popstate event](Web-API-Window-popstate_event--bf56a5c094.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/reload) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/reload/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/reload/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigation.reload`

## Reference text

The **`reload()`** method of the [Navigation](Web-API-Navigation--f1ceed2eab.md) interface reloads the current URL, updating any provided state in the history entries list.

Note that `reload()` does not trigger the [`popstate` event](Web-API-Window-popstate_event--bf56a5c094.md), as this is only fired for soft navigations that cause a "traversal" of the history entries.

## Syntax

```js-nolint
reload()
reload(options)
```

### Parameters

- `options` *[optional]*
  - : An options object containing the following properties:
    - `state` *[optional]*
      - : Developer-defined information to be stored in the associated [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) once the navigation is complete, retrievable via [getState()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/getState).
        This can be any data type. You might, for example, wish to store a page visit count for analytics purposes, or store UI state details so the view can be shown exactly as the user last left it.
        Any data stored in `state` must be [structured-cloneable](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).
    - `info` *[optional]*
      - : Developer-defined information to be passed along to the [navigate](Web-API-Navigation-navigate_event--be94c3783a.md) event, made available in [NavigateEvent.info](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/info).
        This can be any data type. You might, for example, wish to display newly-navigated content with a different animation depending on how it was navigated to (swipe left, swipe right, or go home).
        A string indicating which animation to use may be passed in as `info`.

### Return value

An object with the following properties:

- `committed`
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will fulfill when the visible URL has changed and a new [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) has been created.
- `finished`
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will fulfill when all promises returned by the `intercept()` handler are fulfilled. This is equivalent to the [NavigationTransition.finished](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition/finished) promise fulfilling, when the [navigatesuccess](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigatesuccess_event) event fires.

Either one of these promises rejects if the navigation has failed for some reason.

### Exceptions

- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `state` parameter had values included in it that are not structured-cloneable.

## Examples

### Using info and state

```js
async function handleReload() {
  await navigation.reload({
    info: { animation: "fade-in" },
    state: { infoPaneOpen: true },
  }).finished;

  // Update application state
  // …
}
```

Reload page and add a new state item:

```js
async function handleReload() {
  await navigation.reload({
    state: { ...navigation.currentEntry.getState(), newState: 3 },
  }).finished;

  // Update application state
  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/reload)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/reload)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
