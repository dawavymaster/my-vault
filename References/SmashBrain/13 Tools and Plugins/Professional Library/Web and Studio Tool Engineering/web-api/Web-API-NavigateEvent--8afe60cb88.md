---
title: MDN — NavigateEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c86b87f54fb8319b54d6fc8268d154cec165dc2f6f9e87ba1f9d3f98e17ea510
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 534
---

# MDN — NavigateEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Element](Web-API-Element--269bf6482f.md) · [Event](Web-API-Event--dafe6b375e.md) · [FormData](Web-API-FormData--8065b9d797.md) · [History: go() method](Web-API-History-go--8aaeee6304.md) · [History: pushState() method](Web-API-History-pushState--0aca46369f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigateevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigateevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NavigateEvent`

## Reference text

The **`NavigateEvent`** interface of the [Navigation API](https://developer.mozilla.org/en-US/docs/Web/API/Navigation%20API) is the event object for the [navigate](Web-API-Navigation-navigate_event--be94c3783a.md) event, which fires when [any type of navigation](https://github.com/WICG/navigation-api#appendix-types-of-navigations) is initiated (this includes usage of [History API](https://developer.mozilla.org/en-US/docs/Web/API/History%20API) features like [History.go()](Web-API-History-go--8aaeee6304.md)). `NavigateEvent` provides access to information about that navigation, and allows developers to intercept and control the navigation handling.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent)

## Constructor

- [NavigateEvent()](Web-API-NavigateEvent-NavigateEvent--ba61c9fde4.md)
  - : Creates a new `NavigateEvent` object instance.

## Instance properties

_Inherits properties from its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [canIntercept](Web-API-NavigateEvent-canIntercept--01b0c32442.md) *[read-only]*
  - : Returns `true` if the navigation can be intercepted, or `false` otherwise (e.g., you can't intercept a cross-origin navigation).
- [destination](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/destination) *[read-only]*
  - : Returns a [NavigationDestination](https://developer.mozilla.org/en-US/docs/Web/API/NavigationDestination) object representing the destination being navigated to.
- [downloadRequest](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/downloadRequest) *[read-only]*
  - : Returns the filename of the file requested for download, in the case of a download navigation (e.g., an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) or [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) element with a `download` attribute), or `null` otherwise.
- [formData](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/formData) *[read-only]*
  - : Returns the [FormData](Web-API-FormData--8065b9d797.md) object representing the submitted data in the case of a `POST` form submission, or `null` otherwise.
- [hashChange](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/hashChange) *[read-only]*
  - : Returns `true` if the navigation is a fragment navigation (i.e., to a fragment identifier in the same document), or `false` otherwise.
- [hasUAVisualTransition](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/hasUAVisualTransition) *[read-only]*
  - : Returns `true` if the user agent performed a visual transition for this navigation before dispatching this event, or `false` otherwise.
- [info](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/info) *[read-only]*
  - : Returns the `info` data value passed by the initiating navigation operation (e.g., [Navigation.back()](Web-API-Navigation-back--3c06ae1190.md), or [Navigation.navigate()](Web-API-Navigation-navigate--dba3a7074a.md)), or `undefined` if no `info` data was passed.
- [navigationType](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/navigationType) *[read-only]*
  - : Returns the type of the navigation — `push`, `reload`, `replace`, or `traverse`.
- [signal](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/signal) *[read-only]*
  - : Returns an [AbortSignal](Web-API-AbortSignal--c81bb27051.md), which will become aborted if the navigation is canceled (e.g., by the user pressing the browser's "Stop" button, or another navigation starting and thus canceling the ongoing one).
- [sourceElement](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/sourceElement) *[read-only]*
  - : When the navigation was initiated by an element (for example clicking a link), returns an [Element](Web-API-Element--269bf6482f.md) object representing the initiating element.
- [userInitiated](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/userInitiated) *[read-only]*
  - : Returns `true` if the navigation was initiated by the user (e.g., by clicking a link, submitting a form, or pressing the browser's "Back"/"Forward" buttons), or `false` otherwise.

## Instance methods

_Inherits methods from its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [intercept()](Web-API-NavigateEvent-intercept--40172daaf8.md)
  - : Intercepts this navigation, turning it into a same-document navigation to the [destination](https://developer.mozilla.org/en-US/docs/Web/API/NavigationDestination/url) URL. It can accept handler functions that define what the navigation handling behavior should be, plus `focusReset` and `scroll` options to enable or disable the browser's default focus and scrolling behavior as desired.
- [scroll()](Web-API-NavigateEvent-scroll--56c1a118de.md)
  - : Can be called to manually trigger the browser-driven scrolling behavior that occurs in response to the navigation, if you want it to happen before the navigation handling has completed.

## Examples

### Handling a navigation using `intercept()`

```js
navigation.addEventListener("navigate", (event) => {
  // Exit early if this navigation shouldn't be intercepted,
  // e.g. if the navigation is cross-origin, or a download request
  if (shouldNotIntercept(event)) return;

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

> [!NOTE]
> Before the Navigation API was available, to do something similar you'd have to listen for all click events on links, run `e.preventDefault()`, perform the appropriate [History.pushState()](Web-API-History-pushState--0aca46369f.md) call, then set up the page view based on the new URL. And this wouldn't handle all navigations — only user-initiated link clicks.

### Handling scrolling using `scroll()`

In this example of intercepting a navigation, the `handler()` function starts by fetching and rendering some article content, but then fetches and renders some secondary content afterwards. It makes sense to scroll the page to the main article content as soon as it is available so the user can interact with it, rather than waiting until the secondary content is also rendered. To achieve this, we have added a [scroll()](Web-API-NavigateEvent-scroll--56c1a118de.md) call between the two.

```js
navigation.addEventListener("navigate", (event) => {
  if (shouldNotIntercept(event)) return;
  const url = new URL(event.destination.url);

  if (url.pathname.startsWith("/articles/")) {
    event.intercept({
      async handler() {
        const articleContent = await getArticleContent(url.pathname);
        renderArticlePage(articleContent);

        event.scroll();

        const secondaryContent = await getSecondaryContent(url.pathname);
        addSecondaryContent(secondaryContent);
      },
    });
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
- [Navigation API live demo](https://mdn.github.io/dom-examples/navigation-api/) ([view demo source](https://github.com/mdn/dom-examples/tree/main/navigation-api))
