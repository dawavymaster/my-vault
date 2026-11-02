---
title: MDN — Page Visibility API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bb6ae53a93feade54bb6273f6f7bff91d8a1648ac336a1426cd937297d2f6d0c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 943
---

# MDN — Page Visibility API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: visibilitychange event](Web-API-Document-visibilitychange_event--5146f1b75c.md) · [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) · [Timing element visibility with the Intersection Observer API](Web-API-Intersection_Observer_API-Timing_element_visibility--4fd5055876.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [WebSocket API (WebSockets)](Web-API-WebSockets_API--04504fba31.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/page_visibility_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/page_visibility_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Document.visibilityState`

## Reference text

[MDN DefaultAPISidebar — Page Visibility API](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)

The Page Visibility API provides events you can watch for to know when a document becomes visible or hidden, as well as features to look at the current visibility state of the page.

This is especially useful for saving resources and improving performance by letting a page avoid performing unnecessary tasks when the document isn't visible.

## Concepts and usage

When the user minimizes the window, switches to another tab, or the document is entirely obscured by another window, the API sends a [visibilitychange](Web-API-Document-visibilitychange_event--5146f1b75c.md) event to let listeners know the state of the page has changed. You can detect the event and perform some actions or behave differently. For example, if your web app is playing a video, it can pause the video when the user puts the tab into the background, and resume playback when the user returns to the tab. The user doesn't lose their place in the video, the video's soundtrack doesn't interfere with audio in the new foreground tab, and the user doesn't miss any of the video in the meantime.

Visibility states of an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) are the same as the parent document. Hiding an `<iframe>` using CSS properties (such as [display: none;](https://developer.mozilla.org/en-US/docs/Web/CSS/display)) doesn't trigger visibility events or change the state of the document contained within the frame.

### Use cases

Let's consider a few use cases for the Page Visibility API.

- A site has an image carousel that shouldn't advance to the next slide unless the user is viewing the page
- An application showing a dashboard of information doesn't want to poll the server for updates when the page isn't visible
- A site wants to switch off sounds when a device is in standby mode (user pushes power button to turn screen off)

Developers have historically used imperfect proxies to detect this. For example, watching for [blur](https://developer.mozilla.org/en-US/docs/Web/API/Window/blur_event) and [focus](https://developer.mozilla.org/en-US/docs/Web/API/Window/focus_event) events on the window helps you know when your page is not the active page, but it does not tell you that your page is actually hidden to the user. The Page Visibility API addresses this.

> [!NOTE]
> While [onblur](https://developer.mozilla.org/en-US/docs/Web/API/Window/blur_event) and [onfocus](https://developer.mozilla.org/en-US/docs/Web/API/Window/focus_event) will tell you if the user switches windows, it doesn't necessarily mean it's hidden. Pages only become hidden when the user switches tabs or minimizes the browser window containing the tab.

### Policies in place to aid background page performance

Separately from the Page Visibility API, user agents typically have a number of policies in place to mitigate the performance impact of background or hidden tabs. These may include:

- Most browsers stop sending [requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md) callbacks to background tabs or hidden [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s in order to improve performance and battery life.
- Timers such as [setTimeout()](Web-API-Window-setTimeout--cb825d9220.md) are throttled in background/inactive tabs to help improve performance. See [Reasons for longer delays than specified](Web-API-Window-setTimeout--cb825d9220.md) for more details.
- Browsers implement budget-based background timeout throttling. This operates in a similar way across modern browsers, with the details being as follows:
  - In Firefox, windows in background tabs each have their own time budget in milliseconds — a max and a min value of +50 ms and -150 ms, respectively. Chrome is very similar except that the budget is specified in seconds.
  - Windows are subjected to throttling after 30 seconds, with the same throttling delay rules as specified for window timers (again, see [Reasons for longer delays than specified](Web-API-Window-setTimeout--cb825d9220.md)). In Chrome, this value is 10 seconds.
  - Timer tasks are only permitted when the budget is non-negative.
  - Once a timer's code has finished running, the duration of time it took to execute is subtracted from its window's timeout budget.
  - The budget regenerates at a rate of 10 ms per second, in both Firefox and Chrome.

Some processes are exempt from this throttling behavior. In these cases, you can use the Page Visibility API to reduce the tabs' performance impact while they're hidden.

- Tabs which are playing audio are considered foreground and aren't throttled.
- Tabs running code that's using real-time network connections ([WebSockets](Web-API-WebSockets_API--04504fba31.md) and [WebRTC](Web-API-WebRTC_API--69874c4967.md)) go unthrottled in order to avoid closing these connections timing out and getting unexpectedly closed.
- [IndexedDB](Web-API-IndexedDB_API--e275a22abb.md) processes are also left unthrottled in order to avoid timeouts.

## Extensions to other interfaces

### Instance properties

The Page Visibility API adds the following properties to the [Document](Web-API-Document--50ea3a2869.md) interface:

- [Document.hidden](https://developer.mozilla.org/en-US/docs/Web/API/Document/hidden) *[read-only]*
  - : Returns `true` if the page is in a state considered to be hidden to the user, and `false` otherwise.
- [Document.visibilityState](https://developer.mozilla.org/en-US/docs/Web/API/Document/visibilityState) *[read-only]*
  - : A string indicating the document's current visibility state. Possible values are:
    - `visible`
      - : The page content may be at least partially visible. In practice this means that the page is the foreground tab of a non-minimized window.
    - `hidden`
      - : The page's content is not visible to the user, either due to the document's tab being in the background or part of a window that is minimized, or because the device's screen is off.

### Events

The Page Visibility API adds the following events to the [Document](Web-API-Document--50ea3a2869.md) interface:

- [visibilitychange](Web-API-Document-visibilitychange_event--5146f1b75c.md)
  - : Fired when the content of a tab has become visible or has been hidden.

## Examples

### Pausing audio on page hide

This example pauses playing audio when the page is hidden and resumes playing when the page becomes visible again.
The `<audio>` element controls allow the user to toggle between playing and paused audio.
The boolean `playingOnHide` is used to prevent audio from playing if the page changes to a `visible` state, but the media wasn't playing on page hide.

```css hidden
audio {
  width: 100%;
}
```

#### HTML

```html
<audio
  controls
  src="https://mdn.github.io/webaudio-examples/audio-basics/outfoxing.mp3"></audio>
```

#### JavaScript

```js
const audio = document.querySelector("audio");

let playingOnHide = false;

document.addEventListener("visibilitychange", () => {
  if (document.hidden) {
    playingOnHide = !audio.paused;
    audio.pause();
  } else if (playingOnHide) {
    // Page became visible! Resume playing if audio was "playing on hide"
    audio.play();
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)

## See also

- [Document.visibilityState](https://developer.mozilla.org/en-US/docs/Web/API/Document/visibilityState)
- [Document.hidden](https://developer.mozilla.org/en-US/docs/Web/API/Document/hidden)
- [Timing element visibility with the Intersection Observer API](Web-API-Intersection_Observer_API-Timing_element_visibility--4fd5055876.md)
