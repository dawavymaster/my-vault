---
title: MDN — HTMLBodyElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 702e09d4948f35f57e82756c3b3ef275df4365206cfd19fa320b89933780faef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 540
---

# MDN — HTMLBodyElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [Navigator: onLine property](Web-API-Navigator-onLine--f81220a58e.md) · [Window](Web-API-Window--0813be973f.md) · [Window: beforeunload event](Web-API-Window-beforeunload_event--10b47428bf.md) · [Window: error event](Web-API-Window-error_event--178b7d1c10.md) · [Window: load event](Web-API-Window-load_event--2e859ee927.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbodyelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbodyelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLBodyElement`

## Reference text

The **`HTMLBodyElement`** interface provides special properties (beyond those inherited from the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface) for manipulating [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLBodyElement.aLink](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement/aLink) *[deprecated]*
  - : A string that represents the color of active hyperlinks.
- [HTMLBodyElement.background](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement/background) *[deprecated]*
  - : A string that represents the description of the location of the background image resource. Note that this is not a URI, though some older version of some browsers do expect it.
- [HTMLBodyElement.bgColor](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement/bgColor) *[deprecated]*
  - : A string that represents the background color for the document.
- [HTMLBodyElement.link](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement/link) *[deprecated]*
  - : A string that represents the color of unvisited links.
- [HTMLBodyElement.text](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement/text) *[deprecated]*
  - : A string that represents the foreground color of text.
- [HTMLBodyElement.vLink](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement/vLink) *[deprecated]*
  - : A string that represents the color of visited links.

## Instance methods

_No specific methods; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Event handlers

The [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) events are inherited.

The following [Window](Web-API-Window--0813be973f.md) `onXYZ` event handler properties are also available as aliases targeting the `window` object. However, it is advised to listen to them on the `window` object directly rather than on `HTMLBodyElement`.

> [!NOTE]
> Using `addEventListener()` on `HTMLBodyElement` will not work for the `onXYZ` event handlers listed below. Listen to the events on the [window](Web-API-Window--0813be973f.md) object instead.

- [HTMLBodyElement.onafterprint](https://developer.mozilla.org/en-US/docs/Web/API/window/afterprint_event)
  - : Fired after the associated document has started printing or the print preview has been closed.
- [HTMLBodyElement.onbeforeprint](https://developer.mozilla.org/en-US/docs/Web/API/window/beforeprint_event)
  - : Fired when the associated document is about to be printed or previewed for printing.
- [HTMLBodyElement.onbeforeunload](Web-API-Window-beforeunload_event--10b47428bf.md)
  - : Fired when the window, the document and its resources are about to be unloaded.
- [HTMLBodyElement.onblur](https://developer.mozilla.org/en-US/docs/Web/API/window/blur_event)
  - : Fired when the window loses focus.
- [HTMLBodyElement.onerror](Web-API-Window-error_event--178b7d1c10.md)
  - : Fired when an error occurs and bubbles up to the window.
- [HTMLBodyElement.onfocus](https://developer.mozilla.org/en-US/docs/Web/API/window/focus_event)
  - : Fired when the window gains focus.
- [HTMLBodyElement.ongamepadconnected](https://developer.mozilla.org/en-US/docs/Web/API/window/gamepadconnected_event)
  - : Fired when the browser detects that a gamepad has been connected or the first time a button/axis of the gamepad is used.
- [HTMLBodyElement.ongamepaddisconnected](https://developer.mozilla.org/en-US/docs/Web/API/window/gamepaddisconnected_event)
  - : Fired when the browser detects that a gamepad has been disconnected.
- [HTMLBodyElement.onhashchange](https://developer.mozilla.org/en-US/docs/Web/API/window/hashchange_event)
  - : Fired when the fragment identifier of the URL has changed (the part of the URL beginning with and following the `#` symbol).
- [HTMLBodyElement.onlanguagechange](https://developer.mozilla.org/en-US/docs/Web/API/window/languagechange_event)
  - : Fired when the user's preferred language changes.
- [HTMLBodyElement.onload](Web-API-Window-load_event--2e859ee927.md)
  - : Fired when the document has finished loading.
- [HTMLBodyElement.onmessage](https://developer.mozilla.org/en-US/docs/Web/API/window/message_event)
  - : Fired when the window receives a message, for example from a call to [`Window.postMessage()`](Web-API-Window-postMessage--9e3b12bb0e.md) from another browsing context.
- [HTMLBodyElement.onmessageerror](https://developer.mozilla.org/en-US/docs/Web/API/window/messageerror_event)
  - : Fired when the window receives a message that can't be deserialized.
- [HTMLBodyElement.onoffline](https://developer.mozilla.org/en-US/docs/Web/API/window/offline_event)
  - : Fired when the browser has lost access to the network and the value of [Navigator.onLine](Web-API-Navigator-onLine--f81220a58e.md) switches to `false`.
- [HTMLBodyElement.ononline](https://developer.mozilla.org/en-US/docs/Web/API/window/online_event)
  - : Fired when the browser has gained access to the network and the value of [Navigator.onLine](Web-API-Navigator-onLine--f81220a58e.md) switches to `true`.
- [HTMLBodyElement.onpagehide](Web-API-Window-pagehide_event--1f4c21f66a.md)
  - : Fired when the browser hides the current page in the process of presenting a different page from the session's history.
- [HTMLBodyElement.onpageshow](Web-API-Window-pageshow_event--99eb0c8d97.md)
  - : Fired when the browser displays the window's document due to navigation.
- [HTMLBodyElement.onpopstate](Web-API-Window-popstate_event--bf56a5c094.md)
  - : Fired when the active history entry changes while the user navigates the session history.
- [HTMLBodyElement.onrejectionhandled](Web-API-Window-rejectionhandled_event--fa40acfe81.md)
  - : Fired whenever a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected and the rejection has been handled.
- [HTMLBodyElement.onresize](Web-API-Window-resize_event--6c708211e3.md)
  - : Fired when the document view has been resized.
- [HTMLBodyElement.onscroll](https://developer.mozilla.org/en-US/docs/Web/API/window/scroll_event)
  - : Fired when the document view or an element has been scrolled.
- [HTMLBodyElement.onstorage](Web-API-Window-storage_event--fba021f5d4.md)
  - : Fired when a storage area (`localStorage`) has been modified in the context of another document.
- [HTMLBodyElement.onunhandledrejection](Web-API-Window-unhandledrejection_event--c6344442b7.md)
  - : Fired whenever a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected but the rejection was not handled.
- [HTMLBodyElement.onunload](Web-API-Window-unload_event--c3a1465529.md)
  - : Fired when the document is being unloaded.

Note that while `onblur`, `onerror`, `onfocus`, `onload`, `onresize`, and `onscroll` are available on any element, their meanings on the `<body>` element are not the same as on other elements. They listen for events on the `window` object instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBodyElement)

## See also

- HTML element implementing this interface: [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md)
