---
title: MDN — Add Cookie
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/AddCookie
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0c8f471ad0d25ecb348f729139b641075fb0fb75db2ae41fd01abbfa45b35f85
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 486
---

# MDN — Add Cookie

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: cookie property](../web-api/Web-API-Document-cookie--d7837dab31.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [WebDriver](Web-WebDriver--e0671e369c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/AddCookie) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/addcookie/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/addcookie/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.AddCookie`

## Reference text

The _Add Cookie_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API adds a single cookie to the cookie store associated with the current browsing context's active document. This is broadly equivalent to setting [Document.cookie](../web-api/Web-API-Document-cookie--d7837dab31.md) in JavaScript.

## Syntax

| Method                                                | URI template                   |
| ----------------------------------------------------- | ------------------------------ |
| [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) | `/session/{session id}/cookie` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Payload

The input is a JSON object with a single `cookie` key whose value is a cookie object with the following fields:

- `name`
  - : The name of the cookie.
- `value`
  - : The cookie value.
- `path` *[optional]*
  - : The cookie path. Defaults to `"/"`.
- `domain` *[optional]*
  - : The domain the cookie is visible to. Defaults to the current browsing context's document domain.
- `secure` *[optional]*
  - : Whether the cookie is a secure cookie. Defaults to `false`.
- `httpOnly` *[optional]*
  - : Whether the cookie is an HTTP-only cookie. Defaults to `false`.
- `expiry` *[optional]*
  - : The cookie's expiry time in seconds since the Unix epoch. This value must be a number in the 0 to 2^53 − 1 range. If omitted, the cookie is treated as a session cookie.
- `sameSite` *[optional]*
  - : The cookie's [same-site policy](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md). Possible values include `"Lax"`, `"Strict"`, and `"None"`. Defaults to `"None"` if omitted.

### Return value

`null` if successful.

### Errors

- [`Invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : The `cookie` object is missing, is not a JSON object, is missing a required field, or one of its fields does not meet the type or value constraints.
- [`Invalid cookie domain`](Web-WebDriver-Reference-Errors-InvalidCookieDomain--cbdf65f63c.md)
  - : Attempted to set a cookie on a domain that is different from the current browsing context's document domain.
- `No such window`
  - : The [`window`](../web-api/Web-API-Window--0813be973f.md) object has been discarded, indicating that the tab or window has been closed.
- `Unable to set cookie`
  - : The remote end was unable to add the cookie to the cookie store.
- `Unexpected alert open`
  - : A user prompt, such as [`window.alert`](../web-api/Web-API-Window-alert--b0356be752.md), blocks execution of the command until it is dealt with.
- [`Invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : The specified session does not exist.

## Examples

### Adding a cookie

With a WebDriver server running on `localhost:4444`, assume an active session has navigated to `https://example.org`. To add a cookie, send the cookie object as the request payload, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i -H "Content-Type: application/json" \
  -d '{"cookie": {"name": "session_token", "value": "abc123", "secure": true, "sameSite": "Strict"}}' \
  http://localhost:4444/session/ID/cookie
```

The server responds with a null value to indicate success:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":null}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/AddCookie)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/AddCookie)

## See also

- [Get All Cookies](Web-WebDriver-Reference-Classic-Commands-GetAllCookies--45e6512661.md)
- [Get Named Cookie](Web-WebDriver-Reference-Classic-Commands-GetNamedCookie--70adef74fb.md)
- [Delete Cookie](Web-WebDriver-Reference-Classic-Commands-DeleteCookie--e22bb294b4.md)
- [Delete All Cookies](Web-WebDriver-Reference-Classic-Commands-DeleteAllCookies--b85801120c.md)
