---
title: 'MDN — RTCIceCandidatePairStats: selected property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/selected
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 76844f470cea840a68792be8643c1f67487db380c2e2650c0a18b52c29b53077
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — RTCIceCandidatePairStats: selected property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/selected) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatepairstats/selected/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatepairstats/selected/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_candidate-pair.selected`

## Reference text

[Upstream template: non-standard_header]

The **`selected`** property of the [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md) dictionary indicates whether or not the candidate pair described by the object is the one currently being used to communicate with the remote peer.

This property is non-standard and is only supported by Firefox.
The standard way to determine the selected candidate pair is to look at the [`selectedCandidatePairId`](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/selectedCandidatePairId) property of the stats object of type `transport`.

## Value

`true` if the candidate pair described by this object is the one currently in use, and `false` otherwise.

## Examples

The function shown in this example identifies the currently-selected candidate pair from a statistics report by first iterating over each report, looking for a `transport` report.
When one is found, that transport's `selectedCandidatePairId` is used to get the [RTCIceCandidatePair](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePair) describing the connection.

If that fails, then the second part iterates over the reports, looking for a `candidate-pair` record whose Firefox-specific `selected` property is `true`.
This candidate pair is then returned as the currently-selected one.

```js
function getCurrentCandidatePair(statsResults) {
  statsResults.forEach((report) => {
    if (report.type === "transport") {
      currentPair = statsResults.get(report.selectedCandidatePairId);
    }
  });

  if (!currentPair) {
    statsResults.forEach((report) => {
      if (report.type === "candidate-pair" && report.selected) {
        currentPair = report;
      }
    });
  }

  return currentPair;
}
```

## Specifications

Not part of any specification.
This property is unique to Firefox.

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/selected)
