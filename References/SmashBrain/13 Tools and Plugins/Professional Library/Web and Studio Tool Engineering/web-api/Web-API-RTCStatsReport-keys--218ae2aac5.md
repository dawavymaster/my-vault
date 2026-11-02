---
title: 'MDN — RTCStatsReport: keys() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/keys
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d7c6efa49db3a7fc0eb0e3f3668d70dd9155a4c05e305ad796057efa0daeec8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — RTCStatsReport: keys() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCRtpReceiver: getStats() method](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md) · [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) · [RTCStatsReport: Symbol.iterator() method](Web-API-RTCStatsReport-Symbol-iterator--23c43cc631.md) · [RTCStatsReport: entries() method](Web-API-RTCStatsReport-entries--1a0302c7b0.md) · [RTCStatsReport: values() method](Web-API-RTCStatsReport-values--a6f4bf1129.md) · [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/keys) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/keys/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/keys/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCStatsReport.keys`

## Reference text

The **`keys()`** method of the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) interface returns a new _[iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)_ object that can be used to iterate through the keys for each element in the `RTCStatsReport` object, in insertion order.

The keys in the `RTCStatsReport` are unique string `id` values, which represent the monitored statistics objects from which the statistics are derived.

The method is otherwise the same as [Map.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/keys).

## Syntax

```js-nolint
keys()
```

### Parameters

None.

### Return value

A new [iterable iterator object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md).

## Examples

This example shows how to iterate through a [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) using the iterator returned by `keys()`.

Given a variable `myPeerConnection`, which is an instance of `RTCPeerConnection`, the code calls [`getStats()`](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md) with `await` to wait for the statistics report.
It then uses a [for...of](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loop, with the iterator returned by `keys()`, to iterate through the IDs.
Each ID is used to get the corresponding statistics dictionary.
The properties of statistics objects with the `type` of `outbound-rtp` are logged to the console (other objects are discarded).

```js
const stats = await myPeerConnection.getStats();

for (const id of stats.keys()) {
  // Get dictionary associated with key (id)
  const stat = stats.get(id);
  if (stat.type !== "outbound-rtp") continue;
  Object.keys(stat).forEach((statName) => {
    console.log(`${statName}: ${report[statName]}`);
  });
}
```

Note that this examples is somewhat contrived.
You could more easily iterate with [entries()](Web-API-RTCStatsReport-entries--1a0302c7b0.md) or [values()](Web-API-RTCStatsReport-values--a6f4bf1129.md) and not have to map the ID to a value.
You can even iterate the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) itself, as it has the [`[Symbol.iterator]()`](Web-API-RTCStatsReport-Symbol-iterator--23c43cc631.md) method!

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/keys)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/keys)

## See also

- [Map.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/keys)
- [RTCStatsReport.values()](Web-API-RTCStatsReport-values--a6f4bf1129.md)
- [RTCStatsReport.entries()](Web-API-RTCStatsReport-entries--1a0302c7b0.md)
