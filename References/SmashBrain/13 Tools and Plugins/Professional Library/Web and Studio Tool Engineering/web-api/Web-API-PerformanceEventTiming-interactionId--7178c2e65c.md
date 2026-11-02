---
title: 'MDN — PerformanceEventTiming: interactionId property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming/interactionId
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 000f8d1cd3e68c5d6b5227dfb2a0a1e6070a0073e0b1b18c755ef6f231ca1024
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — PerformanceEventTiming: interactionId property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: contextmenu event](Web-API-Element-contextmenu_event--ab532fbd05.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md) · [Element: keydown event](Web-API-Element-keydown_event--7523c4fd47.md) · [Element: keyup event](Web-API-Element-keyup_event--239c5a6572.md) · [Element: pointerdown event](Web-API-Element-pointerdown_event--c56a6068bc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming/interactionId) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceeventtiming/interactionid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceeventtiming/interactionid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceEventTiming.interactionId`

## Reference text

The read-only **`interactionId`** property of the [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md) interface returns an ID that uniquely identifies a user interaction which triggered a series of associated events.

## Value

A number. For event types where an interaction ID is not calculated the value is 0.

## Description

When a user interacts with a web page, a user interaction (for example a click) usually triggers a sequence of events, such as `pointerdown`, `pointerup`, and `click` events.
To measure the latency of this series of events, the events share the same `interactionId`.

An `interactionId` is only computed for the following event types belonging to a user interaction. It is `0` otherwise.

| Event types                                                                                                                                               | User interaction      |
| --------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------- |
| [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md), [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event), [click](Web-API-Element-click_event--d744aafd10.md) | click / tap / drag    |
| [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md)                                                                                                   | context menu          |
| [input](Web-API-Element-input_event--250b05ab6d.md)                                                                                                               | IME composition input |
| [keydown](Web-API-Element-keydown_event--7523c4fd47.md), [keyup](Web-API-Element-keyup_event--239c5a6572.md)                                                              | key press             |

The `interactionId` is also needed to calculate the [Interaction to next paint](https://developer.mozilla.org/en-US/docs/Glossary/Interaction%20to%20next%20paint) metric, which helps analyze responsiveness to user interaction over the lifetime of a page.

## Examples

### Using interactionId

The following example groups the durations of observed events by interaction ID.
By default, only events with a duration of at least 104 milliseconds are reported.
The `eventLatencies` map can then be used to find events with maximum duration for a user interaction, for example.

```js
// The key is the interaction ID.
const eventLatencies = new Map();

const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    if (entry.interactionId > 0) {
      const interactionId = entry.interactionId;
      if (!eventLatencies.has(interactionId)) {
        eventLatencies.set(interactionId, []);
      }
      eventLatencies.get(interactionId).push(entry.duration);
    }
  });

  // Log the maximum observed event duration for each interaction.
  eventLatencies.forEach((durations, interactionId) => {
    console.log(interactionId, Math.max(...durations));
  });
});

observer.observe({ type: "event", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming/interactionId)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming/interactionId)
