---
title: 'MDN — RTCIceCandidateStats: deleted property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/deleted
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 08b8db6ccc8c6b57a30227e4fb83a0bbd5b72fb1d1ffd66087634b5674d5b3c0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — RTCIceCandidateStats: deleted property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md) · [Window: setInterval() method](Web-API-Window-setInterval--cb337cff91.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/deleted) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatestats/deleted/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatestats/deleted/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_local-candidate.deleted`

## Reference text

The [RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md) dictionary's
**`deleted`** property indicates whether or not the candidate
has been deleted or released.

## Value

A Boolean value indicating whether or not the candidate has been deleted or released.
If this value is `true`, the candidate described by the
[RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md) object is no longer under consideration. The exact
meaning varies depending on the type of candidate:

- Local candidate
  - : A value of `true` means the candidate has been deleted as described by
    [RFC 5245](https://www.rfc-editor.org/rfc/rfc5245.html).
- Host candidate
  - : A value of `true` indicates that the candidate's network resources have
    been released. This generally mean that any associated socket(s) have been closed and
    released.
- Remote (TURN) candidate
  - : A value of `true` means the candidate's [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) allocation
    is no longer active.

The net result is the same; the candidate is no longer under consideration if this
value is `true`.

## Examples

In this example, [setInterval()](Web-API-Window-setInterval--cb337cff91.md)
is used to set up a function that runs periodically to display the latest statistics for
candidates. Only candidates which have not been deleted are included in the output.

```js
setInterval(() => {
  myPeerConnection.getStats(null).then((stats) => {
    let statsOutput = "";

    stats.forEach((report) => {
      if (
        (stats.type === "local-candidate" ||
          stats.type === "remote.candidate") &&
        !stats.deleted
      ) {
        statsOutput +=
          `<h2>Report: ${report.type}</h3>\n<strong>ID:</strong> ${report.id}<br>\n` +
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
      }
    });

    document.querySelector(".stats-box").innerHTML = statsOutput;
  });
}, 1000);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/deleted)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/deleted)
