---
title: 'MDN — RTCStatsReport: values() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: be719322d07e76ed0c6a52f110dca8ff81e4e9d2119b4067f52f2ccc3bc895f8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — RTCStatsReport: values() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCRtpReceiver: getStats() method](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md) · [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) · [RTCStatsReport: entries() method](Web-API-RTCStatsReport-entries--1a0302c7b0.md) · [RTCStatsReport: keys() method](Web-API-RTCStatsReport-keys--218ae2aac5.md) · [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [for...of](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCStatsReport.values`

## Reference text

The **`values()`** method of the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) interface returns a new _[iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)_ object that can be used to iterate through the values for each element in the `RTCStatsReport` object, in insertion order.

The values are [statistics dictionary objects](Web-API-RTCStatsReport--2f11e0381d.md).

The method is otherwise the same as [Map.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/values).

## Syntax

```js-nolint
values()
```

### Parameters

None.

### Return value

A new [iterable iterator object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md).

## Examples

This example shows how to iterate through a [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) using the iterator returned by `values()`.

Given a variable `myPeerConnection`, which is an instance of `RTCPeerConnection`, the code calls [`getStats()`](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md) with `await` to wait for the statistics report.
It then uses a [for...of](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loop, with the iterator returned by `values()`, to iterate through the dictionary objects in the report.
The properties of statistics objects with the `type` of `outbound-rtp` are logged to the console (other objects are discarded).

```js
const stats = await myPeerConnection.getStats();

for (const stat of stats.values()) {
  if (stat.type !== "outbound-rtp") continue;
  Object.keys(stat).forEach((statName) => {
    console.log(`${statName}: ${report[statName]}`);
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/values)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/values)

## See also

- [Map.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/values)
- [RTCStatsReport.keys()](Web-API-RTCStatsReport-keys--218ae2aac5.md)
- [RTCStatsReport.entries()](Web-API-RTCStatsReport-entries--1a0302c7b0.md)
