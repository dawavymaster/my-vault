---
title: 'MDN — FetchEvent: FetchEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/FetchEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5dbb399f83e9645a12a28809cb80ac4b7a469e359a1a6c7cfa417ce714f1e894
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — FetchEvent: FetchEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [Request](Web-API-Request--770242b0f7.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/FetchEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetchevent/fetchevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetchevent/fetchevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.FetchEvent.FetchEvent`

## Reference text

*[worker availability: see upstream page]*

The **`FetchEvent()`** constructor creates a new [FetchEvent](Web-API-FetchEvent--91be10df86.md) object.

## Syntax

```js-nolint
new FetchEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `fetch`.
- `options`
  - : An object that, _in addition of the properties defined in [ExtendableEvent()](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent/ExtendableEvent)_, can have the following properties:
    - `request`
      - : The [Request](Web-API-Request--770242b0f7.md) object that would have triggered the event handler.
    - `preloadResponse`
      - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which returns a previously-loaded response to the client.
    - `clientId` *[optional]*
      - : The [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client) that the current service worker is controlling. It defaults to `""`.
    - `isReload` *[deprecated]* *[optional]*
      - : A boolean value that signifies whether the page was reloaded or not when
        the event was dispatched. `true` if yes, and `false` if not.
        Typically, pressing the refresh button in a browser is a reload, while clicking a
        link and pressing the back button is not. If not present, it defaults to
        `false`.
    - `resultingClientId` *[optional]*
      - : A string containing the new `clientId` if the client changes as a result of the page load. It defaults to `""`
    - `handled`
      - : A _pending_ promise that will be fulfilled once the event has been handled.

### Return value

A new [FetchEvent](Web-API-FetchEvent--91be10df86.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/FetchEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/FetchEvent)

## See also

- [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
