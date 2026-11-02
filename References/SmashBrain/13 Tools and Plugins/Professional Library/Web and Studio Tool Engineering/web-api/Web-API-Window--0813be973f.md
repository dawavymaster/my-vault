---
title: MDN — Window
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 61b281f3a55ffc6d8ba24417211e24f242af958733a975eb1f37fb22966147b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3077
---

# MDN — Window

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Deep copy](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) · [Prerender](../glossary/Glossary-Prerender--b20e851161.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [CacheStorage](Web-API-CacheStorage--e131246ef0.md) · [CookieStore](Web-API-CookieStore--82757145a6.md) · [CrashReport](Web-API-CrashReport--677af37428.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Window`

## Reference text

The **`Window`** interface represents a window containing a [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) document; the `document` property points to the [DOM document](Web-API-Document--50ea3a2869.md) loaded in that window.

A window for a given document can be obtained using the [document.defaultView](https://developer.mozilla.org/en-US/docs/Web/API/document/defaultView) property.

A global variable, `window`, representing the window in which the script is running, is exposed to JavaScript code.

The `Window` interface is home to a variety of functions, namespaces, objects, and constructors which are not necessarily directly associated with the concept of a user interface window. However, the `Window` interface is a suitable place to include these items that need to be globally available. Many of these are documented in the [JavaScript Reference](../web-javascript/Web-JavaScript-Reference--e79955d7b9.md) and the [DOM Reference](Web-API-Document_Object_Model--aeb1a18583.md).

In a tabbed browser, each tab is represented by its own `Window` object; the global `window` seen by JavaScript code running within a given tab always represents the tab in which the code is running. That said, even in a tabbed browser, some properties and methods still apply to the overall window that contains the tab, such as [resizeTo()](https://developer.mozilla.org/en-US/docs/Web/API/Window/resizeTo) and [innerHeight](Web-API-Window-innerHeight--648865ad8b.md). Generally, anything that can't reasonably pertain to a tab pertains to the window instead.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window)

## Instance properties

_This interface inherits properties from the [EventTarget](Web-API-EventTarget--2559768534.md) interface._

Note that properties which are objects (e.g., for overriding the prototype of built-in elements) are listed in a separate section below.

- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) *[read-only]* *[secure context required]*
  - : Returns the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) object associated with the current context. This object enables functionality such as storing assets for offline use, and generating custom responses to requests.
- [Window.clientInformation](https://developer.mozilla.org/en-US/docs/Web/API/Window/navigator) *[read-only]*
  - : An alias for [Window.navigator](https://developer.mozilla.org/en-US/docs/Web/API/Window/navigator).
- [Window.closed](https://developer.mozilla.org/en-US/docs/Web/API/Window/closed) *[read-only]*
  - : This property indicates whether the current window is closed or not.
- [Window.cookieStore](https://developer.mozilla.org/en-US/docs/Web/API/Window/cookieStore) *[read-only]* *[secure context required]*
  - : Returns a reference to the [CookieStore](Web-API-CookieStore--82757145a6.md) object for the current document context.
- [Window.crashReport](https://developer.mozilla.org/en-US/docs/Web/API/Window/crashReport) *[read-only]* *[secure context required]* *[experimental]*
  - : Returns a [CrashReportContext](Web-API-CrashReportContext--c494f598bc.md) object that enables arbitrary data to be recorded for the current top-level browsing context, which is then added to a [CrashReport](Web-API-CrashReport--677af37428.md) and sent to a reporting endpoint when a browser crash occurs.
- [Window.credentialless](Web-API-Window-credentialless--560c4545f5.md) *[read-only]* *[experimental]*
  - : Returns a boolean that indicates whether the current document was loaded inside a credentialless [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md). See [IFrame credentialless](../web-http/Web-HTTP-Guides-IFrame_credentialless--846f76948f.md) for more details.
- [Window.crossOriginIsolated](Web-API-Window-crossOriginIsolated--d1def33378.md) *[read-only]*
  - : Returns a boolean value that indicates whether the website is in a cross-origin isolation state.
- [Window.crypto](https://developer.mozilla.org/en-US/docs/Web/API/Window/crypto) *[read-only]*
  - : Returns the [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto) object associated to the global object.
- [Window.customElements](https://developer.mozilla.org/en-US/docs/Web/API/Window/customElements) *[read-only]*
  - : Returns a reference to the [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object, which can be used to register new [custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md) and get information about previously registered custom elements.
- [Window.devicePixelRatio](Web-API-Window-devicePixelRatio--1abff58403.md) *[read-only]*
  - : Returns the ratio between physical pixels and device independent pixels in the current display.
- [Window.document](https://developer.mozilla.org/en-US/docs/Web/API/Window/document) *[read-only]*
  - : Returns a reference to the document that the window contains.
- [Window.documentPictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/Window/documentPictureInPicture) *[read-only]* *[secure context required]*
  - : Returns a reference to the [document Picture-in-Picture](Web-API-Document_Picture-in-Picture_API--6777910169.md) window for the current document context.
- [Window.fence](https://developer.mozilla.org/en-US/docs/Web/API/Window/fence) *[read-only]* *[deprecated]*
  - : Returns a [Fence](https://developer.mozilla.org/en-US/docs/Web/API/Fence) object instance for the current document context. Available only to documents embedded inside a [fencedframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fencedframe).
- [Window.frameElement](https://developer.mozilla.org/en-US/docs/Web/API/Window/frameElement) *[read-only]*
  - : Returns the element in which the window is embedded, or null if the window is not embedded.
- [Window.frames](https://developer.mozilla.org/en-US/docs/Web/API/Window/frames) *[read-only]*
  - : Returns an array of the subframes in the current window.
- [Window.fullScreen](https://developer.mozilla.org/en-US/docs/Web/API/Window/fullScreen) [Upstream template: Non-standard_Inline]
  - : This property indicates whether the window is displayed in full screen or not.
- [Window.history](Web-API-Window-history--58beab20da.md) *[read-only]*
  - : Returns a reference to the history object.
- [Window.indexedDB](https://developer.mozilla.org/en-US/docs/Web/API/Window/indexedDB) *[read-only]*
  - : Provides a mechanism for applications to asynchronously access capabilities of indexed databases; returns an [IDBFactory](Web-API-IDBFactory--3e45feb387.md) object.
- [Window.innerHeight](Web-API-Window-innerHeight--648865ad8b.md) *[read-only]*
  - : Gets the height of the content area of the browser window including, if rendered, the horizontal scrollbar.
- [Window.innerWidth](Web-API-Window-innerWidth--e08abb038f.md) *[read-only]*
  - : Gets the width of the content area of the browser window including, if rendered, the vertical scrollbar.
- [Window.isSecureContext](https://developer.mozilla.org/en-US/docs/Web/API/Window/isSecureContext) *[read-only]*
  - : Returns a boolean indicating whether the current context is secure (`true`) or not (`false`).
- [Window.launchQueue](https://developer.mozilla.org/en-US/docs/Web/API/Window/launchQueue) *[read-only]* *[experimental]*
  - : When a [progressive web app](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) (PWA) is launched with a [`launch_handler`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-launch_handler--2951073a33.md) `client_mode` value of `focus-existing`, `navigate-new`, or `navigate-existing`, the `launchQueue` provides access to the [LaunchQueue](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue) class, which allows custom launch navigation handling to be implemented for the PWA.
- [Window.length](https://developer.mozilla.org/en-US/docs/Web/API/Window/length) *[read-only]*
  - : Returns the number of frames in the window. See also [window.frames](https://developer.mozilla.org/en-US/docs/Web/API/window/frames).
- [Window.localStorage](Web-API-Window-localStorage--1597ace4bb.md) *[read-only]*
  - : Returns a reference to the local storage object used to store data that may only be accessed by the origin that created it.
- [Window.location](Web-API-Window-location--ecdb89d87d.md)
  - : Gets/sets the location, or current URL, of the window object.
- [Window.locationbar](https://developer.mozilla.org/en-US/docs/Web/API/Window/locationbar) *[read-only]*
  - : Returns the locationbar object.
- [Window.menubar](https://developer.mozilla.org/en-US/docs/Web/API/Window/menubar) *[read-only]*
  - : Returns the menubar object.
- [Window.mozInnerScreenX](https://developer.mozilla.org/en-US/docs/Web/API/Window/mozInnerScreenX) *[read-only]* [Upstream template: Non-standard_Inline]
  - : Returns the horizontal (X) coordinate of the top-left corner of the window's viewport, in screen coordinates. This value is reported in CSS pixels. See `mozScreenPixelsPerCSSPixel` in `nsIDOMWindowUtils` for a conversion factor to adapt to screen pixels if needed.
- [Window.mozInnerScreenY](https://developer.mozilla.org/en-US/docs/Web/API/Window/mozInnerScreenY) *[read-only]* [Upstream template: Non-standard_Inline]
  - : Returns the vertical (Y) coordinate of the top-left corner of the window's viewport, in screen coordinates. This value is reported in CSS pixels. See `mozScreenPixelsPerCSSPixel` for a conversion factor to adapt to screen pixels if needed.
- [Window.name](Web-API-Window-name--149c837767.md)
  - : Gets/sets the name of the window.
- [Window.navigation](https://developer.mozilla.org/en-US/docs/Web/API/Window/navigation) *[read-only]*
  - : Returns the current `window`'s associated [Navigation](Web-API-Navigation--f1ceed2eab.md) object. The entry point for the [Navigation API](Web-API-Navigation_API--51e1e0df0f.md).
- [Window.navigator](https://developer.mozilla.org/en-US/docs/Web/API/Window/navigator) *[read-only]*
  - : Returns a reference to the navigator object.
- [Window.opener](Web-API-Window-opener--18af04cafb.md)
  - : Returns a reference to the window that opened this current window.
- [Window.origin](https://developer.mozilla.org/en-US/docs/Web/API/Window/origin) *[read-only]*
  - : Returns the global object's origin, serialized as a string.
- [Window.originAgentCluster](Web-API-Window-originAgentCluster--9d156df1c3.md) *[read-only]*
  - : Returns `true` if this window belongs to an origin-keyed agent cluster.
- [Window.outerHeight](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerHeight) *[read-only]*
  - : Gets the height of the outside of the browser window.
- [Window.outerWidth](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerWidth) *[read-only]*
  - : Gets the width of the outside of the browser window.
- [Window.pageXOffset](Web-API-Window-scrollX--0f6030106d.md) *[read-only]*
  - : An alias for [window.scrollX](Web-API-Window-scrollX--0f6030106d.md).
- [Window.pageYOffset](Web-API-Window-scrollY--5acf7278f3.md) *[read-only]*
  - : An alias for [window.scrollY](Web-API-Window-scrollY--5acf7278f3.md).
- [Window.parent](https://developer.mozilla.org/en-US/docs/Web/API/Window/parent) *[read-only]*
  - : Returns a reference to the parent of the current window or subframe.
- [Window.performance](https://developer.mozilla.org/en-US/docs/Web/API/Window/performance) *[read-only]*
  - : Returns a [Performance](Web-API-Performance--756d1d4876.md) object, which includes the [timing](https://developer.mozilla.org/en-US/docs/Web/API/Performance/timing) and [navigation](https://developer.mozilla.org/en-US/docs/Web/API/Performance/navigation) attributes, each of which is an object providing [performance-related](Web-API-Performance_API-Navigation_timing--14fbc75117.md) data. See also [Using Navigation Timing](Web-API-Performance_API-Navigation_timing--14fbc75117.md) for additional information and examples.
- [Window.personalbar](https://developer.mozilla.org/en-US/docs/Web/API/Window/personalbar) *[read-only]*
  - : Returns the personalbar object.
- [Window.scheduler](https://developer.mozilla.org/en-US/docs/Web/API/Window/scheduler) *[read-only]*
  - : Returns the [Scheduler](Web-API-Scheduler--579ef306b1.md) object associated with the current context. This is the entry point for using the [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).
- [Window.screen](https://developer.mozilla.org/en-US/docs/Web/API/Window/screen) *[read-only]*
  - : Returns a reference to the screen object associated with the window.
- [Window.screenX](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenX) and [Window.screenLeft](Web-API-Window-screenLeft--e55b03b17b.md) *[read-only]*
  - : Both properties return the horizontal distance from the left border of the user's browser window to the left side of the screen.
- [Window.screenY](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenY) and [Window.screenTop](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenTop) *[read-only]*
  - : Both properties return the vertical distance from the top border of the user's browser window to the top side of the screen.
- [Window.scrollbars](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollbars) *[read-only]*
  - : Returns the scrollbars object.
- [Window.scrollMaxX](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollMaxX) [Upstream template: Non-standard_Inline] *[read-only]*
  - : The maximum offset that the window can be scrolled to horizontally, that is the document width minus the viewport width.
- [Window.scrollMaxY](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollMaxY) [Upstream template: Non-standard_Inline] *[read-only]*
  - : The maximum offset that the window can be scrolled to vertically (i.e., the document height minus the viewport height).
- [Window.scrollX](Web-API-Window-scrollX--0f6030106d.md) *[read-only]*
  - : Returns the number of pixels that the document has already been scrolled horizontally.
- [Window.scrollY](Web-API-Window-scrollY--5acf7278f3.md) *[read-only]*
  - : Returns the number of pixels that the document has already been scrolled vertically.
- [Window.self](https://developer.mozilla.org/en-US/docs/Web/API/Window/self) *[read-only]*
  - : Returns an object reference to the window object itself.
- [Window.sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md) *[read-only]*
  - : Returns a reference to the session storage object used to store data that may only be accessed by the origin that created it.
- [Window.sharedStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/sharedStorage) *[read-only]* *[secure context required]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns the [WindowSharedStorage](https://developer.mozilla.org/en-US/docs/Web/API/WindowSharedStorage) object for the current origin. This is the main entry point for writing data to shared storage using the [Shared Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Shared_Storage_API).
- [Window.speechSynthesis](https://developer.mozilla.org/en-US/docs/Web/API/Window/speechSynthesis) *[read-only]*
  - : Returns a [SpeechSynthesis](Web-API-SpeechSynthesis--fc1fad17c0.md) object, which is the entry point into using [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) speech synthesis functionality.
- [Window.statusbar](https://developer.mozilla.org/en-US/docs/Web/API/Window/statusbar) *[read-only]*
  - : Returns the statusbar object.
- [Window.toolbar](https://developer.mozilla.org/en-US/docs/Web/API/Window/toolbar) *[read-only]*
  - : Returns the toolbar object.
- [Window.top](https://developer.mozilla.org/en-US/docs/Web/API/Window/top) *[read-only]*
  - : Returns a reference to the topmost window in the window hierarchy. This property is read only.
- [Window.trustedTypes](https://developer.mozilla.org/en-US/docs/Web/API/Window/trustedTypes) *[read-only]*
  - : Returns the [TrustedTypePolicyFactory](Web-API-TrustedTypePolicyFactory--67be3cbe1c.md) object associated with the global object, providing the entry point for using the [Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted%20Types%20API).
- [Window.viewport](https://developer.mozilla.org/en-US/docs/Web/API/Window/viewport) *[experimental]* *[read-only]*
  - : Returns a [Viewport](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) object instance, which provides information about the current state of the device's viewport.
- [Window.visualViewport](https://developer.mozilla.org/en-US/docs/Web/API/Window/visualViewport) *[read-only]*
  - : Returns a [VisualViewport](Web-API-VisualViewport--29d9bf0474.md) object which represents the visual viewport for a given window.
- [Window.window](Web-API-Window-window--7e6ad3ede4.md) *[read-only]*
  - : Returns a reference to the current window.
- `window[0]`, `window[1]`, etc.
  - : Returns a reference to the `window` object in the frames. See [Window.frames](https://developer.mozilla.org/en-US/docs/Web/API/Window/frames) for more details.
- Named properties
  - : Some elements in the document are also exposed as window properties:
    - For each [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), and [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) element, its `name` (if non-empty) is exposed.
      For example, if the document contains `<form name="my_form">`, then `window["my_form"]` (and its equivalent `window.my_form`) returns a reference to that element.
    - For each HTML element, its `id` (if non-empty) is exposed.

    If a property corresponds to a single element, that element is directly returned. If the property corresponds to multiple elements, then an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) is returned containing all of them. If any of the elements is a navigable `<iframe>` or `<object>`, then the [contentWindow](Web-API-HTMLIFrameElement-contentWindow--a6c1627fa9.md) of first such iframe is returned instead.

### Deprecated properties

- [Window.event](https://developer.mozilla.org/en-US/docs/Web/API/Window/event) *[deprecated]* *[read-only]*
  - : Returns the **current event**, which is the event currently being handled by the JavaScript code's context, or `undefined` if no event is currently being handled. The [Event](Web-API-Event--dafe6b375e.md) object passed directly to event handlers should be used instead whenever possible.
- [Window.external](https://developer.mozilla.org/en-US/docs/Web/API/Window/external) *[deprecated]* *[read-only]*
  - : Returns an object with functions for adding external search providers to the browser.
- [Window.orientation](https://developer.mozilla.org/en-US/docs/Web/API/Window/orientation) *[deprecated]* *[read-only]*
  - : Returns the orientation in degrees (in 90 degree increments) of the viewport relative to the device's natural orientation.
- [Window.status](https://developer.mozilla.org/en-US/docs/Web/API/Window/status) *[deprecated]*
  - : Gets/sets the text in the statusbar at the bottom of the browser.

## Instance methods

_This interface inherits methods from the [EventTarget](Web-API-EventTarget--2559768534.md) interface._

- [Window.atob()](Web-API-Window-atob--aa46c4f725.md)
  - : Decodes a string of data which has been encoded using base-64 encoding.
- [Window.alert()](Web-API-Window-alert--b0356be752.md)
  - : Displays an alert dialog.
- [Window.blur()](https://developer.mozilla.org/en-US/docs/Web/API/Window/blur) *[deprecated]*
  - : Sets focus away from the window.
- [Window.btoa()](Web-API-Window-btoa--6b5eb661d6.md)
  - : Creates a base-64 encoded ASCII string from a string of binary data.
- [Window.cancelAnimationFrame()](https://developer.mozilla.org/en-US/docs/Web/API/Window/cancelAnimationFrame)
  - : Enables you to cancel a callback previously scheduled with [Window.requestAnimationFrame](Web-API-Window-requestAnimationFrame--4318688d87.md).
- [Window.cancelIdleCallback()](https://developer.mozilla.org/en-US/docs/Web/API/Window/cancelIdleCallback)
  - : Enables you to cancel a callback previously scheduled with [Window.requestIdleCallback](Web-API-Window-requestIdleCallback--b055af3f32.md).
- [Window.clearInterval()](https://developer.mozilla.org/en-US/docs/Web/API/Window/clearInterval)
  - : Cancels the repeated execution set using [Window.setInterval()](Web-API-Window-setInterval--cb337cff91.md).
- [Window.clearTimeout()](https://developer.mozilla.org/en-US/docs/Web/API/Window/clearTimeout)
  - : Cancels the delayed execution set using [Window.setTimeout()](Web-API-Window-setTimeout--cb825d9220.md).
- [Window.close()](Web-API-Window-close--4a24a51c44.md)
  - : Closes the current window.
- [Window.confirm()](Web-API-Window-confirm--1dc5ec746e.md)
  - : Displays a dialog with a message that the user needs to respond to.
- [Window.createImageBitmap()](Web-API-Window-createImageBitmap--1065e2af18.md)
  - : Accepts a variety of different image sources, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap). Optionally the source is cropped to the rectangle of pixels originating at _(sx, sy)_ with width sw, and height sh.
- [Window.dump()](https://developer.mozilla.org/en-US/docs/Web/API/Window/dump) [Upstream template: Non-standard_Inline]
  - : Writes a message to the console.
- [Window.fetch()](Web-API-Window-fetch--920006feb5.md)
  - : Starts the process of fetching a resource from the network.
- [Window.fetchLater()](Web-API-Window-fetchLater--a7ee7fe3c7.md) *[experimental]*
  - : Creates a deferred fetch, which is sent once the page is navigated away from (it is destroyed or enters the [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)), or after a provided `activateAfter` timeout — whichever comes first.
- [Window.find()](https://developer.mozilla.org/en-US/docs/Web/API/Window/find) [Upstream template: Non-standard_Inline]
  - : Searches for a given string in a window.
- [Window.focus()](https://developer.mozilla.org/en-US/docs/Web/API/Window/focus)
  - : Sets focus on the current window.
- [Window.getComputedStyle()](Web-API-Window-getComputedStyle--102473702f.md)
  - : Gets computed style for the specified element. Computed style indicates the computed values of all CSS properties of the element.
- [Window.getDefaultComputedStyle()](https://developer.mozilla.org/en-US/docs/Web/API/Window/getDefaultComputedStyle) [Upstream template: Non-standard_Inline]
  - : Gets default computed style for the specified element, ignoring author stylesheets.
- [Window.getScreenDetails()](Web-API-Window-getScreenDetails--7beb471ca5.md) *[experimental]* *[secure context required]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) object instance representing the details of all the screens available to the user's device.
- [Window.getSelection()](Web-API-Window-getSelection--952de4a51e.md)
  - : Returns the selection object representing the selected item(s).
- [Window.matchMedia()](Web-API-Window-matchMedia--8e8b5413b9.md)
  - : Returns a [MediaQueryList](Web-API-MediaQueryList--fc68bb5536.md) object representing the specified media query string.
- [Window.moveBy()](Web-API-Window-moveBy--8a8fab66b5.md)
  - : Moves the current window by a specified amount.
- [Window.moveTo()](Web-API-Window-moveTo--66ecb34814.md)
  - : Moves the window to the specified coordinates.
- [Window.open()](Web-API-Window-open--d2ca9b46c1.md)
  - : Opens a new window.
- [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md)
  - : Provides a secure means for one window to send a string of data to another window, which need not be within the same domain as the first.
- [Window.print()](https://developer.mozilla.org/en-US/docs/Web/API/Window/print)
  - : Opens the Print Dialog to print the current document.
- [Window.prompt()](Web-API-Window-prompt--d3501707b2.md)
  - : Returns the text entered by the user in a prompt dialog.
- [Window.queryLocalFonts()](Web-API-Window-queryLocalFonts--87f939c3d2.md) *[experimental]* *[secure context required]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an array of [FontData](https://developer.mozilla.org/en-US/docs/Web/API/FontData) objects representing the font faces available locally.
- [Window.queueMicrotask()](Web-API-Window-queueMicrotask--7dc61a17ca.md)
  - : Queues a microtask to be executed at a safe time prior to control returning to the browser's event loop.
- [Window.reportError()](Web-API-Window-reportError--fecc964a87.md)
  - : Reports an error in a script, emulating an unhandled exception.
- [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md)
  - : Tells the browser that an animation is in progress, requesting that the browser schedule a repaint of the window for the next animation frame.
- [Window.requestIdleCallback()](Web-API-Window-requestIdleCallback--b055af3f32.md)
  - : Enables the scheduling of tasks during a browser's idle periods.
- [Window.requestResize()](Web-API-Window-requestResize--cc00748f9d.md) *[experimental]*
  - : Updates the size information shared by an embedded document with its embedding parent, but only if the embedded document has opted in to sharing its size information.
- [Window.resizeBy()](Web-API-Window-resizeBy--8a9c08d0e7.md)
  - : Resizes the current window by a certain amount.
- [Window.resizeTo()](https://developer.mozilla.org/en-US/docs/Web/API/Window/resizeTo)
  - : Dynamically resizes window.
- [Window.scroll()](Web-API-Window-scroll--a91fd37189.md)
  - : Scrolls the window to a particular place in the document.
- [Window.scrollBy()](Web-API-Window-scrollBy--370015cabe.md)
  - : Scrolls the document in the window by the given amount.
- [Window.scrollByLines()](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollByLines) [Upstream template: Non-standard_Inline]
  - : Scrolls the document by the given number of lines.
- [Window.scrollByPages()](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollByPages) [Upstream template: Non-standard_Inline]
  - : Scrolls the current document by the specified number of pages.
- [Window.scrollTo()](Web-API-Window-scrollTo--335efd6545.md)
  - : Scrolls to a particular set of coordinates in the document.
- [Window.setInterval()](Web-API-Window-setInterval--cb337cff91.md)
  - : Schedules a function to execute every time a given number of milliseconds elapses.
- [Window.setTimeout()](Web-API-Window-setTimeout--cb825d9220.md)
  - : Schedules a function to execute in a given amount of time.
- [Window.showDirectoryPicker()](Web-API-Window-showDirectoryPicker--9cd5438ce0.md) *[experimental]* *[secure context required]*
  - : Displays a directory picker which allows the user to select a directory.
- [Window.showOpenFilePicker()](Web-API-Window-showOpenFilePicker--aee5f28d69.md) *[experimental]* *[secure context required]*
  - : Shows a file picker that allows a user to select a file or multiple files.
- [Window.showSaveFilePicker()](Web-API-Window-showSaveFilePicker--13d41b3719.md) *[experimental]* *[secure context required]*
  - : Shows a file picker that allows a user to save a file.
- [Window.sizeToContent()](https://developer.mozilla.org/en-US/docs/Web/API/Window/sizeToContent) [Upstream template: Non-standard_Inline]
  - : Sizes the window according to its content.
- [Window.stop()](https://developer.mozilla.org/en-US/docs/Web/API/Window/stop)
  - : This method stops window loading.
- [Window.structuredClone()](Web-API-Window-structuredClone--2aa816b89e.md)
  - : Creates a [deep clone](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) of a given value using the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).

### Deprecated methods

- [Window.captureEvents()](https://developer.mozilla.org/en-US/docs/Web/API/Window/captureEvents) *[deprecated]*
  - : Registers the window to capture all events of the specified type.
- [Window.clearImmediate()](https://developer.mozilla.org/en-US/docs/Web/API/Window/clearImmediate) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Cancels the repeated execution set using `setImmediate()`.
- [Window.releaseEvents()](https://developer.mozilla.org/en-US/docs/Web/API/Window/releaseEvents) *[deprecated]*
  - : Releases the window from trapping events of a specific type.
- [Window.requestFileSystem()](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestFileSystem) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Lets a website or app gain access to a sandboxed file system for its own use.
- [Window.setImmediate()](https://developer.mozilla.org/en-US/docs/Web/API/Window/setImmediate) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Executes a function after the browser has finished other heavy tasks.
- [Window.setResizable()](https://developer.mozilla.org/en-US/docs/Web/API/Window/setResizable)
  - : Does nothing (no-op). Kept for backward compatibility with Netscape 4.x.
- [Window.webkitConvertPointFromNodeToPage()](https://developer.mozilla.org/en-US/docs/Web/API/Window/webkitConvertPointFromNodeToPage) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Transforms a [WebKitPoint](https://developer.mozilla.org/en-US/docs/Web/API/WebKitPoint) from the node's coordinate system to the page's coordinate system.
- [Window.webkitConvertPointFromPageToNode()](https://developer.mozilla.org/en-US/docs/Web/API/Window/webkitConvertPointFromPageToNode) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Transforms a [WebKitPoint](https://developer.mozilla.org/en-US/docs/Web/API/WebKitPoint) from the page's coordinate system to the node's coordinate system.

## Events

Listen to these events using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface. In addition to the events listed below, many events can bubble from the [Document](Web-API-Document--50ea3a2869.md) contained in the window object.

- [error](Web-API-Window-error_event--178b7d1c10.md)
  - : Fired when a resource failed to load, or can't be used. For example, if a script has an execution error or an image can't be found or is invalid.
- [languagechange](https://developer.mozilla.org/en-US/docs/Web/API/Window/languagechange_event)
  - : Fired at the global scope object when the user's preferred language changes.
- [resize](Web-API-Window-resize_event--6c708211e3.md)
  - : Fired when the window has been resized.
- [storage](Web-API-Window-storage_event--fba021f5d4.md)
  - : Fired when a storage area (`localStorage` or `sessionStorage`) has been modified in the context of another document.

### Connection events

- [offline](https://developer.mozilla.org/en-US/docs/Web/API/Window/offline_event)
  - : Fired when the browser has lost access to the network and the value of `navigator.onLine` has switched to `false`.
- [online](https://developer.mozilla.org/en-US/docs/Web/API/Window/online_event)
  - : Fired when the browser has gained access to the network and the value of `navigator.onLine` has switched to `true`.

### Device orientation events

- [devicemotion](https://developer.mozilla.org/en-US/docs/Web/API/Window/devicemotion_event) *[secure context required]*
  - : Fired at a regular interval, indicating the amount of physical force of acceleration the device is receiving and the rate of rotation, if available.
- [deviceorientation](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) *[secure context required]*
  - : Fired when fresh data is available from the magnetometer orientation sensor about the current orientation of the device as compared to the Earth coordinate frame.
- [deviceorientationabsolute](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientationabsolute_event) *[secure context required]*
  - : Fired when fresh data is available from the magnetometer orientation sensor about the current absolute orientation of the device as compared to the Earth coordinate frame.

### Focus events

- [blur](https://developer.mozilla.org/en-US/docs/Web/API/Window/blur_event)
  - : Fired when the window has lost focus.
- [focus](https://developer.mozilla.org/en-US/docs/Web/API/Window/focus_event)
  - : Fired when the window has gained focus.

### Gamepad events

- [gamepadconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepadconnected_event)
  - : Fired when the browser detects that a gamepad has been connected or the first time a button/axis of the gamepad is used.
- [gamepaddisconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepaddisconnected_event)
  - : Fired when the browser detects that a gamepad has been disconnected.

### History events

- [hashchange](https://developer.mozilla.org/en-US/docs/Web/API/Window/hashchange_event)
  - : Fired when the fragment identifier of the URL has changed (the part of the URL beginning with and following the `#` symbol).
- [pagehide](Web-API-Window-pagehide_event--1f4c21f66a.md)
  - : Sent when the browser hides the current document while in the process of switching to displaying in its place a different document from the session's history. This happens, for example, when the user clicks the Back button or when they click the Forward button to move ahead in session history.
- [pagereveal](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagereveal_event)
  - : Fired when a document is first rendered, either when loading a fresh document from the network or activating a document (either from [back/forward cache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) (bfcache) or [prerender](../glossary/Glossary-Prerender--b20e851161.md)).
- [pageshow](Web-API-Window-pageshow_event--99eb0c8d97.md)
  - : Sent when the browser makes the document visible due to navigation tasks, including not only when the page is first loaded, but also situations such as the user navigating back to the page after having navigated to another within the same tab.
- [pageswap](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageswap_event)
  - : Fired when a document is about to be unloaded due to a navigation.
- [popstate](Web-API-Window-popstate_event--bf56a5c094.md)
  - : Fired when the active history entry changes.

### Load & unload events

- [beforeunload](Web-API-Window-beforeunload_event--10b47428bf.md)
  - : Fired when the window, the document and its resources are about to be unloaded.
- [load](Web-API-Window-load_event--2e859ee927.md)
  - : Fired when the whole page has loaded, including all dependent resources such as stylesheets images.
- [unload](Web-API-Window-unload_event--c3a1465529.md)
  - : Fired when the document or a child resource is being unloaded.

### Manifest events

- [appinstalled](https://developer.mozilla.org/en-US/docs/Web/API/Window/appinstalled_event)
  - : Fired when the browser has successfully installed a page as an application.
- [beforeinstallprompt](Web-API-Window-beforeinstallprompt_event--e4d69a52ff.md)
  - : Fired when a user is about to be prompted to install a web application.

### Messaging events

- [message](https://developer.mozilla.org/en-US/docs/Web/API/Window/message_event)
  - : Fired when the window receives a message, for example from a call to [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md) from another browsing context.
- [messageerror](https://developer.mozilla.org/en-US/docs/Web/API/Window/messageerror_event)
  - : Fired when a `Window` object receives a message that can't be deserialized.

### Print events

- [afterprint](https://developer.mozilla.org/en-US/docs/Web/API/Window/afterprint_event)
  - : Fired after the associated document has started printing or the print preview has been closed.
- [beforeprint](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeprint_event)
  - : Fired when the associated document is about to be printed or previewed for printing.

### Promise rejection events

- [rejectionhandled](Web-API-Window-rejectionhandled_event--fa40acfe81.md)
  - : Sent every time a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected, regardless of whether or not there is a handler in place to catch the rejection.
- [unhandledrejection](Web-API-Window-unhandledrejection_event--c6344442b7.md)
  - : Sent when a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected but there is no handler in place to catch the rejection.

### Scroll events

- [scrollsnapchange](Web-API-Window-scrollsnapchange_event--c370def997.md) *[experimental]*
  - : Fired on the scroll container at the end of a scrolling operation when a new scroll snap target has been selected.
- [scrollsnapchanging](Web-API-Window-scrollsnapchanging_event--2b1f8245a8.md) *[experimental]*
  - : Fired on the scroll container when the browser determines a new scroll snap target is pending, i.e., it will be selected when the current scroll gesture ends.

### Deprecated events

- [orientationchange](https://developer.mozilla.org/en-US/docs/Web/API/Window/orientationchange_event) *[deprecated]*
  - : Fired when the orientation of the device has changed.
- [vrdisplayactivate](https://developer.mozilla.org/en-US/docs/Web/API/Window/vrdisplayactivate_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Fired when a display is able to be presented to.
- [vrdisplayconnect](https://developer.mozilla.org/en-US/docs/Web/API/Window/vrdisplayconnect_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Fired when a compatible VR device has been connected to the computer.
- [vrdisplaydisconnect](https://developer.mozilla.org/en-US/docs/Web/API/Window/vrdisplaydisconnect_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Fired when a compatible VR device has been disconnected from the computer.
- [vrdisplaydeactivate](https://developer.mozilla.org/en-US/docs/Web/API/Window/vrdisplaydeactivate_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Fired when a display can no longer be presented to.
- [vrdisplaypresentchange](https://developer.mozilla.org/en-US/docs/Web/API/Window/vrdisplaypresentchange_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Fired when the presenting state of a VR device changes — i.e., goes from presenting to not presenting, or vice versa.

### Bubbled events

Not all events that bubble can reach the `Window` object. Only the following do and can be listened for on the `Window` object:

- `abort`
- [auxclick](Web-API-Element-auxclick_event--7020df6a04.md)
- [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md)
- [beforematch](Web-API-Element-beforematch_event--46add40223.md)
- [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md)
- `cancel`
- [canplay](Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md)
- [canplaythrough](Web-API-HTMLMediaElement-canplaythrough_event--534907153e.md)
- [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md)
- [click](Web-API-Element-click_event--d744aafd10.md)
- [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event)
- [contextlost](Web-API-HTMLCanvasElement-contextlost_event--9ee1931aca.md)
- [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md)
- [contextrestored](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextrestored_event)
- [copy](Web-API-Element-copy_event--b579bdcbbe.md)
- [cuechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/cuechange_event)
- [cut](Web-API-Element-cut_event--3d7cac706c.md)
- [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
- [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md)
- [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event)
- [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md)
- [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md)
- [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md)
- [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event)
- [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md)
- [durationchange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/durationchange_event)
- [emptied](Web-API-HTMLMediaElement-emptied_event--cf3901fa21.md)
- [ended](Web-API-HTMLMediaElement-ended_event--ad97f45207.md)
- [formdata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/formdata_event)
- [input](Web-API-Element-input_event--250b05ab6d.md)
- [invalid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/invalid_event)
- [keydown](Web-API-Element-keydown_event--7523c4fd47.md)
- [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event)
- [keyup](Web-API-Element-keyup_event--239c5a6572.md)
- [loadeddata](Web-API-HTMLMediaElement-loadeddata_event--a66056d103.md)
- [loadedmetadata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event)
- [loadstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadstart_event)
- [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md)
- [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md)
- [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)
- [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md)
- [mouseout](Web-API-Element-mouseout_event--32527dfa98.md)
- [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)
- [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
- [paste](Web-API-Element-paste_event--3cf3d98454.md)
- [pause](Web-API-HTMLMediaElement-pause_event--860dcc798f.md)
- [play](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play_event)
- [playing](Web-API-HTMLMediaElement-playing_event--35065d55ac.md)
- [progress](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/progress_event)
- [ratechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/ratechange_event)
- [reset](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset_event)
- [scrollend](Web-API-Element-scrollend_event--69da7c7414.md)
- [securitypolicyviolation](Web-API-Element-securitypolicyviolation_event--03997ae713.md)
- [seeked](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeked_event)
- [seeking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeking_event)
- [select](https://developer.mozilla.org/en-US/docs/Web/API/Element/select_event)
- [slotchange](Web-API-HTMLSlotElement-slotchange_event--2bd37bf471.md)
- [stalled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/stalled_event)
- [submit](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md)
- [suspend](Web-API-HTMLMediaElement-suspend_event--cb78db597b.md)
- [timeupdate](Web-API-HTMLMediaElement-timeupdate_event--f8a9417a17.md)
- [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md)
- [volumechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volumechange_event)
- [waiting](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waiting_event)
- [wheel](Web-API-Element-wheel_event--4e1097ed75.md)

## Interfaces

See [DOM Reference](Web-API-Document_Object_Model--aeb1a18583.md).

## Listening for events on Window

HTML elements have three ways to listen for events:

- Add an event listener to the element using the [EventTarget.addEventListener](Web-API-EventTarget-addEventListener--62919e8c7d.md) method.
- Assign an event handler to the element's `oneventname` property in JavaScript.
- Add an `on`-prefixed attribute to the element in the HTML.

To listen for events on `Window` objects, in general, you can only use the first two methods, because `Window` has no corresponding HTML element. However, there's a specific group of events whose listeners can be added to the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) (or the deprecated [frameset](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frameset)) element that's owned by the `Window`'s document, using the second or third methods. These events are:

- `afterprint`
- `beforeprint`
- `beforeunload`
- `blur`
- `error`
- `focus`
- `hashchange`
- `languagechange`
- `load`
- `message`
- `messageerror`
- `offline`
- `online`
- `pagehide`
- `pagereveal`
- `pageshow`
- `pageswap`
- `popstate`
- `rejectionhandled`
- `resize`
- `scroll`
- `storage`
- `unhandledrejection`
- `unload`

This means the following are strictly equivalent:

```js
window.onresize = (e) => console.log(e.currentTarget);
document.body.onresize = (e) => console.log(e.currentTarget);
```

```html
<body onresize="console.log(event.currentTarget)"></body>
```

In all three cases, you see the `Window` object logged as `currentTarget`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window)
