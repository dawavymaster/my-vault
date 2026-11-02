---
title: MDN — Forward
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/Forward
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 96a4b2e1992f87c8c678ef405c40806ab33695f2d21ebfd4d476b3b8fd481058
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 218
---

# MDN — Forward

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Back](Web-WebDriver-Reference-Classic-Commands-Back--d73cfa07d2.md) · [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) · [Refresh](Web-WebDriver-Reference-Classic-Commands-Refresh--bc147616fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/Forward) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/forward/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/forward/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.Forward`

## Reference text

The _Forward_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API navigates to the next page in the browsing history. This is equivalent to clicking the browser's forward button or calling [History.forward()](https://developer.mozilla.org/en-US/docs/Web/API/History/forward) in JavaScript.

## Syntax

| Method                                                | URI template                    |
| ----------------------------------------------------- | ------------------------------- |
| [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) | `/session/{session id}/forward` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Return value

`null` if successful.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- `no such window`
  - : The [`window`](../web-api/Web-API-Window--0813be973f.md) object has been discarded, indicating that the tab or window has been closed.
- `timeout`
  - : The navigation did not complete before its timeout expired.

## Examples

### Navigating forward in browsing history

With a WebDriver server running on `localhost:4444`, assume an active session has navigated to at least two pages and gone back. To navigate forward to the next page, use the `forward` command, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i -H "Content-Type: application/json" -d '{}' http://localhost:4444/session/ID/forward
```

The server responds with a null value to indicate success:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":null}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/Forward)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/Forward)

## See also

- [Back command](Web-WebDriver-Reference-Classic-Commands-Back--d73cfa07d2.md)
- [Refresh command](Web-WebDriver-Reference-Classic-Commands-Refresh--bc147616fa.md)
