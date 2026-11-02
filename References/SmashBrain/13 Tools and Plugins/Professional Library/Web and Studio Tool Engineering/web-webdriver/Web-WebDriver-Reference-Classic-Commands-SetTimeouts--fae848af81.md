---
title: MDN — Set Timeouts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/SetTimeouts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 218b5767f9271f57d53c5237de4d4050e6380d6aee506ba775939c1d5549abb4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — Set Timeouts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [WebDriver classic timeouts](Web-WebDriver-Reference-Classic-Timeouts--b6c24c3e1a.md) · [`script timeout` error code](Web-WebDriver-Reference-Errors-ScriptTimeout--c3967c5e79.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/SetTimeouts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/settimeouts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/settimeouts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.SetTimeouts`

## Reference text

The _Set Timeouts_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API sets the timeouts associated with the current session. The [session timeout](Web-WebDriver-Reference-Classic-Timeouts--b6c24c3e1a.md) durations control such behavior as timeouts on [script injection](Web-WebDriver-Reference-Classic-Timeouts--b6c24c3e1a.md), [document navigation](Web-WebDriver-Reference-Classic-Timeouts--b6c24c3e1a.md), and [element retrieval](Web-WebDriver-Reference-Classic-Timeouts--b6c24c3e1a.md).

## Syntax

| Method                                               | URI template                     |
| ---------------------------------------------------- | -------------------------------- |
| [`POST`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) | `/session/{session id}/timeouts` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Payload

The input is a [`Timeouts`](Web-WebDriver-Reference-Classic-Timeouts--b6c24c3e1a.md) object:

- `implicit`
  - : Time in milliseconds to retry the [element location strategy](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement) when finding an element. This defaults to 0, meaning the strategy is run only once.
- `pageLoad`
  - : Time in milliseconds to wait for the document to finish loading. By default, WebDriver will wait five minutes (or 300,000 ms).
- `script`
  - : Scripts injected with [Execute Script](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/ExecuteScript) or [Execute Async Script](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/ExecuteAsyncScript) will run until they hit the script timeout duration, which is also given in milliseconds. The scripts will then be interrupted and a [`script timeout error`](Web-WebDriver-Reference-Errors-ScriptTimeout--c3967c5e79.md) will be returned. Defaults to 30 seconds (or 30,000 ms).

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/SetTimeouts)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/SetTimeouts)

## See also

- [`Timeouts`](Web-WebDriver-Reference-Classic-Timeouts--b6c24c3e1a.md) object
- [List of WebDriver commands](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands)
