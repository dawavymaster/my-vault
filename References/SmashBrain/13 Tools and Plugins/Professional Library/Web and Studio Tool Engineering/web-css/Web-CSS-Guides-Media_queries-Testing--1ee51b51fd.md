---
title: MDN — Testing media queries programmatically
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Testing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00e3121c9fa17fcd28553eca555a842903ed8437f8356be7c9b95916bb5afbc0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 405
---

# MDN — Testing media queries programmatically

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) · [EventTarget: addEventListener() method](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) · [EventTarget: removeEventListener() method](../web-api/Web-API-EventTarget-removeEventListener--92c435a228.md) · [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md) · [Window: matchMedia() method](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) · [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Testing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/testing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/testing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `api.MediaQueryList`

## Reference text

The [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) provides features that can test the results of a [media query](https://developer.mozilla.org/en-US/docs/Glossary/media%20query) programmatically, via the [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md) interface and its methods and properties. Once you've created a `MediaQueryList` object, you can check the result of the [query](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) or receive notifications when the result changes.

## Creating a media query list

Before you can evaluate the results of a media query, you need to create the [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md) object representing the query. To do this, use the [window.matchMedia](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) method.

For example, to set up a query list that determines if the device is in landscape or portrait [orientation](Web-CSS-Reference-At-rules--media-orientation--ef8f98c5d3.md):

```js
const mediaQueryList = window.matchMedia("(orientation: portrait)");
```

## Checking the result of a query

Once you've created your media query list, you can check the result of the query by looking at the value of its [`matches`](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/matches) property:

```js
if (mediaQueryList.matches) {
  /* The viewport is currently in portrait orientation */
} else {
  /* The viewport is not currently in portrait orientation, therefore landscape */
}
```

## Receiving query notifications

If you need to be aware of changes to the evaluated result of the query on an ongoing basis, it's more efficient to register a [listener](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) than to poll the query's result. To do this, call the [addEventListener()](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) method on the [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md) object, with a callback function to invoke when the media query status changes (e.g., the media query test goes from `true` to `false`):

```js
// Create the query list.
const mediaQueryList = window.matchMedia("(orientation: portrait)");

// Define a callback function for the event listener.
function handleOrientationChange(mql) {
  // …
}

// Run the orientation change handler once.
handleOrientationChange(mediaQueryList);

// Add the callback function as a listener to the query list.
mediaQueryList.addEventListener("change", handleOrientationChange);
```

This code creates the orientation-testing media query list and adds an event listener to it. After defining the listener, we also call the listener directly. This makes our listener perform adjustments based on the current device orientation; otherwise, our code might assume the device is in portrait mode at startup, even if it's actually in landscape mode.

The `handleOrientationChange()` function would look at the result of the query and handle whatever we need to do on an orientation change:

```js
function handleOrientationChange(evt) {
  if (evt.matches) {
    /* The viewport is currently in portrait orientation */
  } else {
    /* The viewport is currently in landscape orientation */
  }
}
```

Above, we define the parameter as `evt` — an event object of type [MediaQueryListEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryListEvent) that also includes the [media](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryListEvent/media) and [matches](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryListEvent/matches) properties, so you can query these features of the `MediaQueryList` by directly accessing it, or accessing the event object.

## Ending query notifications

To stop receiving notifications about changes to the value of your media query, call [removeEventListener()](../web-api/Web-API-EventTarget-removeEventListener--92c435a228.md) on the `MediaQueryList`, passing it the name of the previously-defined callback function:

```js
mediaQueryList.removeEventListener("change", handleOrientationChange);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Testing)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Testing)

## See also

- [Media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
- [CSS object model](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) module
- [window.matchMedia()](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md)
- [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md)
- [MediaQueryListEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryListEvent)
