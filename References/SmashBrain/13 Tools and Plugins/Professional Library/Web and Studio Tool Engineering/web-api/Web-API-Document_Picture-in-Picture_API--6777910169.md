---
title: MDN — Document Picture-in-Picture API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document_Picture-in-Picture_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5f10571cd3522a450d72696c086cd4bda6d92e7cfe6c0d67b3eee36f0bcf0564
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 950
---

# MDN — Document Picture-in-Picture API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DocumentPictureInPicture: requestWindow() method](Web-API-DocumentPictureInPicture-requestWindow--3488034885.md) · [Using the Document Picture-in-Picture API](Web-API-Document_Picture-in-Picture_API-Using--54ec14fbed.md) · [MediaSession: setActionHandler() method](Web-API-MediaSession-setActionHandler--a353f1496b.md) · [Picture-in-Picture API](Web-API-Picture-in-Picture_API--962b0300bc.md) · [Window](Web-API-Window--0813be973f.md) · [Window: close() method](Web-API-Window-close--4a24a51c44.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document_Picture-in-Picture_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document_picture-in-picture_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document_picture-in-picture_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Window.documentPictureInPicture`

## Reference text

[MDN DefaultAPISidebar — Document Picture-in-Picture API](https://developer.mozilla.org/en-US/docs/Web/API/Document_Picture-in-Picture_API)*[secure context required]*

The **Document Picture-in-Picture API** makes it possible to open an always-on-top window that can be populated with arbitrary HTML content — for example a video with custom controls or a set of streams showing the participants of a video conference call. It extends the earlier [Picture-in-Picture API for `<video>`](Web-API-Picture-in-Picture_API--962b0300bc.md), which specifically enables an HTML [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element to be put into an always-on-top window.

## Concepts and usage

It is often helpful to have a different window available to a web app in addition to the main window in which the app is running. You might want to browse other windows while keeping specific app content in view, or you might want to give that content its own space while keeping the main app window freed up to display other content. You could handle this by just opening a regular new browser window, but this has two major issues:

1. You have to handle sharing of state information between the two windows.
2. The additional app window doesn't always stay on top, and can therefore get hidden by other windows.

To solve these problems, web browsers have introduced APIs allowing apps to spawn an always-on-top window that is part of the same session. The first recognized use case was keeping video content playing in a separate window so that the user can continue to consume it while looking at other content. This is handled using the [Picture-in-Picture API for `<video>`](Web-API-Picture-in-Picture_API--962b0300bc.md), which is directly used on a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element to place it into the separate window.

However, this API has been found to be somewhat limiting — you can only put a single `<video>` element into the always-on-top window, with minimal browser-generated controls. To provide more flexibility, the **Document Picture-in-Picture API** has been introduced. This allows _any_ content to be placed in the always-on-top window for a wide range of use cases, including:

- An always-on-top custom video player showing one or multiple videos with custom controls and styling.
- A video conferencing system that allows the user to always see the other participant's streams, plus controls for presenting content, muting, ending calls, etc.
- Always-visible productivity tools such as timers, notes, to-do lists, messenger tools, etc.
- A separate window in which to keep additional content while the main app window is kept free of clutter. For example, you might have an action or roleplaying game running where you want to show the game controls, instructions, or lore in an additional window, keeping the main window free for displaying the game locations and map.

### How does it work?

A new [DocumentPictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture) object instance representing the always-on-top Picture-in-Picture window for the current document context is available via [Window.documentPictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/Window/documentPictureInPicture). The Picture-in-Picture window is opened by calling the [DocumentPictureInPicture.requestWindow()](Web-API-DocumentPictureInPicture-requestWindow--3488034885.md) method, which returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with the window's own [Window](Web-API-Window--0813be973f.md) object.

The Picture-in-Picture window is similar to a blank same-origin window opened via [Window.open()](Web-API-Window-open--d2ca9b46c1.md), with some differences:

- The Picture-in-Picture window floats on top of other windows.
- The Picture-in-Picture window never outlives the opening window.
- The Picture-in-Picture window cannot be navigated.
- The Picture-in-Picture window position cannot be set by the website.
- The Picture-in-Picture window is limited to one per browser tab at a time, with the user agent potentially further restricting the global number of Picture-in-Picture windows open.

Apart from that, you can manipulate the Picture-in-Picture window's `Window` instance however you want, for example appending the content you want to display there onto its DOM, and copying stylesheets to it so that the appended content will be styled the same way as when it is in the main window. You can also close the Picture-in-Picture window (by clicking the browser-provided control, or by running [Window.close()](Web-API-Window-close--4a24a51c44.md) on it), and then react to it closing using the standard [`pagehide`](Web-API-Window-pagehide_event--1f4c21f66a.md). When it closes, you'll want to put the content it was showing back into the main app window.

See [Using the Document Picture-in-Picture API](Web-API-Document_Picture-in-Picture_API-Using--54ec14fbed.md) for a detailed usage guide.

> [!NOTE]
> You can run code when the always-on-top window is programmatically opened, using the [enter](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture/enter_event) event. However, this event isn't fired when the browser itself (rather than your code) triggers moving content into the always-on-top window. This can occur, for example, due to the content being occluded, by the displayed tab being switched, or by the user selecting a "picture-in-picture" option from some relevant content's context menu or the browser chrome.
>
> To run code in response to such actions, set up a media session action handler using [MediaSession.setActionHandler()](Web-API-MediaSession-setActionHandler--a353f1496b.md) with a `type` of `enterpictureinpicture`.

## Interfaces

- [DocumentPictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture)
  - : The entry point for creating and handling document Picture-in-Picture windows.
- [DocumentPictureInPictureEvent](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPictureEvent)
  - : Event object for the [enter](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture/enter_event) event, which fires when the Picture-in-Picture window is opened.

## Extensions to other interfaces

- [Window.documentPictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/Window/documentPictureInPicture)
  - : Returns a reference to the [DocumentPictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture) object for the current document context.

## CSS additions

- [display-mode](../web-css/Web-CSS-Reference-At-rules--media-display-mode--afb195e286.md), the `picture-in-picture` value
  - : A [CSS](../web-css/Web-CSS--2f6ea8623d.md) [media feature](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) value that allows developers to apply CSS to a document based on whether it is being displayed in Picture-in-Picture mode.

## Examples

See [Document Picture-in-Picture API Example](https://mdn.github.io/dom-examples/document-picture-in-picture/) for a full working demo (see the full [source code](https://github.com/mdn/dom-examples/tree/main/document-picture-in-picture) also).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document_Picture-in-Picture_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document_Picture-in-Picture_API)

## See also

- [Picture-in-Picture API](Web-API-Picture-in-Picture_API--962b0300bc.md)
