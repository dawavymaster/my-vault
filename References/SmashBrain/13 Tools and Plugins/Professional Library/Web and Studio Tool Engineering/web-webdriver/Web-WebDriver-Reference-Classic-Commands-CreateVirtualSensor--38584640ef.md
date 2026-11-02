---
title: MDN — Create Virtual Sensor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CreateVirtualSensor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad81c720dc99c161e01caceb4edead2ae0441005403f80eab0c743d2dd422a3c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 447
---

# MDN — Create Virtual Sensor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md) · [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Delete Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualSensor--68c7931fdb.md) · [Get Virtual Sensor Information](Web-WebDriver-Reference-Classic-Commands-GetVirtualSensorInformat--4a33a9b501.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CreateVirtualSensor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/createvirtualsensor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/createvirtualsensor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.CreateVirtualSensor`

## Reference text

The _Create Virtual Sensor_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) of the [WebDriver](Web-WebDriver--e0671e369c.md) API creates a virtual sensor of a given type, which overrides the platform sensor of the same type. This lets tests exercise the [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md) with predetermined readings instead of relying on real hardware. While the virtual sensor exists, new connections to a sensor of the same type in the top-level [browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md) use the virtual sensor instead of the platform sensor.

> [!NOTE]
> Sensor instances of the same type can coexist and use different device sensors. A sensor already connected to a real, hardware sensor continues receiving readings from it and switches to the virtual sensor only if it connects again.

## Syntax

| Method                                                | URI template                   |
| ----------------------------------------------------- | ------------------------------ |
| [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) | `/session/{session id}/sensor` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Payload

The input is an object:

- `type`
  - : A string identifying the virtual sensor type to create. Possible values include `"ambient-light"`, `"accelerometer"`, and `"gyroscope"`. Only one virtual sensor of a given type can exist at a time in the top-level browsing context.
- `connected` *[optional]*
  - : A boolean indicating whether the sensor is able to provide readings. Defaults to `true`.
- `maxSamplingFrequency` *[optional]*
  - : A number, in hertz, specifying the upper bound of the sampling frequency that the virtual sensor supports.
- `minSamplingFrequency` *[optional]*
  - : A number, in hertz, specifying the lower bound of the sampling frequency that the virtual sensor supports.

### Return value

`null` if successful.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : The `type` is not a string, is not a supported virtual sensor type, or a virtual sensor of that type already exists. The specified sampling frequency values are invalid if they are not a number or if `minSamplingFrequency` is greater than `maxSamplingFrequency`.

## Examples

### Creating a virtual sensor

With a WebDriver server running on `localhost:4444`, assume an active session has been created. To create a virtual [`AmbientLightSensor`](https://developer.mozilla.org/en-US/docs/Web/API/AmbientLightSensor), send its type in the request payload, replacing `ID` with the `sessionId` from the [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) response:

```bash
curl -i -H "Content-Type: application/json" \
  -d '{"type": "ambient-light"}' \
  http://localhost:4444/session/ID/sensor
```

The server responds with a `null` value to indicate success:

```http
HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"value":null}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CreateVirtualSensor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CreateVirtualSensor)

## See also

- [Update Virtual Sensor Reading](Web-WebDriver-Reference-Classic-Commands-UpdateVirtualSensorReadi--2569f30910.md) command
- [Get Virtual Sensor Information](Web-WebDriver-Reference-Classic-Commands-GetVirtualSensorInformat--4a33a9b501.md) command
- [Delete Virtual Sensor](Web-WebDriver-Reference-Classic-Commands-DeleteVirtualSensor--68c7931fdb.md) command
- [Sensor APIs](../web-api/Web-API-Sensor_APIs--a770137201.md)
