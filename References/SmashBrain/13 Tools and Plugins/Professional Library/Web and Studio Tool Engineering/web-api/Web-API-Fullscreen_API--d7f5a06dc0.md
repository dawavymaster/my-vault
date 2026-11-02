---
title: MDN — Fullscreen API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77b6fc7a5731ae5957048934cd0602ef8a5ceb36053750968900d8333d78bed0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 703
---

# MDN — Fullscreen API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: exitFullscreen() method](Web-API-Document-exitFullscreen--db4854b362.md) · [Document: fullscreenElement property](Web-API-Document-fullscreenElement--0e4792070c.md) · [Document: fullscreenEnabled property](Web-API-Document-fullscreenEnabled--b261e985c1.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: fullscreenchange event](Web-API-Element-fullscreenchange_event--126e930cea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fullscreen_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fullscreen_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Document.fullscreenElement', 'api.Document.fullscreenEnabled', 'api.Document.exitFullscreen', 'api.Element.requestFullscreen']`

## Reference text

[MDN DefaultAPISidebar — Fullscreen API](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API)

The **Fullscreen API** adds methods to present a specific [Element](Web-API-Element--269bf6482f.md) (and its descendants) in fullscreen mode, and to exit fullscreen mode once it is no longer needed. This makes it possible to present desired content—such as an online game—using the user's entire screen, removing all browser user interface elements and other applications from the screen until fullscreen mode is shut off.

See the article [Guide to the Fullscreen API](Web-API-Fullscreen_API-Guide--435a2c4677.md) for details on how to use the API.

## Interfaces

_The Fullscreen API has no interfaces of its own. Instead, it augments several other interfaces to add the methods, properties, and event handlers needed to provide fullscreen functionality. These are listed in the following sections._

## Instance methods

The Fullscreen API adds methods to the [Document](Web-API-Document--50ea3a2869.md) and [Element](Web-API-Element--269bf6482f.md) interfaces to allow turning off and on fullscreen mode.

### Instance methods on the Document interface

- [Document.exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md)
  - : Requests that the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) switch from fullscreen mode back to windowed mode. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is resolved once fullscreen mode has been completely shut off.

### Instance methods on the Element interface

- [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md)
  - : Asks the user agent to place the specified element (and, by extension, its descendants) into fullscreen mode, removing all of the browser's UI elements as well as all other applications from the screen. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is resolved once fullscreen mode has been activated.

## Instance properties

- [Document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md) / [ShadowRoot.fullscreenElement](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/fullscreenElement)
  - : The `fullscreenElement` property tells you the [Element](Web-API-Element--269bf6482f.md) that's currently being displayed in fullscreen mode on the DOM (or shadow DOM). If this is `null`, the document (or shadow DOM) is not in fullscreen mode.
- [Document.fullscreenEnabled](Web-API-Document-fullscreenEnabled--b261e985c1.md)
  - : The `fullscreenEnabled` property tells you whether or not it is possible to engage fullscreen mode. This is `false` if fullscreen mode is not available for any reason (such as the `"fullscreen"` feature not being allowed, or fullscreen mode not being supported).

### Obsolete properties

- [Document.fullscreen](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreen) *[deprecated]*
  - : A Boolean value which is `true` if the document has an element currently being displayed in fullscreen mode; otherwise, this returns `false`.

    > [!NOTE]
    > Use the [fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md) property on the [Document](Web-API-Document--50ea3a2869.md) or [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) instead; if it's not `null`, then it's an [Element](Web-API-Element--269bf6482f.md) currently being displayed in fullscreen mode.

## Events

- [fullscreenchange](Web-API-Element-fullscreenchange_event--126e930cea.md)
  - : Sent to an [Element](Web-API-Element--269bf6482f.md) when it transitions into or out of fullscreen mode.
- [fullscreenerror](https://developer.mozilla.org/en-US/docs/Web/API/Element/fullscreenerror_event)
  - : Sent to an `Element` if an error occurs while attempting to switch it into or out of fullscreen mode.

## Controlling access

The availability of fullscreen mode can be controlled using a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md). The fullscreen mode feature is identified by the string `"fullscreen"`, with a default allowlist value of `"self"`, meaning that fullscreen mode is permitted in top-level document contexts, as well as to nested browsing contexts loaded from the same origin as the top-most document.

## Usage notes

Users can choose to exit fullscreen mode by pressing the <kbd>ESC</kbd> (or <kbd>F11</kbd>) key, rather than waiting for the site or app to programmatically do so. Make sure you provide, somewhere in your user interface, appropriate user interface elements that inform the user that this option is available to them.

> [!NOTE]
> Navigating to another page, changing tabs, or switching to another application using any application switcher (or <kbd>Alt</kbd>-<kbd>Tab</kbd>) will likewise exit fullscreen mode.

## Examples

### Simple fullscreen usage

In this example, a video is presented in a web page. Pressing the <kbd>Enter</kbd> key lets the user toggle between windowed and fullscreen presentation of the video.

[View Live Example](https://mdn.github.io/dom-examples/fullscreen-api/index.html)

#### Watching for the Enter key

When the page is loaded, this code is run to set up an event listener to watch for the <kbd>Enter</kbd> key.

```js
const video = document.getElementById("video");

// On pressing ENTER call toggleFullScreen method
document.addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    toggleFullScreen(video);
  }
});
```

#### Toggling fullscreen mode

This code is called by the event handler above when the user hits the <kbd>Enter</kbd> key.

```js
function toggleFullScreen(video) {
  if (!document.fullscreenElement) {
    // If the document is not in full screen mode
    // make the video full screen
    video.requestFullscreen();
  } else {
    // Otherwise exit the full screen
    document.exitFullscreen?.();
  }
}
```

This starts by looking at the value of the [document](Web-API-Document--50ea3a2869.md)'s `fullscreenElement` attribute. If the value is `null`, the document is currently in windowed mode, so we need to switch to fullscreen mode; otherwise, it's the element that's currently in fullscreen mode. Switching to fullscreen mode is done by calling [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md) on the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element.

If fullscreen mode is already active (`fullscreenElement` is not `null`), we call [exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md) on the `document` to shut off fullscreen mode.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API)

## See also

- [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md)
- [Document.exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md)
- [Document.fullscreen](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreen)
- [Document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md)
- [:fullscreen](../web-css/Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md), [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)
- [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
