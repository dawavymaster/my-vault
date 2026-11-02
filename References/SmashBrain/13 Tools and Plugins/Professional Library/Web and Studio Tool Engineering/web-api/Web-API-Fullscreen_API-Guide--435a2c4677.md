---
title: MDN — Guide to the Fullscreen API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API/Guide
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 23a3b4011ad3db55f49b4f98f97f01d8c1d47dae6d6923f0850e4ada891e5c55
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 708
---

# MDN — Guide to the Fullscreen API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: exitFullscreen() method](Web-API-Document-exitFullscreen--db4854b362.md) · [Document: fullscreenElement property](Web-API-Document-fullscreenElement--0e4792070c.md) · [Document: fullscreenEnabled property](Web-API-Document-fullscreenEnabled--b261e985c1.md) · [Document: fullscreenchange event](Web-API-Document-fullscreenchange_event--2036945d62.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API/Guide) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fullscreen_api/guide/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fullscreen_api/guide/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Fullscreen API](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API/Guide)

This article demonstrates how to use the [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md) to place a given element into fullscreen mode, as well as how to detect when the browser enters or exits fullscreen mode.

## Activating fullscreen mode

Given an element that you'd like to present in fullscreen mode (such as a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), for example), you can present it in fullscreen mode by calling its [requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md) method.

Let's consider this [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element:

```html
<video controls id="my-video">
  <source src="somevideo.webm" />
  <source src="somevideo.mp4" />
</video>
```

We can put that video into fullscreen mode as follows:

```js
const elem = document.getElementById("my-video");
if (elem.requestFullscreen) {
  elem.requestFullscreen();
}
```

This code checks for the existence of the `requestFullscreen()` method before calling it.

Once an element is in fullscreen mode, it is matched by [:fullscreen](../web-css/Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md), which gives it some default styles like taking up the entire screen. It is also placed in the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer).

If multiple elements are requested to be displayed in fullscreen mode, they all get matched by [:fullscreen](../web-css/Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md) and are all in the top layer. They stack on top each other, with more recently requested elements on top of older ones. The most recently requested element gets displayed and is returned by [Document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md).

### Notification

When fullscreen mode is successfully engaged, the document which contains the element receives a [fullscreenchange](Web-API-Element-fullscreenchange_event--126e930cea.md) event. When fullscreen mode is exited, the document again receives a [fullscreenchange](Web-API-Document-fullscreenchange_event--2036945d62.md) event. Note that the [fullscreenchange](Web-API-Document-fullscreenchange_event--2036945d62.md) event doesn't provide any information itself as to whether the document is entering or exiting fullscreen mode, but if the document has a non null [fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md), you know you're in fullscreen mode.

### When a fullscreen request fails

It's not guaranteed that you'll be able to switch into fullscreen mode. For example, [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements have the [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute in order to opt-in to allowing their content to be displayed in fullscreen mode. In addition, certain kinds of content, such as windowed plug-ins, cannot be presented in fullscreen mode. Attempting to put an element which can't be displayed in fullscreen mode (or the parent or descendant of such an element) won't work. Instead, the element which requested fullscreen will receive a `fullscreenerror` event. When a fullscreen request fails, Firefox will log an error message to the Web Console explaining why the request failed. In Chrome and newer versions of Opera however, no such warning is generated.

> [!NOTE]
> Fullscreen requests need to be called from within an event handler or otherwise they will be denied.

## Getting out of full screen mode

The user always has the ability to exit fullscreen mode of their own accord; see [Things your users want to know](#things_your_users_want_to_know). You can also do so programmatically by calling the [Document.exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md) method.

If there are multiple elements in fullscreen mode, calling `exitFullscreen()` only exits the topmost element, revealing the next element below it. Pressing <kbd>Esc</kbd> or <kbd>F11</kbd> exits all fullscreen elements.

## Other information

The [Document](Web-API-Document--50ea3a2869.md) provides some additional information that can be useful when developing fullscreen web applications:

- [Document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md) / [ShadowRoot.fullscreenElement](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/fullscreenElement)
  - : The `fullscreenElement` property tells you the [Element](Web-API-Element--269bf6482f.md) that's currently being displayed fullscreen. If this is non-null, the document (or shadow DOM) is in fullscreen mode. If this is null, the document (or shadow DOM) is not in fullscreen mode.
- [Document.fullscreenEnabled](Web-API-Document-fullscreenEnabled--b261e985c1.md)
  - : The `fullscreenEnabled` property tells you whether or not the document is currently in a state that would allow fullscreen mode to be requested.

### Viewport scaling in mobile browsers

Some mobile browsers while in fullscreen mode ignore viewport meta-tag settings and block user scaling; for example: a "pinch to zoom" gesture may not work on a page presented in fullscreen mode — even if, when not in fullscreen mode, the page can be scaled using pinch to zoom.

## Things your users want to know

You'll want to be sure to let your users know that they can press the <kbd>Esc</kbd> key (or <kbd>F11</kbd>) to exit fullscreen mode.

In addition, navigating to another page, changing tabs, or switching to another application (using, for example, <kbd>Alt</kbd>-<kbd>Tab</kbd>) while in fullscreen mode exits fullscreen mode as well.

## Example

The [mdn/dom-examples GitHub repo](https://github.com/mdn/) has a complete example of the Fullscreen API.

[Run the example](https://mdn.github.io/dom-examples/fullscreen-api/index.html) and [browse the source code](https://github.com/mdn/dom-examples/tree/main/fullscreen-api).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API/Guide)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API/Guide)

## See also

- [Using fullscreen mode](Web-API-Fullscreen_API--d7f5a06dc0.md)
- [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md)
- [Document.exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md)
- [Document.fullscreen](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreen)
- [Document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md)
- [:fullscreen](../web-css/Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md), [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)
- [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
