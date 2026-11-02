---
title: MDN — Background Fetch API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Background_Fetch_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 93fbdcee8aacf3718587a5424ee6b73f67a072fa3dff2ca97eeb2f759c0a13c9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 491
upstream_status:
- experimental
---

# MDN — Background Fetch API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) · [ServiceWorkerGlobalScope: backgroundfetchabort event](Web-API-ServiceWorkerGlobalScope-backgroundfetchabort_event--e6920e6138.md) · [ServiceWorkerGlobalScope: backgroundfetchclick event](Web-API-ServiceWorkerGlobalScope-backgroundfetchclick_event--22350d3be9.md) · [ServiceWorkerGlobalScope: backgroundfetchfail event](Web-API-ServiceWorkerGlobalScope-backgroundfetchfail_event--c4ef119b72.md) · [ServiceWorkerGlobalScope: backgroundfetchsuccess event](Web-API-ServiceWorkerGlobalScope-backgroundfetchsuccess_event--317e1312e4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Background_Fetch_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/background_fetch_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/background_fetch_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.BackgroundFetchManager', 'api.BackgroundFetchRegistration', 'api.BackgroundFetchRecord']`
- spec-urls: `https://wicg.github.io/background-fetch/`

## Reference text

[MDN DefaultAPISidebar — Background Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Background_Fetch_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Background_Fetch_API)*[worker availability: see upstream page]*

The **Background Fetch API** provides a method for managing downloads that may take a significant amount of time such as movies, audio files, and software.

## Concepts and Usage

When a web application requires the user to download large files, this often presents a problem in that the user needs to stay connected to the page for the download to complete. If they lose connectivity, close the tab or navigate away from the page the download stops.

The [Background Synchronization API](https://developer.mozilla.org/en-US/docs/Web/API/Background%20Synchronization%20API) provides a way for service workers to defer processing until a user is connected; however it can't be used for long-running tasks such as downloading a large file. Background Sync requires that the service worker stays alive until the fetch is completed, and to conserve battery life and to prevent unwanted tasks happening in the background the browser will at some point terminate the task.

The Background Fetch API solves this problem. It creates a way for a web developer to tell the browser to perform some fetches in the background, for example when the user clicks a button to download a video file. The browser then performs the fetches in a user-visible way, displaying progress to the user and giving them a method to cancel the download. Once the download is complete the browser then opens the service worker, at which point your application can do something with the response if required.

The Background Fetch API will enable the fetch to happen if the user starts the process while offline. Once they are connected it will begin. If the user goes off line, the process pauses until the user is on again.

## Interfaces

- [BackgroundFetchManager](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager) *[experimental]*
  - : A map where the keys are background fetch IDs and the values are [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) objects.
- [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) *[experimental]*
  - : Represents a Background Fetch.
- [BackgroundFetchRecord](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRecord) *[experimental]*
  - : Represents an individual fetch request and response.
- [BackgroundFetchEvent](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchEvent) *[experimental]*
  - : The event type for the [backgroundfetchabort](Web-API-ServiceWorkerGlobalScope-backgroundfetchabort_event--e6920e6138.md) and [backgroundfetchclick](Web-API-ServiceWorkerGlobalScope-backgroundfetchclick_event--22350d3be9.md) event
- [BackgroundFetchUpdateUIEvent](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent) *[experimental]*
  - : The event type for the [backgroundfetchsuccess](Web-API-ServiceWorkerGlobalScope-backgroundfetchsuccess_event--317e1312e4.md) and [backgroundfetchfail](Web-API-ServiceWorkerGlobalScope-backgroundfetchfail_event--c4ef119b72.md) event

### Extensions to other interfaces

- [ServiceWorkerRegistration.backgroundFetch](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/backgroundFetch) *[read-only]* *[experimental]*
  - : Returns a reference to a [BackgroundFetchManager](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager) object, which manages background fetch operations.
- [backgroundfetchabort](Web-API-ServiceWorkerGlobalScope-backgroundfetchabort_event--e6920e6138.md) event *[experimental]*
  - : Fired when a background fetch operation has been canceled by the user or the app.
- [backgroundfetchclick](Web-API-ServiceWorkerGlobalScope-backgroundfetchclick_event--22350d3be9.md) event *[experimental]*
  - : Fired when the user has clicked on the UI for a background fetch operation.
- [backgroundfetchfail](Web-API-ServiceWorkerGlobalScope-backgroundfetchfail_event--c4ef119b72.md) event *[experimental]*
  - : Fired when at least one of the requests in a background fetch operation has failed.
- [backgroundfetchsuccess](Web-API-ServiceWorkerGlobalScope-backgroundfetchsuccess_event--317e1312e4.md) event *[experimental]*
  - : Fired when all of the requests in a background fetch operation have succeeded.

## Examples

Before using Background Fetch, check for browser support.

```js
if (!("BackgroundFetchManager" in self)) {
  // Provide fallback downloading.
}
```

Using Background Fetch requires a registered service worker. Then call `backgroundFetch.fetch()` to perform a fetch. This
returns a promise that resolves with a [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md).

A background fetch may fetch a number of files. In our example the fetch requests an MP3 and a JPEG. This enables a package of files that the user sees as one item (for example a podcast and artwork) to be downloaded at once.

```js
navigator.serviceWorker.ready.then(async (swReg) => {
  const bgFetch = await swReg.backgroundFetch.fetch(
    "my-fetch",
    ["/ep-5.mp3", "ep-5-artwork.jpg"],
    {
      title: "Episode 5: Interesting things.",
      icons: [
        {
          sizes: "300x300",
          src: "/ep-5-icon.png",
          type: "image/png",
        },
      ],
      downloadTotal: 60 * 1024 * 1024,
    },
  );
});
```

You can find further code examples and a demo in [Introducing Background Fetch](https://developer.chrome.com/blog/background-fetch/).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Background_Fetch_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Background_Fetch_API)

## See also

- [Introducing Background Fetch](https://developer.chrome.com/blog/background-fetch/)
- [Background Fetch - HTTP 203](https://www.youtube.com/watch?v=cElAoxhQz6w)
