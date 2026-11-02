---
title: 'MDN — RTCStatsReport: entries() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/entries
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1c8df58119f4ada9335936b76445b2ed272934fc4194c4ba106b316d019bf281
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — RTCStatsReport: entries() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCRtpReceiver: getStats() method](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md) · [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) · [RTCStatsReport: keys() method](Web-API-RTCStatsReport-keys--218ae2aac5.md) · [RTCStatsReport: values() method](Web-API-RTCStatsReport-values--a6f4bf1129.md) · [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [for...of](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/entries) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/entries/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/entries/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCStatsReport.entries`

## Reference text

The **`entries()`** method of the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) interface returns a new [iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that can be used to iterate through the key/value pairs for each element in the `RTCStatsReport` object, in insertion order.

The keys are unique `id` values for monitored statistics objects from which the statistics are derived, and the associated values are [statistics dictionary objects](Web-API-RTCStatsReport--2f11e0381d.md).

The method is otherwise the same as [Map.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/entries).

## Syntax

```js-nolint
entries()
```

### Parameters

None.

### Return value

A new [iterable iterator object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md).

## Examples

This example shows how to iterate through a [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) using the iterator returned by `entries()`.

Given a variable `myPeerConnection`, which is an instance of `RTCPeerConnection`, the code calls [`getStats()`](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md) with `await` to wait for the statistics report.
It then uses a [for...of](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loop, with the iterator returned by `entries()`, to iterate through the entries.
The properties of statistics objects with the `type` of `outbound-rtp` are logged to the console (other objects are discarded).

```js
const stats = await myPeerConnection.getStats();

for (const stat of stats.entries()) {
  if (stat.type !== "outbound-rtp") continue;
  Object.keys(stat).forEach((statName) => {
    console.log(`${statName}: ${report[statName]}`);
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/entries) <!-- https://webidl.spec.whatwg.org/#dfn-maplike -->

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/entries)

## See also

- [Map.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/entries)
- [RTCStatsReport.values()](Web-API-RTCStatsReport-values--a6f4bf1129.md)
- [RTCStatsReport.keys()](Web-API-RTCStatsReport-keys--218ae2aac5.md)
