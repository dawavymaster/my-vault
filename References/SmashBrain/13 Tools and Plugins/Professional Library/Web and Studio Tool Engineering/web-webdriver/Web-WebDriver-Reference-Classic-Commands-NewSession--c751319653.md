---
title: MDN — New Session
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/NewSession
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad5d04c1322016c799e639bbbadd33c862e8c712f268be4962a6cb986bfe5a14
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — New Session

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [WebDriver capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/NewSession) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/newsession/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/newsession/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.NewSession`

## Reference text

The _New Session_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API creates a new WebDriver session with the browser.
The session identifier returned in the response is required for all subsequent commands.

## Syntax

| Method                                                | URI template |
| ----------------------------------------------------- | ------------ |
| [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) | `/session`   |

### Payload

- `capabilities`
  - : Used to define the features the driver must satisfy when creating a new session.
    See [Capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md) for available options.

### Response

The response payload is a JSON object with:

- `sessionId`
  - : The unique identifier of the session.
- `capabilities`
  - : The negotiated capabilities of the session.

### Errors

- `session not created`
  - : A new session could not be created.

## Examples

### Starting a new session

With a WebDriver server running on `localhost:4444`, the following command starts a new WebDriver session requesting Firefox as the browser:

```bash
curl -i -H "Content-Type: application/json" -d '{"capabilities": {"alwaysMatch": {"browserName": "firefox"}}}' http://localhost:4444/session
```

The output will look similar to the following, where `27c8437e-5e42-43f9-a26f-2db0fd509ec1` is the unique identifier of this session:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":{"sessionId":"27c8437e-5e42-43f9-a26f-2db0fd509ec1","capabilities":{"acceptInsecureCerts":false,"browserName":"firefox","browserVersion":"147.0.4","pageLoadStrategy":"normal","platformName":"mac","proxy":{},"setWindowRect":true,"strictFileInteractability":false,"timeouts":{"implicit":0,"pageLoad":300000,"script":30000}}}}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/NewSession)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/NewSession)

## See also

- [Capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md)
