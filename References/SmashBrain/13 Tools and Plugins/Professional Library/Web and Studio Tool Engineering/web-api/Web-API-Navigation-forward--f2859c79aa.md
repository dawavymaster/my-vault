---
title: 'MDN — Navigation: forward() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigation/forward
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c72b88ccac414f1f4aaec3b78c18290fc13201c93a84e747674246cfa3fc0528
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — Navigation: forward() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [NavigateEvent: intercept() method](Web-API-NavigateEvent-intercept--40172daaf8.md) · [Navigation](Web-API-Navigation--f1ceed2eab.md) · [Navigation: navigate event](Web-API-Navigation-navigate_event--be94c3783a.md) · [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/forward) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/forward/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/forward/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigation.forward`

## Reference text

The **`forward()`** method of the
[Navigation](Web-API-Navigation--f1ceed2eab.md) interface navigates forwards by one entry in the navigation history.

## Syntax

```js-nolint
forward(options)
```

### Parameters

- `options` *[optional]*
  - : An options object containing the following properties:
    - `info` *[optional]*
      - : Developer-defined information to be passed along to the [navigate](Web-API-Navigation-navigate_event--be94c3783a.md) event, made available in [NavigateEvent.info](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/info). This can be any data type. You might, for example, wish to display newly-navigated content with a different animation depending on how it was navigated to (swipe left, swipe right, or go home). A string indicating which animation to use could be passed in as `info`.

### Return value

An object with the following properties:

- `committed`
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will fulfill when the visible URL has changed and a new [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) has been created.
- `finished`
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will fulfill when all promises returned by the [NavigateEvent.intercept()](Web-API-NavigateEvent-intercept--40172daaf8.md) handler are fulfilled. This is equivalent to the [NavigationTransition.finished](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition/finished) promise fulfilling, when the [navigatesuccess](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigatesuccess_event) event fires.

Either one of these promises rejects if the navigation has failed for some reason.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [Navigation.currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry)'s [NavigationHistoryEntry.index](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/index) value is -1 or [navigation.entries().length - 1](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/entries), i.e., either the current [Document](Web-API-Document--50ea3a2869.md) is not yet active, or the current history entry is the last one in the history, meaning that forwards navigation is not possible, or if the current [Document](Web-API-Document--50ea3a2869.md) is unloading.

## Examples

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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/forward)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/forward)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
