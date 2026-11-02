---
title: 'MDN — NavigationPrecommitController: addHandler() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController/addHandler
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8bb67d76ab1dde7b87c368255ae39652bc684efd9f59045782b142c8881a718b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — NavigationPrecommitController: addHandler() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [NavigateEvent](Web-API-NavigateEvent--8afe60cb88.md) · [NavigateEvent: intercept() method](Web-API-NavigateEvent-intercept--40172daaf8.md) · [NavigationPrecommitController](Web-API-NavigationPrecommitController--e491f1004c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController/addHandler) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationprecommitcontroller/addhandler/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationprecommitcontroller/addhandler/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.NavigationPrecommitController.addHandler`

## Reference text

The **`addHandler()`** method of the [NavigationPrecommitController](Web-API-NavigationPrecommitController--e491f1004c.md) interface allows you to dynamically add a handler callback function in precommit code, which will then be run after the navigation has committed.

This is useful when the navigation workflow depends on information that is not know until precommit code has started running.
If the precommit and (post-commit) handler are independent, the handler can be specified in the in the [`options.handler`](Web-API-NavigateEvent-intercept--40172daaf8.md) argument passed to [NavigateEvent.intercept()](Web-API-NavigateEvent-intercept--40172daaf8.md).

## Syntax

```js-nolint
addHandler(handler);
```

### Parameters

- `handler`
  - : A callback function that defines the post-commit navigation handling behavior should be; it returns a promise.

    The handler callback is invoked as though it was passed to the `NavigateEvent.intercept()` method, and will run after the [currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) property has been updated.

### Return value

None (`undefined`).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The originating [NavigateEvent](Web-API-NavigateEvent--8afe60cb88.md) was not intercepted or has been canceled.
    - The [Document](Web-API-Document--50ea3a2869.md) is not fully active.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the event [isTrusted](https://developer.mozilla.org/en-US/docs/Web/API/Event/isTrusted) attribute is `false`.

## Examples

For more examples see [NavigationPrecommitController](Web-API-NavigationPrecommitController--e491f1004c.md).

### Basic usage

This example shows a `precommitHandler` implementation that fetches data for a page and uses `addHandler()` to add different handlers based on the page type (the implementations of the `fetchConfig`, `setupVideoPlayer()` and `setupArticleView()` are not given).

```js
navigation.addEventListener("navigate", (event) => {
  event.intercept({
    async precommitHandler(controller) {
      const pageData = await fetchConfig();
      if (pageData.type === "video") {
        controller.addHandler(() => setupVideoPlayer());
      } else {
        controller.addHandler(() => setupArticleView());
      }
    },
  });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController/addHandler)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController/addHandler)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
