---
title: 'MDN — ServiceWorker: state property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/state
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bbe464393e614ad2adebf76c42a89929bfe1fd02f43a5fb591f1508ad3d295be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — ServiceWorker: state property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ExtendableEvent: waitUntil() method](Web-API-ExtendableEvent-waitUntil--a90188e257.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/state) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworker/state/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworker/state/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ServiceWorker.state`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`state`** read-only property of the
[ServiceWorker](Web-API-ServiceWorker--f41532192a.md) interface returns a string representing the current state
of the service worker. It can be one of the following values: `parsed`, `installing`,
`installed`, `activating`, `activated`, or
`redundant`.

## Value

A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) that can take one of the following values:

- `"parsed"`
  - : The initial state of a service worker after it is downloaded and confirmed to be runnable.
    A service worker is never updated to this state, so this will never be the value of the [statechange](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/statechange_event) event.
- `"installing"`
  - : The service worker in this state is considered an installing worker. During this state, [ExtendableEvent.waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) can be called inside the `install` event handler to extend the life of the installing worker until the passed promise resolves successfully. This is primarily used to ensure that the service worker is not active until all of the core caches are populated.
- `"installed"`
  - : The service worker in this state is considered a waiting worker.
- `"activating"`
  - : The service worker in this state is considered an active worker. During this state, [ExtendableEvent.waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) can be called inside the `onactivate` event handler to extend the life of the active worker until the passed promise resolves successfully. No functional events are dispatched until the state becomes activated.
- `"activated"`
  - : The service worker in this state is considered an active worker ready to handle functional events.
- `"redundant"`
  - : A new service worker is replacing the current service worker, or the current service worker is being discarded due to an install failure.

## Examples

This code snippet is from the [service worker registration-events sample](https://github.com/GoogleChrome/samples/blob/gh-pages/service-worker/registration-events/index.html) ([live demo](https://googlechrome.github.io/samples/service-worker/registration-events/)). The code listens for any change in the `ServiceWorker.state`
and returns its value.

```js
let serviceWorker;
if (registration.installing) {
  serviceWorker = registration.installing;
  document.querySelector("#kind").textContent = "installing";
} else if (registration.waiting) {
  serviceWorker = registration.waiting;
  document.querySelector("#kind").textContent = "waiting";
} else if (registration.active) {
  serviceWorker = registration.active;
  document.querySelector("#kind").textContent = "active";
}

if (serviceWorker) {
  logState(serviceWorker.state);
  serviceWorker.addEventListener("statechange", (e) => {
    logState(e.target.state);
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/state)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/state)
