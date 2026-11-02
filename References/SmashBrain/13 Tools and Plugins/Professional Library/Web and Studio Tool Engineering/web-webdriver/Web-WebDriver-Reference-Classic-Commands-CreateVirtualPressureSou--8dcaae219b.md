---
title: MDN — Create Virtual Pressure Source
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CreateVirtualPressureSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 488418506e1c90d1cafb0c8c834adf711322fbb5c0a41e3dfdfe62b18b619abc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 288
---

# MDN — Create Virtual Pressure Source

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Delete Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualPressureSou--2591ca1aaa.md) · [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) · [Update Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-UpdateVirtualPressureSou--184ed86dfa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CreateVirtualPressureSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/createvirtualpressuresource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/createvirtualpressuresource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.CreateVirtualPressureSource`

## Reference text

The _Create Virtual Pressure Source_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API creates a virtual pressure source of a given type, which overrides the platform pressure source of the same type. This lets tests exercise the [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md) with predetermined pressure states instead of relying on real hardware.

## Syntax

| Method                                                | URI template                           |
| ----------------------------------------------------- | -------------------------------------- |
| [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) | `/session/{session id}/pressuresource` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Payload

The input is an object:

- `type`
  - : A string identifying the pressure source type to create. Currently, the only widely supported value is `"cpu"`.
- `supported` *[optional]*
  - : A boolean indicating whether the virtual pressure source is able to provide samples. Defaults to `true`.

### Return value

`null` if successful.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : The `type` is not a supported pressure source type, or a virtual pressure source of that type already exists.

## Examples

### Creating a virtual pressure source

With a WebDriver server running on `localhost:4444`, assume an active session has been created. To create a virtual `"cpu"` pressure source, send its type in the request payload, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i -H "Content-Type: application/json" \
  -d '{"type": "cpu"}' \
  http://localhost:4444/session/ID/pressuresource
```

The server responds with a `null` value to indicate success:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":null}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CreateVirtualPressureSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CreateVirtualPressureSource)

## See also

- [Update Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-UpdateVirtualPressureSou--184ed86dfa.md) command
- [Delete Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualPressureSou--2591ca1aaa.md) command
- [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md)
