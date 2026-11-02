---
title: MDN — Service Worker API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 23e1ceade068931eeab937c8af58b615fc7130f6bffa9bf076ddbc7643c02228
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1655
---

# MDN — Service Worker API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [CacheStorage](Web-API-CacheStorage--e131246ef0.md) · [Clients: claim() method](Web-API-Clients-claim--246629ce75.md) · [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) · [ExtendableEvent: waitUntil() method](Web-API-ExtendableEvent-waitUntil--a90188e257.md) · [ExtendableMessageEvent](Web-API-ExtendableMessageEvent--eb6783cf72.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/service_worker_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/service_worker_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://w3c.github.io/ServiceWorker/`

## Reference text

[MDN DefaultAPISidebar — Service Workers API](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API)*[worker availability: see upstream page]*

Service workers essentially act as proxy servers that sit between web applications, the browser, and the network (when available). They are intended, among other things, to enable the creation of effective offline experiences, intercept network requests, and take appropriate action based on whether the network is available, and update assets residing on the server. They will also allow access to push notifications and background sync APIs.

> [!NOTE]
> Service workers are a type of web worker. See [Web workers](Web-API-Web_Workers_API--375311b38e.md) for general information about worker types and use cases.

## Service worker concepts and usage

A service worker is an event-driven [worker](Web-API-Worker--631c914a06.md) registered against an origin and a path. It takes the form of a JavaScript file that can control the web page/site that it is associated with, intercepting and modifying navigation and resource requests, and caching resources in a very granular fashion to give you complete control over how your app behaves in certain situations (the most obvious one being when the network is not available).

Service workers run in a worker context: they therefore have no DOM access and run on a different thread to the main JavaScript that powers your app. They are non-blocking and designed to be fully asynchronous. As a consequence, APIs such as synchronous [XHR](Web-API-XMLHttpRequest--5aa22a9d3f.md) and [Web Storage](Web-API-Web_Storage_API--76be8558d5.md) can't be used inside a service worker.

Service workers can't import JavaScript modules dynamically, and [`import()`](../web-javascript/Web-JavaScript-Reference-Operators-import--300ba3cd57.md) will throw an error if it is called in a service worker global scope. Static imports using the [`import`](../web-javascript/Web-JavaScript-Reference-Statements-import--c86a159b3c.md) statement are allowed.

Service workers are only available in [secure contexts](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md): this means that their document is served over HTTPS, although browsers also treat `http://localhost` as a secure context, to facilitate local development. HTTP connections are susceptible to malicious code injection by [manipulator in the middle (MITM)](../web-security/Web-Security-Attacks-MITM--27dd614a85.md) attacks, and such attacks could be worse if allowed access to these powerful APIs.

> [!NOTE]
> On Firefox, for testing you can run service workers over HTTP (insecurely); simply check the **Enable Service Workers over HTTP (when toolbox is open)** option in the Firefox DevTools options/gear menu.

> [!NOTE]
> Unlike previous attempts in this area such as [AppCache](https://alistapart.com/article/application-cache-is-a-douchebag/), service workers don't make assumptions about what you are trying to do, but then break when those assumptions are not exactly right. Instead, service workers give you much more granular control.

> [!NOTE]
> Service workers make heavy use of [promises](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), as generally they will wait for responses to come through, after which they will respond with a success or failure action. The promises architecture is ideal for this.

### Registration

A service worker is first registered using the [ServiceWorkerContainer.register()](Web-API-ServiceWorkerContainer-register--621eccdc62.md) method. If successful, your service worker will be downloaded to the client and attempt installation/activation (see below) for URLs accessed by the user inside the whole origin, or a subset specified by you.

### Download, install and activate

At this point, your service worker will observe the following lifecycle:

1. Download
2. Install
3. Activate

The service worker is immediately downloaded when a user first accesses a service worker–controlled site/page.

After that, it is updated when:

- A navigation to an in-scope page occurs.
- An event is fired on the service worker and it hasn't been downloaded in the last 24 hours.

Installation is attempted when the downloaded file is found to be new — either different to an existing service worker (byte-wise compared), or the first service worker encountered for this page/site.

If this is the first time a service worker has been made available, installation is attempted, then after a successful installation, it is activated.

If there is an existing service worker available, the new version is installed in the background, but not yet activated — at this point it is called the _worker in waiting_. It is only activated when there are no longer any pages loaded that are still using the old service worker. As soon as there are no more pages to be loaded, the new service worker activates (becoming the _active worker_). Activation can happen sooner using [ServiceWorkerGlobalScope.skipWaiting()](Web-API-ServiceWorkerGlobalScope-skipWaiting--7f0af45a32.md) and existing pages can be claimed by the active worker using [Clients.claim()](Web-API-Clients-claim--246629ce75.md).

You can listen for the [install](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event) event; a standard action is to prepare your service worker for usage when this fires, for example by creating a cache using the built-in storage API, and placing assets inside it that you'll want for running your app offline.

There is also an [activate](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/activate_event) event. The point where this event fires is generally a good time to clean up old caches and other things associated with the previous version of your service worker.

Your service worker can respond to requests using the [FetchEvent](Web-API-FetchEvent--91be10df86.md) event. You can modify the response to these requests in any way you want, using the [FetchEvent.respondWith()](Web-API-FetchEvent-respondWith--2b40a27dff.md) method.

> [!NOTE]
> Because `install`/`activate` events could take a while to complete, the service worker spec provides a [waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) method. Once it is called on `install` or `activate` events with a promise, functional events such as `fetch` and `push` will wait until the promise is successfully resolved.

For a complete tutorial to show how to build up your first basic example, read [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md).

### Using static routing to control how resources are fetched

Service workers can incur an unnecessary performance cost — when a page is loaded for the first time in a while, the browser has to wait for the service worker to start up and run to know what content to load and whether it should come from a cache or the network.

If you already know ahead of time where certain content should be fetched from, you can bypass the service worker altogether and fetch resources immediately. The [InstallEvent.addRoutes()](Web-API-InstallEvent-addRoutes--8a9dba4d50.md) method can be used to implement this use case and more.

## Other use case ideas

Service workers are also intended to be used for such things as:

- Background data synchronization.
- Responding to resource requests from other origins.
- Receiving centralized updates to expensive-to-calculate data such as geolocation or gyroscope, so multiple pages can make use of one set of data.
- Client-side compiling and dependency management of CoffeeScript, less, CJS/AMD modules, etc. for development purposes.
- Hooks for background services.
- Custom templating based on certain URL patterns.
- Performance enhancements, for example, pre-fetching resources that the user is likely to need soon, such as the next few pictures in a photo album.
- API mocking.

In the future, service workers will be able to do several other useful things for the web platform that will bring it closer to native app viability. Interestingly, other specifications can and will start to make use of the service worker context, for example:

- [Background synchronization](https://github.com/WICG/background-sync): Start up a service worker even when no users are at the site, so caches can be updated, etc.
- [Reacting to push messages](Web-API-Push_API--6c4c9c2f0d.md): Start up a service worker to send users a message to tell them new content is available.
- Reacting to a particular time & date.
- Entering a geo-fence.

## Interfaces

- [Cache](Web-API-Cache--8ee2b05d75.md)
  - : Represents the storage for [Request](Web-API-Request--770242b0f7.md) / [Response](Web-API-Response--3be930f95e.md) object pairs that are cached as part of the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) life cycle.
- [CacheStorage](Web-API-CacheStorage--e131246ef0.md)
  - : Represents the storage for [Cache](Web-API-Cache--8ee2b05d75.md) objects. It provides a master directory of all the named caches that a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) can access, and maintains a mapping of string names to corresponding [Cache](Web-API-Cache--8ee2b05d75.md) objects.
- [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client)
  - : Represents the scope of a service worker client. A service worker client is either a document in a browser context or a [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md), which is controlled by an active worker.
- [Clients](https://developer.mozilla.org/en-US/docs/Web/API/Clients)
  - : Represents a container for a list of [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client) objects; the main way to access the active service worker clients at the current origin.
- [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)
  - : Extends the lifetime of the `install` and `activate` events dispatched on the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md), as part of the service worker lifecycle. This ensures that any functional events (like [FetchEvent](Web-API-FetchEvent--91be10df86.md)) are not dispatched to the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md), until it upgrades database schemas, and deletes outdated cache entries, etc.
- [ExtendableMessageEvent](Web-API-ExtendableMessageEvent--eb6783cf72.md)
  - : The event object of a [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/message_event) event fired on a service worker (when a channel message is received on the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) from another context) — extends the lifetime of such events.
- [FetchEvent](Web-API-FetchEvent--91be10df86.md)
  - : The parameter passed into the [onfetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) handler, `FetchEvent` represents a fetch action that is dispatched on the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) of a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md). It contains information about the request and resulting response, and provides the [FetchEvent.respondWith()](Web-API-FetchEvent-respondWith--2b40a27dff.md) method, which allows us to provide an arbitrary response back to the controlled page.
- [InstallEvent](Web-API-InstallEvent--d24f1898a1.md)
  - : The parameter passed into an [install](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event) event handler function, the `InstallEvent` interface represents an install action that is dispatched on the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) of a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md). As a child of [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md), it ensures that functional events such as [FetchEvent](Web-API-FetchEvent--91be10df86.md) are not dispatched during installation.
- [NavigationPreloadManager](Web-API-NavigationPreloadManager--4ffc939b95.md)
  - : Provides methods for managing the preloading of resources with a service worker.
- [ServiceWorker](Web-API-ServiceWorker--f41532192a.md)
  - : Represents a service worker. Multiple browsing contexts (e.g., pages, workers, etc.) can be associated with the same `ServiceWorker` object.
- [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md)
  - : Provides an object representing the service worker as an overall unit in the network ecosystem, including facilities to register, unregister, and update service workers, and access the state of service workers and their registrations.
- [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md)
  - : Represents the global execution context of a service worker.
- [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md)
  - : Represents a service worker registration.
- [WindowClient](Web-API-WindowClient--51b69e8d52.md)
  - : Represents the scope of a service worker client that is a document in a browser context, controlled by an active worker. This is a special type of [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client) object, with some additional methods and properties available.

### Extensions to other interfaces

- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) and [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches)
  - : Returns the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) object associated with the current context.
- [Navigator.serviceWorker](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/serviceWorker) and [WorkerNavigator.serviceWorker](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/serviceWorker)
  - : Returns a [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) object, which provides access to registration, removal, upgrade, and communication with the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) objects for the [associated document](https://html.spec.whatwg.org/multipage/browsers.html#concept-document-window).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service Worker Lifecycle](https://web.dev/articles/service-worker-lifecycle)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Local network access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md)
- Web APIs that are related to the Service Worker API:
  - [Background Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Background%20Fetch%20API)
  - [Background Synchronization API](https://developer.mozilla.org/en-US/docs/Web/API/Background%20Synchronization%20API)
  - [Content Index API](https://developer.mozilla.org/en-US/docs/Web/API/Content%20Index%20API)
  - [Cookie Store API](https://developer.mozilla.org/en-US/docs/Web/API/Cookie%20Store%20API)
  - [Notifications API](https://developer.mozilla.org/en-US/docs/Web/API/Notifications%20API)
  - [Web-based Payment Handler API](https://developer.mozilla.org/en-US/docs/Web/API/Web-based%20Payment%20Handler%20API)
  - [Push API](https://developer.mozilla.org/en-US/docs/Web/API/Push%20API)
  - [Web Periodic Background Synchronization API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Periodic%20Background%20Synchronization%20API)
