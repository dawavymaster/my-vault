---
title: 'MDN — Event: timeStamp property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Event/timeStamp
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d397e30d48b0bb20d2cf53523485133acb35449a7d979b584f173dfa4b845ae9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — Event: timeStamp property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Event](Web-API-Event--dafe6b375e.md) · [Performance: timeOrigin property](Web-API-Performance-timeOrigin--5950c71a45.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Event/timeStamp) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/event/timestamp/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/event/timestamp/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Event.timeStamp`

## Reference text

*[worker availability: see upstream page]*

The **`timeStamp`** read-only property of the [Event](Web-API-Event--dafe6b375e.md) interface returns the time (in milliseconds) at which the event was created.

## Value

The value is a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the number of milliseconds elapsed from the relevant global object's [time origin](Web-API-Performance-timeOrigin--5950c71a45.md) until the event was created.
Its [precision may be reduced](#reduced_time_precision) to mitigate timing attacks and [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md).

## Example

### HTML

```html
<p>
  Focus this iframe and press any key to get the current timestamp for the
  keypress event.
</p>
<p>timeStamp: <span id="time">-</span></p>
```

### JavaScript

```js
function getTime(event) {
  const time = document.getElementById("time");
  time.firstChild.nodeValue = event.timeStamp;
}
document.body.addEventListener("keypress", getTime);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/timeStamp)

## Reduced time precision

To offer protection against timing attacks and [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md), the precision of `event.timeStamp` may be reduced depending on browser settings.

Fractional milliseconds do not necessarily mean that time precision has not been reduced.

In Chrome, the rounding interval is 0.1 ms, or 0.005 ms in cross-origin-isolated contexts. In Safari, it is 1 ms, or 0.02 ms in cross-origin-isolated contexts.

In Firefox, the `privacy.reduceTimerPrecision` preference is enabled by default and uses a rounding interval of 1 ms, or 0.02 ms in cross-origin-isolated contexts. If `privacy.resistFingerprinting` is enabled, the rounding interval is 16.667 ms or the interval configured by `privacy.resistFingerprinting.reduceTimerPrecision.microseconds`, whichever is larger.

For example, these are possible values in Firefox:

```js
// Reduced time precision (1 ms) in a non-isolated context
event.timeStamp;
// Might be:
// 9934
// 10363
// 11671
// …

// Reduced time precision with `privacy.resistFingerprinting` enabled
event.timeStamp;
// Might be:
// 10000.2
// 10016.867
// 10033.534
// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/timeStamp)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/timeStamp)
