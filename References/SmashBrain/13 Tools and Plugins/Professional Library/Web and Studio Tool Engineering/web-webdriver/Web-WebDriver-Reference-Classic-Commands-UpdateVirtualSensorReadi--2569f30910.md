---
title: MDN — Update Virtual Sensor Reading
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/UpdateVirtualSensorReading
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1d8700a3a2e59a208a9980d3e746c4c7c26ed83e19cff631cf537c7bd63da9c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 337
---

# MDN — Update Virtual Sensor Reading

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Create Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-CreateVirtualSensor--38584640ef.md) · [Delete Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualSensor--68c7931fdb.md) · [Get Virtual Sensor Information](Web-WebDriver-Reference-Classic-Commands-GetVirtualSensorInformat--4a33a9b501.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/UpdateVirtualSensorReading) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/updatevirtualsensorreading/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/updatevirtualsensorreading/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.UpdateVirtualSensorReading`

## Reference text

The _Update Virtual Sensor Reading_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API provides a new reading for a virtual sensor previously created using the [Create Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-CreateVirtualSensor--38584640ef.md) command. The new reading is made available to platform sensors through the [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md), letting tests drive sensor-dependent behavior with predetermined data.

## Syntax

| Method                                                | URI template                          |
| ----------------------------------------------------- | ------------------------------------- |
| [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) | `/session/{session id}/sensor/{type}` |

### URL parameters

- `session id`
  - : Identifier of the session.
- `type`
  - : The virtual sensor type to update. Possible values include `"ambient-light"`, `"accelerometer"`, and `"gyroscope"`.

### Payload

The input is an object:

- `reading`
  - : An object representing the new sensor reading. The properties it must contain depend on the sensor `type`; for example, an `"ambient-light"` sensor expects an `illuminance` value.

### Return value

`null` if successful.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : The `type` is not a supported virtual sensor type, no virtual sensor of that type exists, the `reading` is not an object, or the reading is not valid for the given sensor `type`.

## Examples

### Updating a virtual sensor reading

With a WebDriver server running on `localhost:4444`, assume a virtual `"ambient-light"` sensor has been created for the active session. To set a new reading, send the `reading` object in the request payload, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i -H "Content-Type: application/json" \
  -d '{"reading": {"illuminance": 42}}' \
  http://localhost:4444/session/ID/sensor/ambient-light
```

The server responds with a `null` value to indicate success:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":null}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/UpdateVirtualSensorReading)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/UpdateVirtualSensorReading)

## See also

- [Create Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-CreateVirtualSensor--38584640ef.md) command
- [Get Virtual Sensor Information](Web-WebDriver-Reference-Classic-Commands-GetVirtualSensorInformat--4a33a9b501.md) command
- [Delete Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualSensor--68c7931fdb.md) command
- [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md)
