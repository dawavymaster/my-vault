---
title: MDN — History
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/History
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d97464d0942a3f0a79f4c522a88511b45d61c105017d35e58dac3b0df0d40aaf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 485
---

# MDN — History

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [History: go() method](Web-API-History-go--8aaeee6304.md) · [History: pushState() method](Web-API-History-pushState--0aca46369f.md) · [History: replaceState() method](Web-API-History-replaceState--d480054be2.md) · [Working with the History API](Web-API-History_API-Working_with_the_History_API--25f06faa25.md) · [Window](Web-API-Window--0813be973f.md) · [Window: history property](Web-API-Window-history--58beab20da.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/History) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.History`

## Reference text

The **`History`** interface of the [History API](https://developer.mozilla.org/en-US/docs/Web/API/History%20API) allows manipulation of the browser _session history_, that is the pages visited in the tab or frame that the current page is loaded in.

There is only one instance of `history` (It is a _singleton_.) accessible via the global object [history](Web-API-Window-history--58beab20da.md).

> [!NOTE]
> This interface is only available on the main thread ([Window](Web-API-Window--0813be973f.md)). It cannot be accessed in [Worker](Web-API-Worker--631c914a06.md) or [Worklet](Web-API-Worklet--769d95ef3b.md) contexts.

## Instance properties

_The `History` interface doesn't inherit any property._

- [length](https://developer.mozilla.org/en-US/docs/Web/API/History/length) *[read-only]*
  - : Returns an `Integer` representing the number of elements in the session history, including the currently loaded page. For example, for a page loaded in a new tab this property returns `1`.
- [scrollRestoration](https://developer.mozilla.org/en-US/docs/Web/API/History/scrollRestoration)
  - : Allows web applications to explicitly set default scroll restoration behavior on history navigation. This property can be either `auto` or `manual`.
- [state](https://developer.mozilla.org/en-US/docs/Web/API/History/state) *[read-only]*
  - : Returns an `any` value representing the state at the top of the history stack. This is a way to look at the state without having to wait for a [popstate](Web-API-Window-popstate_event--bf56a5c094.md) event.

## Instance methods

_The `History`_ _interface doesn't inherit any methods._

- [back()](https://developer.mozilla.org/en-US/docs/Web/API/History/back)
  - : This asynchronous method goes to the previous page in session history, the same action as when the user clicks the browser's <kbd>Back</kbd> button. Equivalent to `history.go(-1)`.

    Calling this method to go back beyond the first page in the session history has no effect and doesn't raise an exception.

- [forward()](https://developer.mozilla.org/en-US/docs/Web/API/History/forward)
  - : This asynchronous method goes to the next page in session history, the same action as when the user clicks the browser's <kbd>Forward</kbd> button; this is equivalent to `history.go(1)`.

    Calling this method to go forward beyond the most recent page in the session history has no effect and doesn't raise an exception.

- [go()](Web-API-History-go--8aaeee6304.md)
  - : Asynchronously loads a page from the session history, identified by its relative location to the current page, for example `-1` for the previous page or `1` for the next page. If you specify an out-of-bounds value (for instance, specifying `-1` when there are no previously-visited pages in the session history), this method silently has no effect. Calling `go()` without parameters or a value of `0` reloads the current page.
- [pushState()](Web-API-History-pushState--0aca46369f.md)
  - : Pushes the given data onto the session history stack with the specified title (and, if provided, URL). The data is treated as opaque by the DOM; you may specify any JavaScript object that can be serialized. Note that all browsers but Safari currently ignore the _title_ parameter. For more information, see [Working with the History API](Web-API-History_API-Working_with_the_History_API--25f06faa25.md).
- [replaceState()](Web-API-History-replaceState--d480054be2.md)
  - : Updates the most recent entry on the history stack to have the specified data, title, and, if provided, URL. The data is treated as opaque by the DOM; you may specify any JavaScript object that can be serialized. Note that all browsers but Safari currently ignore the _title_ parameter. For more information, see [Working with the History API](Web-API-History_API-Working_with_the_History_API--25f06faa25.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History)

## See also

- [history](Web-API-Window-history--58beab20da.md) global object
