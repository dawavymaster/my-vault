---
title: MDN — NavigationPreloadManager
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 57adb237b0b2c2d7ec606aa54a499e4143b9e466fe8ee4e48b1f9b4621d92da2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 854
---

# MDN — NavigationPreloadManager

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [FetchEvent: preloadResponse property](Web-API-FetchEvent-preloadResponse--8c151cce4f.md) · [FetchEvent: respondWith() method](Web-API-FetchEvent-respondWith--2b40a27dff.md) · [NavigationPreloadManager: setHeaderValue() method](Web-API-NavigationPreloadManager-setHeaderValue--429fbcb57e.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationpreloadmanager/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationpreloadmanager/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NavigationPreloadManager`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`NavigationPreloadManager`** interface of the [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) provides methods for managing the preloading of resources in parallel with service worker bootup.

If supported, an object of this type is returned by [ServiceWorkerRegistration.navigationPreload](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/navigationPreload).
The result of a preload fetch request is waited on using the promise returned by [FetchEvent.preloadResponse](Web-API-FetchEvent-preloadResponse--8c151cce4f.md).

## Instance methods

- [NavigationPreloadManager.enable()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/enable)
  - : Enables navigation preloading, returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).
- [NavigationPreloadManager.disable()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/disable)
  - : Disables navigation preloading, returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).
- [NavigationPreloadManager.setHeaderValue()](Web-API-NavigationPreloadManager-setHeaderValue--429fbcb57e.md)
  - : Sets the value of the [Service-Worker-Navigation-Preload](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md) HTTP header sent in preloading requests and returns an empty [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).
- [NavigationPreloadManager.getState()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/getState)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object with properties that indicate whether preloading is enabled, and what value will be sent in the [Service-Worker-Navigation-Preload](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md) HTTP header in preloading requests.

## Description

Service workers handle [fetch()](Web-API-Window-fetch--920006feb5.md) events on behalf of a site, for pages within a given scope.
When a user navigates to a page that uses a service worker, the browser boots up the worker (if it isn't already running), then sends it a fetch event and waits for the result.
On receiving an event, the worker returns the resource from a cache if it is present, or otherwise fetches the resource from the remote server (storing a copy for returning in future requests).

A service worker cannot process events from the browser until it has booted.
This is unavoidable, but usually doesn't have much impact.
Service workers are often already started (they remain active for some time after processing other requests).
Even if a service worker does have to boot, much of the time it may be returning values from a cache, which is very fast.
However, in those cases where a worker has to boot before it can start fetching a remote resource, then the delay can be significant.

The `NavigationPreloadManager` provides a mechanism to allow fetching of the resources to run in parallel with service worker boot, so that by the time the worker is able to handle the fetch request from the browser, the resource may already have been fully or partially downloaded.
This makes the case where the worker has to start up "no worse" than when the worker is already started, and in some cases better.

The preload manager sends the [Service-Worker-Navigation-Preload](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md) HTTP header with preload requests, allowing responses to be customized for preload requests.
This might be used, for example, to reduce the data sent to just part of the original page, or to customize the response based on the user's log-in state.

## Examples

The examples here are from [Speed up Service Worker with Navigation Preloads](https://web.dev/blog/navigation-preload) (developer.chrome.com).

### Feature detection and enabling navigation preloading

Below we enable navigation preloading in the service worker's `activate` event handler, after first using [ServiceWorkerRegistration.navigationPreload](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/navigationPreload) to determine if the feature is supported (this returns either the `NavigationPreloadManager` for the service worker or `undefined` if the feature is not supported).

```js
addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      if (self.registration.navigationPreload) {
        // Enable navigation preloads!
        await self.registration.navigationPreload.enable();
      }
    })(),
  );
});
```

### Using a preloaded response

The following code shows a service worker fetch event handler that uses a preloaded response ([FetchEvent.preloadResponse](Web-API-FetchEvent-preloadResponse--8c151cce4f.md)).

The `fetch` event handler calls [FetchEvent.respondWith()](Web-API-FetchEvent-respondWith--2b40a27dff.md) to pass a promise back to the controlled page.
This promise will resolve with the requested resource, which may be from the cache, a preloaded fetch request, or a new network request.

If there is a matching URL request in the [Cache](Web-API-Cache--8ee2b05d75.md) object, then the code returns a resolved promise for fetching the response from the cache.
If no match is found in the cache, the code returns the resolved preloaded response ([FetchEvent.preloadResponse](Web-API-FetchEvent-preloadResponse--8c151cce4f.md)).
If there is no matching cache entry or preloaded response, the code starts a new fetch operation from the network and returns the (unresolved) promise for that fetch operation.

```js
addEventListener("fetch", (event) => {
  event.respondWith(
    (async () => {
      // Respond from the cache if we can
      const cachedResponse = await caches.match(event.request);
      if (cachedResponse) return cachedResponse;

      // Else, use the preloaded response, if it's there
      const response = await event.preloadResponse;
      if (response) return response;

      // Else try the network.
      return fetch(event.request);
    })(),
  );
});
```

### Custom responses

The browser sends the HTTP header [Service-Worker-Navigation-Preload](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md) with preload requests, with a default directive value of `true`.
This allows servers to differentiate between normal and preload fetch requests, and to send different responses in each case if required.

> [!NOTE]
> If the response from preload and normal fetch operations can be different, then the server must set `Vary: Service-Worker-Navigation-Preload` to ensure that the different responses are cached.

The header value can be changed to any other string value using [NavigationPreloadManager.setHeaderValue()](Web-API-NavigationPreloadManager-setHeaderValue--429fbcb57e.md) in order to provide additional context for the prefetch operation.
For example, you might set the value to the ID of your most recently cached resource, so that the server won't return any resources unless they are actually needed.
Similarly, you could configure the returned information based on authentication status instead of using cookies.

The code below shows how to set the value of the header directive to some variable `newValue`.

```js
navigator.serviceWorker.ready
  .then((registration) =>
    registration.navigationPreload.setHeaderValue(newValue),
  )
  .then(() => {
    console.log("Done!");
  });
```

[Speed up Service Worker with Navigation Preloads > Custom responses for preloads](https://web.dev/blog/navigation-preload) provides a more complete example of a site where the response for an article web page is constructed from a cached header and footer, so that only the article content is returned for a prefetch.

### Getting the state

You can use [NavigationPreloadManager.getState()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/getState) to check whether navigation preloading is enabled and to determine what directive value is sent with the
[Service-Worker-Navigation-Preload](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md) HTTP header for preload requests.

The code below shows how to get the promise that resolves to a `state` object and log the result.

```js
navigator.serviceWorker.ready
  .then((registration) => registration.navigationPreload.getState())
  .then((state) => {
    console.log(state.enabled); // boolean
    console.log(state.headerValue); // string
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager)

## See also

- [Speed up Service Worker with Navigation Preloads](https://web.dev/blog/navigation-preload) (developer.chrome.com)
