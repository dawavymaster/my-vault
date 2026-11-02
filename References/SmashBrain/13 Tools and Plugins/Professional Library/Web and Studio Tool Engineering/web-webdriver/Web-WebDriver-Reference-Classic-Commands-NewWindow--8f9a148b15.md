---
title: MDN — New Window
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/NewWindow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27f99f237b9474e3ff927e10b97208b548ff31a62079ac21f9e897472081febf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — New Window

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [DELETE request method](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Close Window](Web-WebDriver-Reference-Classic-Commands-CloseWindow--94e2900acc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/NewWindow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/newwindow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/newwindow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.NewWindow`

## Reference text

The _New Window_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API opens a new top-level browsing context of type _window_ or _tab_, and returns with a dictionary containing the _handle_ of the new [WebWindow](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebWindow) and its created _type_. If the requested _type_ cannot be created by the browser, the alternative type will be tried to create.

## Syntax

| Method                                                  | URI template                       |
| ------------------------------------------------------- | ---------------------------------- |
| [`POST`](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) | `/session/{session id}/window/new` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Payload

The input is an object:

- `type`
  - : Requested type of top-level browsing context.

### Response

The response payload is an object:

- handle
  - : The handle of the new [WebWindow](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebWindow).
- type
  - : The created type of top-level browsing context.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`no such window`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/NoSuchWindow)
  - : If the [`window`](../web-api/Web-API-Window--0813be973f.md) has been closed.
- [`unexpected alert open`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnexpectedAlertOpen)
  - : A user prompt, such as [`window.alert`](../web-api/Web-API-Window-alert--b0356be752.md), blocks execution of command until it is dealt with.
- [`unsupported operation`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnsupportedOperation)
  - : The driver or browser doesn't support the command for some reason (e.g., when it is not possible to create a new tab or window).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/NewWindow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/NewWindow)

## See also

- [Close Window](Web-WebDriver-Reference-Classic-Commands-CloseWindow--94e2900acc.md) command
