---
title: 'MDN — RTCPeerConnection: getStats() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 89596cc420e4148bf3b3cb5fe4301313555a03cace037727243b35afec20f246
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 318
---

# MDN — RTCPeerConnection: getStats() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Callback function](../glossary/Glossary-Callback_function--c43664cf90.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/getstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/getstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.getStats`

## Reference text

The **`getStats()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns a promise which resolves with data providing statistics about either the overall connection or about the specified [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md).

## Syntax

```js-nolint
getStats()
getStats(selector)

getStats(selector, successCallback, failureCallback) // deprecated
```

### Parameters

- `selector` *[optional]*
  - : A [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) for which to gather statistics.
    If this is `null` (the default value), statistics will be gathered for the entire [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

### Deprecated parameters

In older code and documentation, you may see a callback-based version of this function.
This has been deprecated and its use is **strongly** discouraged.
You should update any existing code to use the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based version of `getStats()` instead.
The parameters for the older form of `getStats()` are described below, to aid in updating existing code.

- `successCallback` *[deprecated]*
  - : A [callback function](../glossary/Glossary-Callback_function--c43664cf90.md) called once the report has been successfully generated.
- `failureCallback` *[deprecated]*
  - : A [callback function](../glossary/Glossary-Callback_function--c43664cf90.md) called once the report has failed to be generated.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves with an [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) object providing connection statistics.
The report's contents depend on the `selector` and other details of the connection.

### Exceptions

This method does not throw exceptions; instead, it rejects the returned promise with one of the following errors:

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when there is no [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) or [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) whose `track` matches the specified `selector`, or
    `selector` matches more than one sender or receiver.

## Examples

This example creates a periodic function using
[setInterval()](Web-API-Window-setInterval--cb337cff91.md) that collects
statistics for an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) every second, generating an
HTML-formatted report and inserting it into a specific element in the DOM.

```js
setInterval(() => {
  myPeerConnection.getStats(null).then((stats) => {
    let statsOutput = "";

    stats.forEach((report) => {
      statsOutput +=
        `<h2>Report: ${report.type}</h2>\n<strong>ID:</strong> ${report.id}<br>\n` +
        `<strong>Timestamp:</strong> ${report.timestamp}<br>\n`;

      // Now the statistics for this report; we intentionally drop the ones we
      // sorted to the top above

      Object.keys(report).forEach((statName) => {
        if (
          statName !== "id" &&
          statName !== "timestamp" &&
          statName !== "type"
        ) {
          statsOutput += `<strong>${statName}:</strong> ${report[statName]}<br>\n`;
        }
      });
    });

    document.querySelector(".stats-box").innerHTML = statsOutput;
  });
}, 1000);
```

This works by calling `getStats()`, then, when the promise is resolved, iterates over the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) objects on the returned [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md).
A section is created for each report with a header and all of the statistics below, with the type, ID, and timestamp handled specially to place them at the top of the list.

Once the [HTML](../web-html/Web-HTML--861c0fcac6.md) for the report is generated, it is injected into the element whose class is `"stats-box"` by setting its [innerHTML](Web-API-Element-innerHTML--b180a10802.md) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getStats)
