---
title: 'MDN — Element: requestFullscreen() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/requestFullscreen
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33085c8d6982534fee7749d593e93a104a429d60de58d7f9c77de6da22336ae2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1459
---

# MDN — Element: requestFullscreen() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: exitFullscreen() method](Web-API-Document-exitFullscreen--db4854b362.md) · [Document: fullscreenElement property](Web-API-Document-fullscreenElement--0e4792070c.md) · [Document: fullscreenchange event](Web-API-Document-fullscreenchange_event--2036945d62.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestFullscreen) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/requestfullscreen/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/requestfullscreen/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.requestFullscreen`

## Reference text

The **`requestFullscreen()`** method of the [Element](Web-API-Element--269bf6482f.md) interface issues an asynchronous request to display the element in fullscreen mode.

## Syntax

```js-nolint
requestFullscreen()
requestFullscreen(options)
```

### Parameters

- `options` *[optional]*
  - : An object that controls the behavior of the transition to fullscreen mode.
    The available options are:
    - `keyboardLock` *[optional]*
      - : Controls the selected keyboard lock mode.
        - `"none"`
          - : No keyboard lock is applied.
            This is the default mode.
        - `"browser"`
          - : Browser keyboard lock mode is applied.
            In this mode, the browser forwards keyboard events to the application that would normally be handled by browser or system code.
            Applications should intercept events for the keys and key combinations they want to use, and call [`preventDefault()`](Web-API-Event-preventDefault--09dc14c50e.md) to cancel any default actions.

            Note that some browsers may disable the default action for some keys, such as the key that is normally used to exit fullscreen mode; this is not guaranteed, so you should always call `preventDefault()`.
            Browsers are also encouraged to provide a mechanism to exit fullscreen mode with keyboard lock.

            For more information see the [Keyboard locking](#keyboard_locking) section below.

    - `navigationUI` *[optional]*
      - : Controls whether or not to show navigation UI while the element is in fullscreen mode.
        The default value is `"auto"`, which indicates that the browser should decide what to do.
        - `"hide"`
          - : The browser's navigation interface will be hidden and the entire dimensions of the screen will be allocated to the display of the element.
        - `"show"`
          - : The browser will present page navigation controls and possibly other user interface; the dimensions of the element (and the perceived size of the screen) will be clamped to leave room for this user interface.
        - `"auto"`
          - : The browser will choose which of the above settings to apply.
            This is the default value.
    - `screen` *[optional]* *[experimental]*
      - : Specifies on which screen you want to put the element in fullscreen mode.
        This takes a [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) object as a value, representing the chosen screen.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is resolved with a value of `undefined` when the transition to full screen is complete, or rejects with an exception.

### Exceptions

On error the returned `Promise` rejects with one of the following values:

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The `TypeError` exception may be delivered in any of the following situations:
    - The document containing the element isn't fully active; that is, it's not the current active document.
    - The element is not contained by a document.
    - The element is not permitted to use the `fullscreen` feature, either because of [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) configuration or other access control features.
    - The element and its document are the same node.
    - The element is a [popover](Web-API-Popover_API--416c138a35.md) that is already being shown via [HTMLElement.showPopover()](Web-API-HTMLElement-showPopover--9377b18059.md).

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The passed `options.keyboardLock` parameter is not supported by the browser.

## Description

The **`requestFullscreen()`** method issues an asynchronous request to display the element in fullscreen mode.

The method requires permission.

- If permission to enter fullscreen mode is granted, the returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) will resolve and the element will receive a [fullscreenchange](Web-API-Element-fullscreenchange_event--126e930cea.md) event to let it know that it's now in fullscreen mode.
- If permission is denied, the promise is rejected and the element receives a [fullscreenerror](https://developer.mozilla.org/en-US/docs/Web/API/Element/fullscreenerror_event) event instead.

If the element has been detached from the original document, then the document receives these events instead.

### Compatible elements

An element that you wish to place into fullscreen mode has to meet a small number of simple requirements:

- It must be one of the standard HTML elements or [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) or [math](../web-mathml/Web-MathML-Reference-Element-math--38be113c29.md).
- It is _not_ a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element.
- It must either be located within the top-level document or in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) which has the [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute applied to it.

Additionally, any set [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) must allow the use of the `fullscreen` feature.

### Detecting fullscreen activation

You can determine whether or not your attempt to switch to fullscreen mode is successful by using the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by `requestFullscreen()`, as seen in the [examples](#examples) below.

To learn when other code has toggled fullscreen mode on and off, you should establish listeners for the [fullscreenchange](Web-API-Document-fullscreenchange_event--2036945d62.md) event on the [Document](Web-API-Document--50ea3a2869.md).
It's also important to listen for `fullscreenchange` to be aware when, for example, the user manually toggles fullscreen mode, or when the user switches applications, causing your application to temporarily exit fullscreen mode.

### Keyboard locking

Keyboard locking allows a fullscreen application to intercept and handle some keys and key combinations that would otherwise be exclusively handled by the browser or the underlying OS.
This can improve the user experience for games, for example, by allowing the <kbd>Esc</kbd> key to be used as a menu key instead of exiting fullscreen mode.
It can also be useful for applications such as remote desktop control, where you want almost all key events to be forwarded to the remote computer.

The keyboard lock is activated by passing a keyboard lock mode value of `"browser"` to the [`options.keyboardLock`](#keyboardlock) parameter when activating fullscreen mode.
When keyboard lock is active in fullscreen mode the browser will redirect "many more" keyboard events to the application — the precise set of keys is browser dependent.
The web application should handle the event by first calling [`preventDefault()`](Web-API-Event-preventDefault--09dc14c50e.md) to cancel its default action.
Some key combinations are used for system control or have privacy risks, and hence cannot be intercepted and disabled using this mechanism (for example, <kbd>Ctrl+Alt+Delete</kbd> on Windows).

Note that some browsers always disable the default action for the <kbd>Esc</kbd> key when in keyboard lock, so that pressing it doesn't automatically exit fullscreen mode.
However, as this is not guaranteed, you will still need to call `preventDefault()` to stop <kbd>Esc</kbd> key presses from exiting fullscreen mode.
More generally, you can't assume that the default action for any keyboard event is disabled by default.

Browsers are expected to provide an alternative mechanism for exiting fullscreen mode when keyboard lock is enabled.
Most browsers use the <kbd>Esc</kbd> key to exit normal fullscreen mode, and a long-press <kbd>Esc</kbd> key to exit keyboard lock.
The keyboard lock is disabled when the browser exits fullscreen mode.

### Security considerations

[Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required.
The user has to interact with the page or a UI element in order for this feature to work.

Fullscreen mode is controlled by the [Permissions-Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) directive [fullscreen](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-fullscreen--65ab8fe66d.md).

The default allowlist for `screen-wake-lock` is `self`.
This allows fullscreen usage in same-origin nested frames but prevents them in third-party content.
Third-party usage can be enabled by the server first setting the `Permissions-Policy` header to grant permission to a particular third-party origin.

```http
Permissions-Policy: fullscreen=(self b.example.com)
```

Then the `allow="fullscreen"` attribute must be added to the frame container element for sources from that origin:

```html
<iframe src="https://b.example.com" allow="fullscreen"></iframe>
```

The [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) `fullscreen` permission can be used to test whether access to use the mode is `granted`, `denied` or `prompt` (requires user acknowledgement of a prompt).

## Examples

### Requesting fullscreen mode

This example toggles the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element in and out of fullscreen mode when the <kbd>Enter</kbd> or <kbd>Shift</kbd> + <kbd>F</kbd> keys are pressed.
The script checks whether the document is currently in fullscreen using [document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md).
If the document is in fullscreen, it calls [document.exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md) to exit.
Otherwise, it calls `requestFullscreen()` on the `<video>` element:

```js
const video = document.querySelector("video");

document.addEventListener("keydown", (event) => {
  // Note that "F" is case-sensitive (uppercase):
  if (event.key === "Enter" || event.key === "F") {
    // Check if we're in fullscreen mode
    if (document.fullscreenElement) {
      document.exitFullscreen();
      return;
    }
    // Otherwise enter fullscreen mode
    video.requestFullscreen().catch((err) => {
      console.error(`Error enabling fullscreen: ${err.message}`);
    });
  }
});
```

```html
<p>
  The video element below shows a time-lapse of a flower blooming. You can
  toggle fullscreen on and off using <kbd>Enter</kbd> or <kbd>Shift</kbd> +
  <kbd>F</kbd> (uppercase "F"). The embedded document needs to have
  <a
    href="https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event">
    focus
  </a>
  for the example to work.
</p>

<video controls loop src="/shared-assets/videos/flower.mp4" width="420"></video>
```

```css hidden
body {
  font-family:
    "Benton Sans", "Helvetica Neue", "Helvetica", "Arial", sans-serif;
  margin: 2em;
}

video::backdrop {
  background-color: #444488;
}
button {
  display: block;
}
kbd {
  border: 2px solid #cdcdcd;
  border-radius: 3px;
  box-shadow: inset 0 -1px 0 0 #cdcdcd;
  font-size: 0.825rem;
  padding: 0.25rem;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestFullscreen)

### Using keyboard lock

This example is almost the same as the previous example, except that we request that fullscreen is opened with keyboard lock.

#### JavaScript

```js hidden
const video = document.querySelector("video");
```

The modified key event listener code is shown below.

The first difference is that we handle the event for the <kbd>Esc</kbd> key in fullscreen mode, calling `event.preventDefault()` to disable the default action (which would be to exit fullscreen mode).

As before we call `requestFullscreen()` if <kbd>Enter</kbd> or <kbd>Shift+F</kbd> are pressed when not in fullscreen mode.
However in this case we pass the `keyboardLock` option with the value `"browser"`.

```js
document.addEventListener("keydown", (event) => {
  // Check if we're in fullscreen mode
  if (document.fullscreenElement) {
    // Cancel exiting via the Escape key
    if (event.key === "Escape") {
      event.preventDefault();
      // Do whatever else you might want to do when escape is pressed
    }
  } else if (event.key === "Enter" || event.key === "F") {
    // Open full screen if Enter or F is pressed and not already fullscreen.
    // Note that "F" is case-sensitive (uppercase).
    video.requestFullscreen({ keyboardLock: "browser" }).catch((err) => {
      console.error(`Error enabling fullscreen: ${err.message}`);
    });
  }
});
```

```html hidden
<p>
  The video element below shows a time-lapse of a flower blooming. You can
  toggle fullscreen on and off using <kbd>Enter</kbd> or
  <kbd>Shift+F</kbd> (uppercase "F"). The embedded document needs to have
  <a
    href="https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event">
    focus
  </a>
  for the example to work.
</p>

<video controls loop src="/shared-assets/videos/flower.mp4" width="420"></video>
```

```css hidden
body {
  font-family:
    "Benton Sans", "Helvetica Neue", "Helvetica", "Arial", sans-serif;
  margin: 2em;
}

video::backdrop {
  background-color: #444488;
}
button {
  display: block;
}
kbd {
  border: 2px solid #cdcdcd;
  border-radius: 3px;
  box-shadow: inset 0 -1px 0 0 #cdcdcd;
  font-size: 0.825rem;
  padding: 0.25rem;
}
```

#### Results

Select the frame and press <kbd>Shift+F</kbd>.
When the page displays full frame, note the temporary notification at the top of the page that explains how to exit fullscreen mode.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestFullscreen)

### Using navigationUI

In this example, the entire document is placed into fullscreen mode by calling `requestFullscreen()` on the document's [Document.documentElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentElement), which is the document's root [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element.

```js
let elem = document.documentElement;

elem
  .requestFullscreen({ navigationUI: "show" })
  .then(() => {})
  .catch((err) => {
    alert(
      `An error occurred while trying to switch into fullscreen mode: ${err.message} (${err.name})`,
    );
  });
```

The promise's resolve handler does nothing, but if the promise is rejected, an error message is displayed by calling [alert()](Web-API-Window-alert--b0356be752.md).

### Using the screen option

If you wanted to make the element fullscreen on the primary OS screen, you could use code like the following:

```js
try {
  const primaryScreen = (await getScreenDetails()).screens.find(
    (screen) => screen.isPrimary,
  );
  await document.body.requestFullscreen({ screen: primaryScreen });
} catch (err) {
  console.error(err.name, err.message);
}
```

The [Window.getScreenDetails()](Web-API-Window-getScreenDetails--7beb471ca5.md) method is used to retrieve the [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) object for the current device, which contains [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) objects representing the different available screens.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestFullscreen)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestFullscreen)

## See also

- [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md)
- [Document.exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md)
- [Document.fullscreen](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreen)
- [Document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md)
- [:fullscreen](../web-css/Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md)
- [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
