---
title: MDN — Delete Virtual Sensor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteVirtualSensor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17acf63045018a4e1cece98252c686a7ae0c99e0028b7c13b4628336b2b801a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 276
---

# MDN — Delete Virtual Sensor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md) · [DELETE request method](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Create Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-CreateVirtualSensor--38584640ef.md) · [Get Virtual Sensor Information](Web-WebDriver-Reference-Classic-Commands-GetVirtualSensorInformat--4a33a9b501.md) · [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteVirtualSensor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/deletevirtualsensor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/deletevirtualsensor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.DeleteVirtualSensor`

## Reference text

The _Delete Virtual Sensor_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API removes a virtual sensor previously created using the [Create Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-CreateVirtualSensor--38584640ef.md) command. After the virtual sensor is deleted, the [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md) once again use the real platform sensor of that type, if one is available.

## Syntax

| Method                                                    | URI template                          |
| --------------------------------------------------------- | ------------------------------------- |
| [`DELETE`](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) | `/session/{session id}/sensor/{type}` |

### URL parameters

- `session id`
  - : Identifier of the session.
- `type`
  - : The virtual sensor type to delete. Possible values include `"ambient-light"`, `"accelerometer"`, and `"gyroscope"`.

### Return value

`null` if successful.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : No virtual sensor of the given `type` exists.

## Examples

### Deleting a virtual sensor

With a WebDriver server running on `localhost:4444`, assume a virtual `"ambient-light"` sensor has been created for the active session. To remove it, send a `DELETE` request with the sensor type appended to the endpoint, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i -X DELETE http://localhost:4444/session/ID/sensor/ambient-light
```

The server responds with a `null` value to indicate success:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":null}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteVirtualSensor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/DeleteVirtualSensor)

## See also

- [Create Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-CreateVirtualSensor--38584640ef.md) command
- [Update Virtual Sensor Reading](Web-WebDriver-Reference-Classic-Commands-UpdateVirtualSensorReadi--2569f30910.md) command
- [Get Virtual Sensor Information](Web-WebDriver-Reference-Classic-Commands-GetVirtualSensorInformat--4a33a9b501.md) command
- [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md)
