---
title: MDN — Delete Cookie
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteCookie
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b31f07dcd125f643b71731d71a4b27cd3a1be5ea0924b0c8383783c4dc4e36a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — Delete Cookie

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [DELETE request method](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Add Cookie](Web-WebDriver-Reference-Classic-Commands-AddCookie--e3271c52bc.md) · [Delete All Cookies](Web-WebDriver-Reference-Classic-Commands-DeleteAllCookies--b85801120c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteCookie) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/deletecookie/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/deletecookie/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.DeleteCookie`

## Reference text

The _Delete Cookie_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API deletes the cookie with the given name from the cookie store associated with the current browsing context's active document.

## Syntax

| Method                                                    | URI template                          |
| --------------------------------------------------------- | ------------------------------------- |
| [`DELETE`](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) | `/session/{session id}/cookie/{name}` |

### URL parameters

- `session id`
  - : Identifier of the session.
- `name`
  - : The name of the cookie to delete.

### Return value

`null` if successful. The command succeeds even if no cookie matching the given name exists.

### Errors

- `No such window`
  - : The [`window`](../web-api/Web-API-Window--0813be973f.md) object has been discarded, indicating that the tab or window has been closed.
- `Unexpected alert open`
  - : A user prompt, such as [`window.alert`](../web-api/Web-API-Window-alert--b0356be752.md), blocks execution of the command until it is dealt with.
- [`Invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : The specified session does not exist.

## Examples

### Deleting a cookie by name

With a WebDriver server running on `localhost:4444`, assume an active session has a `session_token` cookie set. To delete it, append the cookie name to the endpoint, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i -X DELETE http://localhost:4444/session/ID/cookie/session_token
```

The server responds with a null value to indicate success:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":null}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteCookie)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteCookie)

## See also

- [Delete All Cookies](Web-WebDriver-Reference-Classic-Commands-DeleteAllCookies--b85801120c.md)
- [Add Cookie](Web-WebDriver-Reference-Classic-Commands-AddCookie--e3271c52bc.md)
- [Get All Cookies](Web-WebDriver-Reference-Classic-Commands-GetAllCookies--45e6512661.md)
- [Get Named Cookie](Web-WebDriver-Reference-Classic-Commands-GetNamedCookie--70adef74fb.md)
