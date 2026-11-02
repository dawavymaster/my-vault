---
title: 'MDN — NavigationPrecommitController: redirect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController/redirect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bcd45344d70e048000b320fbfb8f6defbd73fde8be934b5160f8861b8137eac3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 324
---

# MDN — NavigationPrecommitController: redirect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [NavigateEvent](Web-API-NavigateEvent--8afe60cb88.md) · [Navigation: navigate() method](Web-API-Navigation-navigate--dba3a7074a.md) · [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) · [NavigationPrecommitController](Web-API-NavigationPrecommitController--e491f1004c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController/redirect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationprecommitcontroller/redirect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationprecommitcontroller/redirect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.NavigationPrecommitController.redirect`

## Reference text

The **`redirect()`** method of the
[NavigationPrecommitController](Web-API-NavigationPrecommitController--e491f1004c.md) interface redirects the browser to a specified URL and specifies history behavior and any desired state information.

## Syntax

```js-nolint
redirect(url, options)
```

### Parameters

- `url`
  - : The URL to redirect to.
- `options` *[optional]*
  - : An options object, the properties of which can include:
    - `state` *[optional]*
      - : Contains any state information you want to pass along with the navigation; for example, for logging or tracking purposes. This can be represented by any value type. The state for the navigation can subsequently be retrieved via the [NavigationHistoryEntry.getState()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/getState) method of the resulting history entry.
    - `history` *[optional]*
      - : An enumerated value that specifies how this redirect should be added to the navigation history. It can take one of the following values:
        - `auto`
          - : The default value, which lets the browser decide how to handle it:
            - If the original navigation occurred as a result of a [Navigation.navigate()](Web-API-Navigation-navigate--dba3a7074a.md) call, the value will be whatever was specified in the `navigate()` call's [`history`](Web-API-Navigation-navigate--dba3a7074a.md) option.
            - Otherwise, the value used is usually `push`, but it will become `replace` if the redirect points to the same URL as the pre-navigation URL.
        - `push`
          - : Adds a new [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) to the navigation history, and clears any available forward navigation (that is, if the user previously navigated to other locations, then used the back button to return through the history before initiating the navigation that caused the redirect).
        - `replace`
          - : Replaces the [Navigation.currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) with the resulting new `NavigationHistoryEntry`.

> [!NOTE]
> The `redirect()` method can convert the history behavior between `auto`, `push`, and `replace`, but it cannot turn a `traverse` navigation into a `push`/`replace` navigation and vice versa.

### Return value

None (`undefined`).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The originating [NavigateEvent](Web-API-NavigateEvent--8afe60cb88.md) was not intercepted.
    - The [NavigateEvent.navigationType](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/navigationType) is not `push` or `replace`.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified `url` is invalid.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the current document is unable to have its URL rewritten to the provided redirect `url`.

## Examples

See the main [NavigationPrecommitController](Web-API-NavigationPrecommitController--e491f1004c.md) page for an example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController/redirect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController/redirect)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
