---
title: MDN — NetworkInformation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 14aea7dee45df35bce78ee1df709885ea277cd133b64ddbc6419c79d067869e1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
---

# MDN — NetworkInformation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Navigator: onLine property](Web-API-Navigator-onLine--f81220a58e.md) · [Network Information API](Web-API-Network_Information_API--ac59281c5a.md) · [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/networkinformation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/networkinformation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NetworkInformation`

## Reference text

*[worker availability: see upstream page]*

The **`NetworkInformation`** interface of the [Network Information API](Web-API-Network_Information_API--ac59281c5a.md) provides information about the connection a device is using to communicate with the network and provides a means for scripts to be notified if the connection type changes.
The `NetworkInformation` interface cannot be instantiated. It is instead accessed through the `connection` property of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface or the [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation)

## Instance properties

_This interface also inherits properties of its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [NetworkInformation.downlink](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/downlink) *[read-only]*
  - : Returns the effective bandwidth estimate in megabits per second, rounded to the nearest multiple of 25 kilobits per seconds.
- [NetworkInformation.downlinkMax](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/downlinkMax) *[read-only]* *[experimental]*
  - : Returns the maximum downlink speed, in megabits per second (Mbps), for the underlying connection technology.
- [NetworkInformation.effectiveType](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/effectiveType) *[read-only]*
  - : Returns the effective type of the connection meaning one of 'slow-2g', '2g', '3g', or '4g'. This value is determined using a combination of recently observed round-trip time and downlink values.
- [NetworkInformation.rtt](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/rtt) *[read-only]*
  - : Returns the estimated effective round-trip time of the current connection, rounded to the nearest multiple of 25 milliseconds.
- [NetworkInformation.saveData](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/saveData) *[read-only]*
  - : Returns `true` if the user has set a reduced data usage option on the user agent.
- [NetworkInformation.type](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/type) *[read-only]* *[experimental]*
  - : Returns the type of connection a device is using to communicate with the network. It will be one of the following values:
    - `bluetooth`
    - `cellular`
    - `ethernet`
    - `none`
    - `wifi`
    - `wimax`
    - `other`
    - `unknown`

## Instance methods

_This interface also inherits methods of its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

## Events

- [change](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/change_event)
  - : The event that's fired when connection information changes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation)

## See also

- [Online and offline events](Web-API-Navigator-onLine--f81220a58e.md)
