---
title: MDN — History API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/History_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e70b83dc01fb9c60e34690c4612cd1bf8e7c59e1492d1df420dcc92a9e196d80
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
---

# MDN — History API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [History](Web-API-History--03b1b9a6f2.md) · [History: go() method](Web-API-History-go--8aaeee6304.md) · [PopStateEvent](Web-API-PopStateEvent--b4d657311d.md) · [Window](Web-API-Window--0813be973f.md) · [Window: history property](Web-API-Window-history--58beab20da.md) · [Window: popstate event](Web-API-Window-popstate_event--bf56a5c094.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/History_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.History`

## Reference text

[MDN DefaultAPISidebar — History API](https://developer.mozilla.org/en-US/docs/Web/API/History_API)

The **History API** provides access to the browser's session history (not to be confused with [WebExtensions history](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/history)) through the [history](Web-API-Window-history--58beab20da.md) global object. It exposes useful methods and properties that let you navigate back and forth through the user's history, and manipulate the contents of the history stack.

> [!NOTE]
> This API is only available on the main thread ([Window](Web-API-Window--0813be973f.md)). It cannot be accessed in [Worker](Web-API-Worker--631c914a06.md) or [Worklet](Web-API-Worklet--769d95ef3b.md) contexts.

## Concepts and usage

Moving backward and forward through the user's history is done using the [back()](https://developer.mozilla.org/en-US/docs/Web/API/History/back), [forward()](https://developer.mozilla.org/en-US/docs/Web/API/History/forward), and [go()](Web-API-History-go--8aaeee6304.md) methods.

### Moving forward and backward

To move backward through history:

```js
history.back();
```

This acts exactly as if the user clicked on the <kbd><strong>Back</strong></kbd> button in their browser toolbar.

Similarly, you can move forward (as if the user clicked the <kbd><strong>Forward</strong></kbd> button), like this:

```js
history.forward();
```

### Moving to a specific point in history

You can use the [go()](Web-API-History-go--8aaeee6304.md) method to load a specific page from session history, identified by its relative position to the current page. (The current page's relative position is `0`.)

To move back one page (the equivalent of calling [back()](https://developer.mozilla.org/en-US/docs/Web/API/History/back)):

```js
history.go(-1);
```

To move forward a page, just like calling [forward()](https://developer.mozilla.org/en-US/docs/Web/API/History/forward):

```js
history.go(1);
```

Similarly, you can move forward 2 pages by passing `2`, and so forth.

Another use for the `go()` method is to refresh the current page by either passing `0`, or by invoking it without an argument:

```js
// The following statements
// both have the effect of
// refreshing the page
history.go(0);
history.go();
```

You can determine the number of pages in the history stack by looking at the value of the `length` property:

```js
const numberOfEntries = history.length;
```

## Interfaces

- [History](Web-API-History--03b1b9a6f2.md)
  - : Allows manipulation of the browser _session history_ (that is, the pages visited in the tab or frame that the current page is loaded in).
- [PopStateEvent](Web-API-PopStateEvent--b4d657311d.md)
  - : The interface of the [popstate](Web-API-Window-popstate_event--bf56a5c094.md) event.

## Examples

The following example assigns a listener for the [popstate](Web-API-Window-popstate_event--bf56a5c094.md) event. It then illustrates some of the methods of the history object to add, replace, and move within the browser history for the current tab.

```js
window.addEventListener("popstate", (event) => {
  alert(
    `location: ${document.location}, state: ${JSON.stringify(event.state)}`,
  );
});

history.pushState({ page: 1 }, "title 1", "?page=1");
history.pushState({ page: 2 }, "title 2", "?page=2");
history.replaceState({ page: 3 }, "title 3", "?page=3");
history.back(); // alerts "location: http://example.com/example.html?page=1, state: {"page":1}"
history.back(); // alerts "location: http://example.com/example.html, state: null"
history.go(2); // alerts "location: http://example.com/example.html?page=3, state: {"page":3}"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History_API)

## See also

- [history](Web-API-Window-history--58beab20da.md) global object
- [popstate](Web-API-Window-popstate_event--bf56a5c094.md) event
