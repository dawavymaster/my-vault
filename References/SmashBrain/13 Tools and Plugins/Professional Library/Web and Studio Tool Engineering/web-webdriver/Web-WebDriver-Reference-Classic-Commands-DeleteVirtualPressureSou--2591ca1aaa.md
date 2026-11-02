---
title: MDN — Delete Virtual Pressure Source
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteVirtualPressureSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b276c535e2134ed533699f4956a27bf9f829759237339bf0e5e86dbffaa54671
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — Delete Virtual Pressure Source

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md) · [DELETE request method](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Create Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-CreateVirtualPressureSou--8dcaae219b.md) · [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) · [Update Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-UpdateVirtualPressureSou--184ed86dfa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteVirtualPressureSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/deletevirtualpressuresource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/deletevirtualpressuresource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.DeleteVirtualPressureSource`

## Reference text

The _Delete Virtual Pressure Source_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API removes a virtual pressure source previously created using the [Create Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-CreateVirtualPressureSou--8dcaae219b.md) command. After the virtual pressure source is deleted, the [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md) once again uses the real platform pressure source of that type, if one is available.

## Syntax

| Method                                                    | URI template                                  |
| --------------------------------------------------------- | --------------------------------------------- |
| [`DELETE`](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) | `/session/{session id}/pressuresource/{type}` |

### URL parameters

- `session id`
  - : Identifier of the session.
- `type`
  - : The pressure source type to delete, for example `"cpu"`.

### Return value

`null` if successful.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : The `type` is not a supported pressure source type.

## Examples

### Deleting a virtual pressure source

With a WebDriver server running on `localhost:4444`, assume a virtual `"cpu"` pressure source has been created for the active session. To remove it, send a `DELETE` request with the pressure source type appended to the endpoint, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i -X DELETE http://localhost:4444/session/ID/pressuresource/cpu
```

The server responds with a `null` value to indicate success:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":null}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteVirtualPressureSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteVirtualPressureSource)

## See also

- [Create Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-CreateVirtualPressureSou--8dcaae219b.md) command
- [Update Virtual Pressure Source](Web-WebDriver-Reference-Classic-Commands-UpdateVirtualPressureSou--184ed86dfa.md) command
- [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md)
