---
title: MDN — Set Window Rect
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/SetWindowRect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 479170f0535c8d8738145c9fba695411d0be5332db1f5bf7532c2ffac7f4427b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 927
---

# MDN — Set Window Rect

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Window: moveTo() method](../web-api/Web-API-Window-moveTo--66ecb34814.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Close Window](Web-WebDriver-Reference-Classic-Commands-CloseWindow--94e2900acc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/SetWindowRect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/setwindowrect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/setwindowrect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.SetWindowRect`

## Reference text

The _Set Window Rect_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API alters the size and position of the operating system window associated with the current [`window`](../web-api/Web-API-Window--0813be973f.md). The command acts as the setter of [Get Window Rect](Web-WebDriver-Reference-Classic-Commands-GetWindowRect--8831437d93.md), which return object you can pass directly as this command's payload.

Certain subsets of devices do not support setting the window dimensions or its position. In these configurations, the command will return an [`unsupported operation`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnsupportedOperation) error. To avoid running into situations where calling this might error, it is possible to call it conditionally on whether the [`setWindowRect` capability](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Capabilities/setWindowRect) is set to true for the session.

Setting the window rect takes `x`, `y`, `width`, and `height` as input. All the fields are optional, e.g., the command may be called with an empty object, and in this case it will act as a no-op. To set the position both of `x` and `y` are required, and correspondingly both `width` and `height` are required for altering the window's dimensions.

When setting the width or height, it is not guaranteed that the resulting window size will exactly match that which was requested. The driver is expected to clamp values that are larger than the physical screen dimensions, or smaller than the minimum window size. Some drivers may also have other limitations such as not being able to resize in single-pixel increments. For this reason, the returned `width` and `height` might not exactly match [`Window.outerWidth`](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerWidth) and [`Window.outerHeight`](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerHeight).

Setting the window's position is similar in nature to calling [`Window.moveTo(x, y)`](../web-api/Web-API-Window-moveTo--66ecb34814.md), but differences itself by bypassing security restrictions related to window manipulation.

The Set Window Rect command is blocking.

## Syntax

| Method                                              | URI template                        |
| --------------------------------------------------- | ----------------------------------- |
| [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) | `/session/{session id}/window/rect` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Payload

The input is a [`WindowRect`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WindowRect) object:

- `x`
  - : Horizontal position of the [`window`](../web-api/Web-API-Window--0813be973f.md), which equivalent to [`Window.screenX`](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenX). Must be a number in the −(2^31) to 2^31 − 1 range, null, or undefined.

- `y`
  - : Vertical position of the [`window`](../web-api/Web-API-Window--0813be973f.md), which is equivalent to [`Window.screenY`](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenY). Must be a number in the −(2^31) to 2^31 − 1 range, null, or undefined.
- `width`
  - : Outer width of the [`window`](../web-api/Web-API-Window--0813be973f.md), which is equivalent to [`Window.outerWidth`](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerWidth). Must be a number in the 0 to 2^31 − 1 range, null, or undefined.
- `height`
  - : Outer width of the [`window`](../web-api/Web-API-Window--0813be973f.md), which is equivalent to [`Window.outerHeight`](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerHeight). Must be a number in the 0 to 2^31 − 1 range, null, or undefined.

### Response

The response payload is a [`WindowRect`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebWindow):

- `x`
  - : Horizontal position of the operating system window associated with [`window`](../web-api/Web-API-Window--0813be973f.md), equivalent to [`Window.screenX`](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenX).
- `y`
  - : Vertical position of the operating system window associated with [`window`](../web-api/Web-API-Window--0813be973f.md), equivalent to [`Window.screenY`](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenY).
- `width`
  - : Width of outer bounds of the operating system window associated with [`window`](../web-api/Web-API-Window--0813be973f.md), equivalent to [`Window.outerWidth`](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerWidth).
- `height`
  - : Height of the outer bounds of the operating system window associated with [`window`](../web-api/Web-API-Window--0813be973f.md), equivalent to [`Window.outerHeight`](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerHeight).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : If any of the fields in the [`WindowRect`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WindowRect) payload object do not meet the type or bounds constraints, or if only one of the `x`/`y` pair or `width`/`height` pair fields are specified.
- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`no such window`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/NoSuchWindow)
  - : If the [`window`](../web-api/Web-API-Window--0813be973f.md) has been closed.
- [`unexpected alert open`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnexpectedAlertOpen)
  - : A user prompt, such as [`window.alert`](../web-api/Web-API-Window-alert--b0356be752.md), blocks execution of command until it is dealt with.
- [`unsupported operation`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnsupportedOperation)
  - : If the driver does not support altering the window's size or position. This is usually the case on mobile devices, where the browser has a set dimension and cannot be moved around on the screen.

    You can inspect the [`setWindowRect` capability](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Capabilities/setWindowRect) to tell if the device supports this command.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/SetWindowRect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/SetWindowRect)

## See also

- [`WebWindow`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebWindow) object
- Associated commands:
  - [Get Window Rect](Web-WebDriver-Reference-Classic-Commands-GetWindowRect--8831437d93.md)
  - [Get Window Handle](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/GetWindowHandle)
  - [Get Window Handles](Web-WebDriver-Reference-Classic-Commands-GetWindowHandles--7d7f24784a.md)
  - [Close Window](Web-WebDriver-Reference-Classic-Commands-CloseWindow--94e2900acc.md)
