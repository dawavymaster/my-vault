---
title: 'MDN — Navigation: updateCurrentEntry() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigation/updateCurrentEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 872d17631beda17720794ce1266882d951a5bfeae275f6b97ae77361e0afff6a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
---

# MDN — Navigation: updateCurrentEntry() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Navigation](Web-API-Navigation--f1ceed2eab.md) · [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [`<details>` HTML details disclosure element](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/updateCurrentEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/updatecurrententry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/updatecurrententry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigation.updateCurrentEntry`

## Reference text

The **`updateCurrentEntry()`** method of the [Navigation](Web-API-Navigation--f1ceed2eab.md) interface updates the `state` of the [currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry); used in cases where the state change will be independent of a navigation or reload.

## Syntax

```js-nolint
updateCurrentEntry(options)
```

### Parameters

- `options`
  - : An options object containing the following properties:
    - `state`
      - : Developer-defined information to be stored in the associated [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) once the navigation is complete, retrievable via [getState()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/getState). This can be any data type. You might, for example, wish to store a page visit count for analytics purposes, or store UI state details so the view can be shown exactly as the user last left it. Any data stored in `state` must be [structured-cloneable](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).

### Return value

None (`undefined`).

### Exceptions

- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `state` parameter had values included in it that are not structured-cloneable.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [Navigation.currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) is `null`, i.e., there is no current history entry. This could occur for example if the current page is `about:blank`.

## Examples

You could use something like the following to update the open/closed state of a [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) element so that the state can be restored when reloading the page or navigating back from somewhere else.

```js
detailsElem.addEventListener("toggle", () => {
  navigation.updateCurrentEntry({ state: { detailOpen: detailsElem.open } });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/updateCurrentEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/updateCurrentEntry)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
