---
title: MDN — Get Title
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetTitle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0948c10e9191464e5677903f860a964d68d63c530db5d43c14a5d80682fd6662
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — Get Title

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetTitle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/gettitle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/gettitle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.GetTitle`

## Reference text

The _Get Title_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API returns the document title of the current top-level browsing context. This is equivalent to reading the [Document.title](https://developer.mozilla.org/en-US/docs/Web/API/Document/title) property in JavaScript.

## Syntax

| Method                                              | URI template                  |
| --------------------------------------------------- | ----------------------------- |
| [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) | `/session/{session id}/title` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Return value

A string containing the title of the current document, equivalent to the value of [Document.title](https://developer.mozilla.org/en-US/docs/Web/API/Document/title).

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- `no such window`
  - : The [`window`](../web-api/Web-API-Window--0813be973f.md) object has been discarded, indicating that the tab or window has been closed.

## Examples

### Retrieving the page title

With a WebDriver server running on `localhost:4444`, assume an active session has navigated to `https://example.org`. You can retrieve the document title by using the following command, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i http://localhost:4444/session/ID/title
```

The server responds with the document title as shown here:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":"Example Domain"}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetTitle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetTitle)
