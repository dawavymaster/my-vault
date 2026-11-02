---
title: MDN — Get Window Rect
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetWindowRect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 447c90433b3d0c240bd98f07c526f65a1e28178d9686fb7593e62bed6c1692b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 388
---

# MDN — Get Window Rect

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Close Window](Web-WebDriver-Reference-Classic-Commands-CloseWindow--94e2900acc.md) · [Get Window Handles](Web-WebDriver-Reference-Classic-Commands-GetWindowHandles--7d7f24784a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetWindowRect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getwindowrect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getwindowrect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.GetWindowRect`

## Reference text

The _Get Window Rect_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API returns the size and position of the given [`WebElement`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement). Many [WebDriver clients](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Clients) present separate API methods for getting an element's location and dimensions, but as an optimization they both use this primitive.

The command operates on the currently selected window, and returns size and position of the operating system window. The returned [`WindowRect`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WindowRect) can be used as input for the [Set Window Rect](Web-WebDriver-Reference-Classic-Commands-SetWindowRect--4291dd9c54.md) command, which is for manipulating a window's position and dimensions.

## Syntax

| Method                                              | URI template                        |
| --------------------------------------------------- | ----------------------------------- |
| [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) | `/session/{session id}/window/rect` |

### URL parameters

- `session id`
  - : Identifier of the session.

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

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`unexpected alert open`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnexpectedAlertOpen)
  - : A user prompt, such as [`window.alert`](../web-api/Web-API-Window-alert--b0356be752.md), blocks execution of command until it is dealt with.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetWindowRect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetWindowRect)

## See also

- WebWindow
- Associated commands:
  - [Set Window Rect](Web-WebDriver-Reference-Classic-Commands-SetWindowRect--4291dd9c54.md)
  - [Get Window Handle](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/GetWindowHandle)
  - [Get Window Handles](Web-WebDriver-Reference-Classic-Commands-GetWindowHandles--7d7f24784a.md)
  - [Close Window](Web-WebDriver-Reference-Classic-Commands-CloseWindow--94e2900acc.md)
