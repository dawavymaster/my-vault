---
title: MDN — Update Virtual Pressure Source
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/UpdateVirtualPressureSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6b0d6d561fde71902d4fdb213bf4d9cc4298483cfd78ea18d9f17ff3e332d27e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 328
---

# MDN — Update Virtual Pressure Source

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Create Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-CreateVirtualPressureSou--8dcaae219b.md) · [Delete Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualPressureSou--2591ca1aaa.md) · [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/UpdateVirtualPressureSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/updatevirtualpressuresource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/updatevirtualpressuresource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.UpdateVirtualPressureSource`

## Reference text

The _Update Virtual Pressure Source_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API sets a new sample for a virtual pressure source previously created using the [Create Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-CreateVirtualPressureSou--8dcaae219b.md) command. The new sample is delivered to the page through the [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md), letting tests drive pressure-dependent behavior with predetermined data.

## Syntax

| Method                                                | URI template                                  |
| ----------------------------------------------------- | --------------------------------------------- |
| [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) | `/session/{session id}/pressuresource/{type}` |

### URL parameters

- `session id`
  - : Identifier of the session.
- `type`
  - : The pressure source type to update, for example `"cpu"`.

### Payload

The input is an object:

- `sample`
  - : A string giving the pressure state to report. One of `"nominal"`, `"fair"`, `"serious"`, or `"critical"`.
- `ownContributionEstimate` *[optional]*
  - : A number between `0` and `1` estimating the fraction of the reported pressure that is caused by the page itself.

### Return value

`null` if successful.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : The `sample` is not a valid pressure state, or `ownContributionEstimate` is not a valid number.
- `unsupported operation`
  - : No virtual pressure source of the given `type` has been created.

## Examples

### Updating a virtual pressure source

With a WebDriver server running on `localhost:4444`, assume a virtual `"cpu"` pressure source has been created for the active session. To report a new pressure state, send the `sample` value in the request payload, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i -H "Content-Type: application/json" \
  -d '{"sample": "critical"}' \
  http://localhost:4444/session/ID/pressuresource/cpu
```

The server responds with a `null` value to indicate success:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":null}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/UpdateVirtualPressureSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/UpdateVirtualPressureSource)

## See also

- [Create Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-CreateVirtualPressureSou--8dcaae219b.md) command
- [Delete Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualPressureSou--2591ca1aaa.md) command
- [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md)
