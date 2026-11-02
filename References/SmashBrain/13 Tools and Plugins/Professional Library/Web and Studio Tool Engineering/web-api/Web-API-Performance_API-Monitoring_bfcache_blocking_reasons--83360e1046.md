---
title: MDN — Monitoring bfcache blocking reasons
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Monitoring_bfcache_blocking_reasons
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98c8a02195ce32e55563b33baf3774ab3243bcd20979c63b86d7fc4566d5a924
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2003
upstream_status:
- experimental
---

# MDN — Monitoring bfcache blocking reasons

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [BackgroundFetchManager: fetch() method](Web-API-BackgroundFetchManager-fetch--6f5f845b24.md) · [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) · [HID: requestDevice() method](Web-API-HID-requestDevice--535ed629a9.md) · [IDBVersionChangeEvent](Web-API-IDBVersionChangeEvent--b4519f9001.md) · [IdleDetector](Web-API-IdleDetector--4526cdd6e5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Monitoring_bfcache_blocking_reasons) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/monitoring_bfcache_blocking_reasons/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/monitoring_bfcache_blocking_reasons/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `api.PerformanceNavigationTiming.notRestoredReasons`

## Reference text

[MDN DefaultAPISidebar — Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Monitoring_bfcache_blocking_reasons)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Monitoring_bfcache_blocking_reasons)

The [PerformanceNavigationTiming.notRestoredReasons](Web-API-PerformanceNavigationTiming-notRestoredReasons--5aab0fb961.md) property reports information on why the current document was blocked from using the [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) on navigation. Developers can use this information to identify pages that need updates to make them bfcache-compatible, thereby improving site performance.

## Back/forward cache (bfcache)

Modern browsers provide an optimization feature for history navigation called the back/forward cache ([bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)). This enables an instant loading experience when users go back to a page they have already visited. Pages can be blocked from entering the bfcache or get evicted while in the bfcache for different reasons, some required by a specification and some specific to browser implementations.

To enable monitoring bfcache blocking reasons, the [`PerformanceNavigationTiming`](Web-API-PerformanceNavigationTiming--8894a90058.md) class includes a `notRestoredReasons` property. This returns a [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) object containing related information on the top-level frame and all [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s present in the document:

- Reasons why bfcache usage was blocked.
- Details such as frame `id` and `name`, to help identify `<iframe>`s in the HTML.

> [!NOTE]
> Historically, the deprecated [PerformanceNavigation.type](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigation/type) property was used to monitor the bfcache, with developers testing for a `type` of `"TYPE_BACK_FORWARD"` to get an indication of the bfcache hit rate. This however did not provide any reasons for bfcache blocking, or any other data. The `notRestoredReasons` property should be used to monitor bfcache blocking, going forward.

## Logging bfcache blocking reasons

Ongoing bfcache blocking data can be obtained using a [`PerformanceObserver`](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver), like this:

```js
const observer = new PerformanceObserver((list) => {
  let perfEntries = list.getEntries();
  perfEntries.forEach((navEntry) => {
    console.log(navEntry.notRestoredReasons);
  });
});

observer.observe({ type: "navigation", buffered: true });
```

Alternatively, you can obtain historical bfcache blocking data using a suitable method such as [`Performance.getEntriesByType()`](Web-API-Performance-getEntriesByType--efaadc9085.md):

```js
function returnNRR() {
  const navEntries = performance.getEntriesByType("navigation");
  for (let i = 0; i < navEntries.length; i++) {
    console.log(`Navigation entry ${i}`);
    let navEntry = navEntries[i];
    console.log(navEntry.notRestoredReasons);
  }
}
```

The code snippets shown above will log [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) objects to the console. These objects have the following structure, which represents the blocked state of the top-level frame:

```json
{
  "children": [],
  "id": null,
  "name": null,
  "reasons": [{ "reason": "unload-listener" }],
  "src": "",
  "url": "example.com"
}
```

The properties are as follows:

- [children](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/children) *[read-only]* *[experimental]*
  - : An array of [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) objects, one for each child [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) embedded in the current document, which may contain reasons why the top-level frame was blocked relating to the child frames. Each object has the same structure as the parent object — this way, any number of levels of embedded `<iframe>`s can be represented inside the object recursively. If the frame has no children, the array will be empty; if the document is in a cross-origin `<iframe>`, `children` will return `null`.
- [id](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/id) *[read-only]* *[experimental]*
  - : A string representing the `id` attribute value of the `<iframe>` the document is contained in (for example `<iframe id="foo" src="...">`). If the document is not in an `<iframe>` or the `<iframe>` has no `id` set, `id` will return `null`.
- [name](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/name) *[read-only]* *[experimental]*
  - : A string representing the `name` attribute value of the `<iframe>` the document is contained in (for example `<iframe name="bar" src="...">`). If the document is not in an `<iframe>` or the `<iframe>` has no `name` set, `name` will return `null`.
- [reasons](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/reasons) *[read-only]* *[experimental]*
  - : An array of [NotRestoredReasonDetails](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasonDetails) objects, each representing a reason why the navigated page was blocked from using the bfcache. If the document is in a cross-origin `<iframe>`, `reasons` will return `null`, but the parent document may show a `reason` of `"masked"` if any `<iframe>`s blocked bfcache usage for the top-level frame. See [Blocking reasons](#blocking_reasons) for more details on the reasons.
- [src](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/src) *[read-only]* *[experimental]*
  - : A string representing the path to the source of the `<iframe>` the document is contained in (for example `<iframe src="exampleframe.html">`). If the document is not in an `<iframe>`, `src` will return `null`.
- [url](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/url) *[read-only]* *[experimental]*
  - : A string representing the URL of the navigated page or `<iframe>`. If the document is in a cross-origin `<iframe>`, `url` will return `null`.

### Reporting bfcache blocking in same-origin `<iframe>`s

When a page has same-origin `<iframe>`s embedded, the returned `notRestoredReasons` value will contain an array of objects inside the `children` property representing the blocking reasons related to each embedded frame.

For example:

```json
{
  "children": [
    {
      "children": [],
      "id": "iframe-id",
      "name": "iframe-name",
      "reasons": [],
      "src": "./index.html",
      "url": "https://www.example.com/iframe-examples.html"
    },
    {
      "children": [],
      "id": "iframe-id2",
      "name": "iframe-name2",
      "reasons": [{ "reason": "unload-listener" }],
      "src": "./unload-examples.html",
      "url": "https://www.example.com/unload-examples.html"
    }
  ],
  "id": null,
  "name": null,
  "reasons": [],
  "src": null,
  "url": "https://www.example.com"
}
```

### Reporting bfcache blocking in cross-origin `<iframe>`s

When a page has cross-origin frames embedded, the amount of information shared about them is limited to avoid leaking cross-origin information. Only information that the outer page already knows is included, and whether the cross-origin subtree caused bfcache blocking or not. No blocking reasons or information about lower levels of the subtree (even if some sub-levels are same-origin) are included.

For example:

```json
{
  "children": [
    {
      "children": [],
      "id": "iframe-id",
      "name": "iframe-name",
      "reasons": [],
      "src": "https://www.example2.com/",
      "url": null
    }
  ],
  "id": null,
  "name": null,
  "reasons": [{ "reason": "masked" }],
  "src": null,
  "url": "https://www.example.com"
}
```

For all the cross-origin `<iframe>`s, no blocking reasons are reported; for the top-level frame a reason of `"masked"` is reported, to indicate that the reasons are being kept hidden for privacy purposes. Note that `"masked"` may also be used for hiding user agent-specific reasons; it doesn't always indicate an issue in an `<iframe>`.

## Blocking reasons

There are many different reasons why blocking could occur. Although the reasons are standardized, developers should avoid depending on specific wording for reasons and be prepared to handle new reasons being added and deleted.

The values listed in [the specification](https://html.spec.whatwg.org/multipage/nav-history-apis.html#the-notrestoredreasons-interface) are:

- `"fetch"`
  - : While unloading, a fetch initiated by the current document (e.g., via [fetch()](Web-API-Window-fetch--920006feb5.md)) was canceled while ongoing. As a result, the page was not in a stable state that could be stored in the bfcache.
- `"lock"`
  - : While unloading, held locks and lock requests were terminated, so the page was not in a stable state that could be stored in the bfcache.
- `"masked"`
  - : The exact reason is hidden for privacy purposes. This value can mean one of the following:
    - The current document has children contained in a cross-origin [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), and they prevented storage in the bfcache.
    - The current Document could not be stored in the bfcache for user agent-specific reasons.
- `"navigation-failure"`
  - : The original navigation that created the current document errored, and storing the resulting error document in the bfcache was prevented.
- `"parser-aborted"`
  - : The current document never finished its initial HTML parsing, and storing the unfinished document in the bfcache was prevented.
- `"websocket"`
  - : While unloading, an open [WebSocket](Web-API-WebSockets_API--04504fba31.md) connection was shut down, so the page was not in a stable state that could be stored in the bfcache.

    In [some browsers](#browser_compatibility), active WebSockets do not block pages from entering the bfcache. In such cases, the WebSocket connections are disconnected upon entry, and can be reconnected when the page is restored. In Chrome, for example, when a page is restored from the bfcache, the browser fires the [`error`](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/error_event) and [`close`](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/close_event) events, enabling an application to trigger its existing logic to reconnect to the WebSocket.

### User-agent specific blocking reasons

Additional blocking reasons that may be used by some browsers are also specified:

- `"audio-capture"`
  - : The Document requested audio capture permission by using Media Capture and Streams's [`getUserMedia()`](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) with audio.
- `"background-work"`
  - : The Document requested background work by calling [`SyncManager`](https://developer.mozilla.org/en-US/docs/Web/API/SyncManager)'s [`register()`](https://developer.mozilla.org/en-US/docs/Web/API/SyncManager/register) method, [`PeriodicSyncManager`](Web-API-PeriodicSyncManager--39a504b4a1.md)'s [`register()`](Web-API-PeriodicSyncManager-register--5e467d1d82.md) method, or [`BackgroundFetchManager`](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager)'s [`fetch()`](Web-API-BackgroundFetchManager-fetch--6f5f845b24.md) method.
- `"broadcastchannel-message"`
  - : While the page was stored in back/forward cache, a [`BroadcastChannel`](Web-API-BroadcastChannel--d8b5b393dd.md) connection on the page received a message to trigger a [`message`](Web-API-MessageEvent--5a85075934.md) event.
- `"idbversionchangeevent"`
  - : The Document had a pending [`IDBVersionChangeEvent`](Web-API-IDBVersionChangeEvent--b4519f9001.md) while unloading.
- `"idledetector"`
  - : The Document had an active [`IdleDetector`](Web-API-IdleDetector--4526cdd6e5.md) while unloading.
- `"keyboardlock"`
  - : While unloading, keyboard lock was still active because [`Keyboard`](Web-API-Keyboard--a6f2d156f9.md)'s [`lock()`](Web-API-Keyboard-lock--35191a452c.md) method was called.
- `"mediastream"`
  - : A [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) was in the live state upon unloading.
- `"midi"`
  - : The Document requested a MIDI permission by calling [`navigator.requestMIDIAccess()`](Web-API-Navigator-requestMIDIAccess--212f243d11.md).
- `"modals"`
  - : User prompts were shown while unloading.
- `"navigating"`
  - : While unloading, loading was still ongoing, and so the Document was not in a state that could be stored in back/forward cache.
- `"navigation-canceled"`
  - : The navigation request was canceled by calling [`window.stop()`](https://developer.mozilla.org/en-US/docs/Web/API/Window/stop) and the page was not in a state to be stored in back/forward cache.
- `"non-trivial-browsing-context-group"`
  - : The browsing context group of this Document had more than one top-level browsing context.
- `"otpcredential"`
  - : The Document created an [`OTPCredential`](https://developer.mozilla.org/en-US/docs/Web/API/OTPCredential).
- `"outstanding-network-request"`
  - : While unloading, the Document had outstanding network requests and was not in a state that could be stored in back/forward cache.
- `"paymentrequest"`
  - : The Document had an active [`PaymentRequest`](Web-API-PaymentRequest--9879c1710d.md) while unloading.
- `"pictureinpicturewindow"`
  - : The Document had an active [`PictureInPictureWindow`](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureWindow) while unloading.
- `"plugins"`
  - : The Document contained plugins.
- `"request-method-not-get"`
  - : The Document was created from an HTTP request whose method was not [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md).
- `"response-auth-required"`
  - : The Document was created from an HTTP response that required HTTP authentication.
- `"response-cache-control-no-store"`
  - : The Document was created from an HTTP response whose [Cache-Control](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) header included the "no-store" token.
- `"response-cache-control-no-cache"`
  - : The Document was created from an HTTP response whose [Cache-Control](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) header included the "no-cache" token.
- `"response-keep-alive"`
  - : The Document was created from an HTTP response that contained a [Keep-Alive](../web-http/Web-HTTP-Reference-Headers-Keep-Alive--f361189d3a.md) header.
- `"response-scheme-not-http-or-https"`
  - : The Document was created from a response whose URL's scheme was not an HTTP(S) scheme.
- `"response-status-not-ok"`
  - : The Document was created from an HTTP response whose status was not an ok status.
- `"rtc"`
  - : While unloading, a [`RTCPeerConnection`](Web-API-RTCPeerConnection--b0bba0765f.md) or [`RTCDataChannel`](Web-API-RTCDataChannel--672000652b.md) was shut down, so the page was not in a state that could be stored in the back/forward cache.
- `"sensors"`
  - : The Document requested sensor access.
- `"serviceworker-added"`
  - : The Document's service worker client started to be controlled by a [service worker](Web-API-Service_Worker_API--dd1581f80f.md) while the page was in back/forward cache.
- `"serviceworker-claimed"`
  - : The Document's service worker client's active [service worker](Web-API-Service_Worker_API--dd1581f80f.md) was claimed while the page was in back/forward cache.
- `"serviceworker-postmessage"`
  - : The Document's service worker client's active [service worker](Web-API-Service_Worker_API--dd1581f80f.md) received a message while the page was in back/forward cache.
- `"serviceworker-version-activated"`
  - : The Document's service worker client's active [service worker](Web-API-Service_Worker_API--dd1581f80f.md)'s version was activated while the page was in back/forward cache.
- `"serviceworker-unregistered"`
  - : The Document's service worker client's active [service worker](Web-API-Service_Worker_API--dd1581f80f.md)'s service worker registration was unregistered while the page was in back/forward cache.
- `"sharedworker"`
  - : This Document was in the owner set of a [`SharedWorkerGlobalScope`](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md).
- `"smartcardconnection"`
  - : The Document had an active `SmartCardConnection` while unloading.
- `"speechrecognition"`
  - : The Document had an active [`SpeechRecognition`](Web-API-SpeechRecognition--c72346505e.md) while unloading.
- `"storageaccess"`
  - : The Document requested storage access permission by using the [Storage Access API](Web-API-Storage_Access_API--f0efcb2aca.md).
- `"unload-listener"`
  - : The Document registered an event listener for the [`unload` event](Web-API-Window-unload_event--c3a1465529.md).
- `"video-capture"`
  - : The Document requested video capture permission by using Media Capture and Streams's [`getUserMedia()`](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) with video.
- `"webhid"`
  - : The Document called the [WebHID API](Web-API-WebHID_API--dea2b0d770.md)'s [`requestDevice()`](Web-API-HID-requestDevice--535ed629a9.md) method.
- `"webshare"`
  - : The Document used the [Web Share API](Web-API-Web_Share_API--45f4188d0d.md)'s [`navigator.share()`](Web-API-Navigator-share--613cd9b4ac.md) method.
- `"webtransport"`
  - : While unloading, an open [`WebTransport`](Web-API-WebTransport--2880d15eec.md) connection was shut down, so the page was not in a state that could be stored in the back/forward cache.
- `"webxrdevice"`
  - : The Document created an [XRSystem](Web-API-XRSystem--a9c08ad487.md).

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Monitoring_bfcache_blocking_reasons)

## See also

- [`notRestoredReasons` API Explainer](https://github.com/WICG/bfcache-not-restored-reason/blob/main/NotRestoredReason.md)
- [PerformanceNavigationTiming.notRestoredReasons](Web-API-PerformanceNavigationTiming-notRestoredReasons--5aab0fb961.md)
- [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md)

> [!NOTE]
> This article is adapted from [Back/forward cache notRestoredReasons API](https://developer.chrome.com/docs/web-platform/bfcache-notrestoredreasons/) by Chris Mills and Barry Pollard, originally published on `developer.chrome.com` in 2023 under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/).
