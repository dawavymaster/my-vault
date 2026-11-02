---
title: 'MDN — Window: beforeunload event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 788a3405346b0baa669c7da14fcaed0d9293525c276b20fbe0a50b7e1f9e7986
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 728
---

# MDN — Window: beforeunload event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Sticky activation](../glossary/Glossary-Sticky_activation--10e69a4eca.md) · [Document: DOMContentLoaded event](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [Document: visibilitychange event](Web-API-Document-visibilitychange_event--5146f1b75c.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/beforeunload_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/beforeunload_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Window.beforeunload_event`

## Reference text

The **`beforeunload`** event is fired when the current window, contained document, and associated resources are about to be unloaded. The document is still visible and the event is still cancelable at this point.

The main use case for this event is to trigger a browser-generated confirmation dialog that asks users to confirm if they _really_ want to leave the page when they try to close or reload it, or navigate somewhere else. This is intended to help prevent loss of unsaved data.

The dialog can be triggered in the following ways:

- Calling the event object's [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) method.
- Setting the event object's [returnValue](https://developer.mozilla.org/en-US/docs/Web/API/BeforeUnloadEvent/returnValue) property to a non-empty string value or any other [truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy) value.
- Returning any truthy value from the event handler function, e.g., `return "string"`. Note that this only works when the function is attached via the `onbeforeunload` property, not the [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) method. This behavior is consistent across modern versions of Firefox, Safari, and Chrome.

The last two mechanisms are legacy features; best practice is to trigger the dialog by invoking `preventDefault()` on the event object, while also setting `returnValue` to support legacy cases.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("beforeunload", (event) => { })

onbeforeunload = (event) => { }
```

## Event type

A [BeforeUnloadEvent](https://developer.mozilla.org/en-US/docs/Web/API/BeforeUnloadEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

## Usage notes

To trigger the dialog being shown when the user closes or navigates the tab, a `beforeunload` event handler function should call [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) on the event object. You should note that modern implementations:

- Require [sticky activation](../glossary/Glossary-Sticky_activation--10e69a4eca.md) for the dialog to be displayed. In other words, the browser will only show the dialog box if the frame or any embedded frame receives a user gesture or user interaction. If the user has never interacted with the page, then there is no user data to save, so no legitimate use case for the dialog.
- Only show a generic browser-specified string in the displayed dialog. This cannot be controlled by the webpage code.

The `beforeunload` event suffers from some problems:

- It is not reliably fired, especially on mobile platforms. For example, the `beforeunload` event is not fired at all in the following scenario:
  1. A mobile user visits your page.
  2. The user then switches to a different app.
  3. Later, the user closes the browser from the app manager.

  > [!NOTE]
  > It is recommended to use the [visibilitychange](Web-API-Document-visibilitychange_event--5146f1b75c.md) event as a more reliable signal for automatic app state saving that gets around problems like the above. See [Don't lose user and app state, use Page Visibility](https://www.igvita.com/2015/11/20/dont-lose-user-and-app-state-use-page-visibility/) for more details.

- In Firefox, `beforeunload` is not compatible with the [back/forward cache](https://web.dev/articles/bfcache) (bfcache): that is, Firefox will not place pages in the bfcache if they have `beforeunload` listeners, and this is bad for performance.

It is therefore recommended that developers listen for `beforeunload` only when users have unsaved changes so that the dialog mentioned above can be used to warn them about impending data loss, and remove the listener again when it is not needed. Listening for `beforeunload` sparingly can minimize the effect on performance.

## Event handler aliases

In addition to the `Window` interface, the event handler property `onbeforeunload` is also available on the following targets:

- [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md)
- [HTMLFrameSetElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFrameSetElement)
- [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md)

## Examples

In the following example we have an HTML text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) to represent some data that could be changed and require saving:

```html
<input type="text" name="name" id="name" />
```

Our JavaScript attaches an [input](Web-API-Element-input_event--250b05ab6d.md) event listener to the `<input>` element that listens for changes in the inputted value. When the value is updated to a non-empty value, a `beforeunload` event listener is attached to the [Window](Web-API-Window--0813be973f.md) object.

If the value becomes an empty string again (i.e., the value is deleted), the `beforeunload` event listener is removed again — as mentioned above in the [Usage notes](#usage_notes), the listener should be removed when there is no unsaved data to warn about.

The `beforeunload` event handler function invokes `event.preventDefault()` to trigger the warning dialog when the user closes or navigates the tab. We have also included `event.returnValue = true` in the handler function so that any browsers that don't support the `event.preventDefault()` mechanism will still run the demo correctly.

```js
const beforeUnloadHandler = (event) => {
  // Recommended
  event.preventDefault();

  // Included for legacy support, e.g. Chrome/Edge < 119
  event.returnValue = true;
};

const nameInput = document.querySelector("#name");

nameInput.addEventListener("input", (event) => {
  if (event.target.value !== "") {
    window.addEventListener("beforeunload", beforeUnloadHandler);
  } else {
    window.removeEventListener("beforeunload", beforeUnloadHandler);
  }
});
```

When the `<input>` value is non-empty, if you try to close, navigate, or reload the page the browser displays the warning dialog. Try it out:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event)

## See also

- [BeforeUnloadEvent](https://developer.mozilla.org/en-US/docs/Web/API/BeforeUnloadEvent) interface
- Related events:
  - [DOMContentLoaded](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md)
  - [readystatechange](https://developer.mozilla.org/en-US/docs/Web/API/Document/readystatechange_event)
  - [load](Web-API-Window-load_event--2e859ee927.md)
  - [unload](Web-API-Window-unload_event--c3a1465529.md)
- [Page Lifecycle API](https://developer.chrome.com/docs/web-platform/page-lifecycle-api#developer-recommendations-for-each-state) provides more useful guidance on handling page lifecycle behavior in your web apps.
