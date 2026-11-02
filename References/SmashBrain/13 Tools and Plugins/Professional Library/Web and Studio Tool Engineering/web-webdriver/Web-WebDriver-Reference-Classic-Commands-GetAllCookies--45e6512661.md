---
title: MDN — Get All Cookies
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetAllCookies
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed8c86115b578d0975fcc2e71fed9969251e643aa71d07bbe90c19059a8cc718
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 358
---

# MDN — Get All Cookies

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: cookie property](../web-api/Web-API-Document-cookie--d7837dab31.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [WebDriver](Web-WebDriver--e0671e369c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetAllCookies) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getallcookies/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getallcookies/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.GetAllCookies`

## Reference text

The _Get All Cookies_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API returns all cookies associated with the current browsing context's active document. This is broadly equivalent to reading [Document.cookie](../web-api/Web-API-Document-cookie--d7837dab31.md) in JavaScript, but returns structured cookie objects rather than a string.

## Syntax

| Method                                              | URI template                   |
| --------------------------------------------------- | ------------------------------ |
| [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) | `/session/{session id}/cookie` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Return value

An array of cookie objects. Each cookie object has the following fields:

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

- `No such window`
  - : The [`window`](../web-api/Web-API-Window--0813be973f.md) object has been discarded, indicating that the tab or window has been closed.
- `Unexpected alert open`
  - : A user prompt, such as [`window.alert`](../web-api/Web-API-Window-alert--b0356be752.md), blocks execution of the command until it is dealt with.
- [`Invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : The specified session does not exist.

## Examples

### Retrieving all cookies

With a WebDriver server running on `localhost:4444`, assume an active session has navigated to a page that has set one or more cookies. To retrieve them, use the following command, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i http://localhost:4444/session/ID/cookie
```

The server responds with an array of cookie objects:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":[{"name":"session_token","value":"abc123","path":"/","domain":"example.org","secure":true,"httpOnly":false,"sameSite":"Strict"}]}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetAllCookies)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetAllCookies)

## See also

- [Get Named Cookie](Web-WebDriver-Reference-Classic-Commands-GetNamedCookie--70adef74fb.md)
- [Add Cookie](Web-WebDriver-Reference-Classic-Commands-AddCookie--e3271c52bc.md)
- [Delete Cookie](Web-WebDriver-Reference-Classic-Commands-DeleteCookie--e22bb294b4.md)
- [Delete All Cookies](Web-WebDriver-Reference-Classic-Commands-DeleteAllCookies--b85801120c.md)
