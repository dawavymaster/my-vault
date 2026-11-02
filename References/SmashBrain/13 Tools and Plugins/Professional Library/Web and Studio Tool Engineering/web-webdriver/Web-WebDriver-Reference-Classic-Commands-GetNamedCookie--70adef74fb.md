---
title: MDN — Get Named Cookie
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetNamedCookie
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 60ee74cce33888a25f5d587acc56d7b330c16305a1704e6b55ab80a30dd185be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 376
---

# MDN — Get Named Cookie

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Add Cookie](Web-WebDriver-Reference-Classic-Commands-AddCookie--e3271c52bc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetNamedCookie) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getnamedcookie/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getnamedcookie/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.GetNamedCookie`

## Reference text

The _Get Named Cookie_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API returns the cookie with the given name associated with the current browsing context's active document.

## Syntax

| Method                                              | URI template                          |
| --------------------------------------------------- | ------------------------------------- |
| [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) | `/session/{session id}/cookie/{name}` |

### URL parameters

- `session id`
  - : Identifier of the session.
- `name`
  - : The name of the cookie to retrieve.

### Return value

A single cookie object with the following fields:

- `name`
  - : The name of the cookie.
- `value`
  - : The cookie value.
- `path`
  - : The cookie path.
- `domain`
  - : The domain the cookie is visible to.
- `secure`
  - : Whether the cookie is a secure cookie.
- `httpOnly`
  - : Whether the cookie is an HTTP-only cookie.
- `expiry`
  - : The cookie's expiry time in seconds since the Unix epoch. Omitted for session cookies.
- `sameSite`
  - : The cookie's [same-site policy](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md). Possible values include `"Lax"`, `"Strict"`, and `"None"`. Defaults to `"None"` if omitted.

### Errors

- `No such cookie`
  - : No cookie matching the given `name` was found among the associated cookies of the current browsing context's active document.
- `No such window`
  - : The [`window`](../web-api/Web-API-Window--0813be973f.md) object has been discarded, indicating that the tab or window has been closed.
- `Unexpected alert open`
  - : A user prompt, such as [`window.alert`](../web-api/Web-API-Window-alert--b0356be752.md), blocks execution of the command until it is dealt with.
- [`Invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : The specified session does not exist.

## Examples

### Retrieving a cookie by name

With a WebDriver server running on `localhost:4444`, assume an active session has navigated to a page that has set a `session_token` cookie. To retrieve it, append the cookie name to the endpoint, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i http://localhost:4444/session/ID/cookie/session_token
```

The server responds with the matching cookie object:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":{"name":"session_token","value":"abc123","path":"/","domain":"example.org","secure":true,"httpOnly":false,"sameSite":"Strict"}}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetNamedCookie)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetNamedCookie)

## See also

- [Get All Cookies](Web-WebDriver-Reference-Classic-Commands-GetAllCookies--45e6512661.md)
- [Add Cookie](Web-WebDriver-Reference-Classic-Commands-AddCookie--e3271c52bc.md)
- [Delete Cookie](Web-WebDriver-Reference-Classic-Commands-DeleteCookie--e22bb294b4.md)
- [Delete All Cookies](Web-WebDriver-Reference-Classic-Commands-DeleteAllCookies--b85801120c.md)
