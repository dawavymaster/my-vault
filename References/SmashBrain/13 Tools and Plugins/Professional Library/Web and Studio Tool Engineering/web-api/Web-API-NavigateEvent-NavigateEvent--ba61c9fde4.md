---
title: 'MDN — NavigateEvent: NavigateEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/NavigateEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f7d0c08688ae5c9b58e41b56857c5a88b9cca54f06a250c5a3e5a063e2126603
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 333
---

# MDN — NavigateEvent: NavigateEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Element](Web-API-Element--269bf6482f.md) · [FormData](Web-API-FormData--8065b9d797.md) · [NavigateEvent](Web-API-NavigateEvent--8afe60cb88.md) · [Navigation: back() method](Web-API-Navigation-back--3c06ae1190.md) · [Navigation: navigate() method](Web-API-Navigation-navigate--dba3a7074a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/NavigateEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigateevent/navigateevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigateevent/navigateevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.NavigateEvent.NavigateEvent`

## Reference text

The **`NavigateEvent()`** constructor creates a new [NavigateEvent](Web-API-NavigateEvent--8afe60cb88.md) object instance.

## Syntax

```js-nolint
new NavigateEvent(type, init)
```

### Parameters

- `type`
  - : A string representing the type of event.
- `init`
  - : An object that, _in addition to the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, has the following properties:
    - `canIntercept` *[optional]*
      - : A boolean defining whether the navigation can be intercepted or not (e.g., you can't intercept a cross-origin navigation). Defaults to `false`.
    - `destination`
      - : A [NavigationDestination](https://developer.mozilla.org/en-US/docs/Web/API/NavigationDestination) object representing the location being navigated to.
    - `downloadRequest` *[optional]*
      - : The filename of the file requested for download, in the case of a download navigation (e.g., an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) or [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) element with a `download` attribute). Defaults to `null`.
    - `formData` *[optional]*
      - : The [FormData](Web-API-FormData--8065b9d797.md) object representing the submitted data in the case of a `POST` form submission. Defaults to `null`.
    - `hashChange` *[optional]*
      - : A boolean defining if the navigation is a fragment navigation (i.e., to a fragment identifier in the same document). Defaults to `false`.
    - `hasUAVisualTransition` *[optional]*
      - : A boolean defining whether the user agent has performed a visual transition for this navigation before dispatching this event. Defaults to `false`.
    - `info` *[optional]*
      - : The `info` data value passed by the initiating navigation operation (e.g., [Navigation.back()](Web-API-Navigation-back--3c06ae1190.md), or [Navigation.navigate()](Web-API-Navigation-navigate--dba3a7074a.md)).
    - `navigationType` *[optional]*
      - : The type of the navigation. Possible values — `push`, `reload`, `replace`, and `traverse`. Defaults to `push`.
    - `signal`
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md), which will become aborted if the navigation is canceled (e.g., by the user pressing the browser's "Stop" button, or another navigation starting and thus canceling the ongoing one).
    - `sourceElement` *[optional]*
      - : An [Element](Web-API-Element--269bf6482f.md) object representing the initiating element in cases where the navigation was initiated by an element, or `null` if the navigation was not initiated by an element. Defaults to `null`.
    - `userInitiated` *[optional]*
      - : A boolean defining whether the navigation was initiated by the user (e.g., by clicking a link, submitting a form, or pressing the browser's "Back"/"Forward" buttons). Defaults to `false`.

### Return value

A new [NavigateEvent](Web-API-NavigateEvent--8afe60cb88.md) object.

## Examples

A developer would not use this constructor manually. A new `NavigateEvent` object is constructed when a handler is invoked as a result of the [navigate](Web-API-Navigation-navigate_event--be94c3783a.md) event firing.

```js
navigation.addEventListener("navigate", (event) => {
  // Exit early if this navigation shouldn't be intercepted,
  // e.g. if the navigation is cross-origin, or a download request
  if (shouldNotIntercept(event)) {
    return;
  }

  const url = new URL(event.destination.url);

  if (url.pathname.startsWith("/articles/")) {
    event.intercept({
      async handler() {
        // The URL has already changed, so show a placeholder while
        // fetching the new content, such as a spinner or loading page
        renderArticlePagePlaceholder();

        // Fetch the new content and display when ready
        const articleContent = await getArticleContent(url.pathname);
        renderArticlePage(articleContent);
      },
    });
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/NavigateEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/NavigateEvent)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
