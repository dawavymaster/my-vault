---
title: MDN — Get Virtual Sensor Information
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetVirtualSensorInformation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2657e33e7420a1417477fd4e98f15ea50c6932bf4a4a1cacf31ce5a7c759be7a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — Get Virtual Sensor Information

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Create Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-CreateVirtualSensor--38584640ef.md) · [Delete Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualSensor--68c7931fdb.md) · [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetVirtualSensorInformation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getvirtualsensorinformation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getvirtualsensorinformation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.GetVirtualSensorInformation`

## Reference text

The _Get Virtual Sensor Information_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API returns information about a virtual sensor previously created using the [Create Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-CreateVirtualSensor--38584640ef.md) command. It reports the sampling frequency currently requested by the page, which lets a test confirm that the [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md) are consuming readings at the expected rate.

## Syntax

| Method                                              | URI template                          |
| --------------------------------------------------- | ------------------------------------- |
| [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) | `/session/{session id}/sensor/{type}` |

### URL parameters

- `session id`
  - : Identifier of the session.
- `type`
  - : The virtual sensor type to query. Possible values include `"ambient-light"`, `"accelerometer"`, and `"gyroscope"`.

### Return value

An object with the following field:

- `requestedSamplingFrequency`
  - : A number, in hertz, providing the sampling frequency currently requested for the virtual sensor. This value is bounded by the minimum and maximum sampling frequencies that were set when the sensor was created.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : No virtual sensor of the given `type` exists.

## Examples

### Getting virtual sensor information

With a WebDriver server running on `localhost:4444`, assume a virtual `"ambient-light"` sensor has been created for the active session. To read its information, append the sensor type to the endpoint, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i http://localhost:4444/session/ID/sensor/ambient-light
```

The server responds with the currently requested sampling frequency:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":{"requestedSamplingFrequency":60}}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetVirtualSensorInformation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetVirtualSensorInformation)

## See also

- [Create Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-CreateVirtualSensor--38584640ef.md) command
- [Update Virtual Sensor Reading](Web-WebDriver-Reference-Classic-Commands-UpdateVirtualSensorReadi--2569f30910.md) command
- [Delete Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualSensor--68c7931fdb.md) command
- [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md)
