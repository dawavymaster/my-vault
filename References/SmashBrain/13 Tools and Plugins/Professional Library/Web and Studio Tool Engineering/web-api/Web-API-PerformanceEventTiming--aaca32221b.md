---
title: MDN — PerformanceEventTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bc7b72893e23d5e208cc3de7b733e3c212bc23824f0ff3129221b65207744420
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 776
---

# MDN — PerformanceEventTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Element: auxclick event](Web-API-Element-auxclick_event--7020df6a04.md) · [Element: beforeinput event](Web-API-Element-beforeinput_event--12027d4ebf.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: contextmenu event](Web-API-Element-contextmenu_event--ab532fbd05.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceeventtiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceeventtiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceEventTiming`

## Reference text

The `PerformanceEventTiming` interface of the Event Timing API provides insights into the latency of certain event types triggered by user interaction.

This interface inherits methods and properties from its parent, [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md):

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming)

## Constructor

This interface has no constructor on its own. See the [example below](#getting_event_timing_information) for how to typically get the information the `PerformanceEventTiming` interface holds.

## Instance properties

This interface extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties for event timing performance entry types by qualifying them as follows:

- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time from `startTime` to the next rendering paint (rounded to the nearest 8ms).
- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]*
  - : Returns `"event"` (for long events) or `"first-input"` (for the first user interaction).
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]*
  - : Returns the associated event's type.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the associated event's [`timestamp`](Web-API-Event-timeStamp--23de4a67ec.md) property. This is the time the event was created and can be considered as a proxy for the time the user interaction occurred.

This interface also supports the following properties:

- [PerformanceEventTiming.cancelable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming/cancelable) *[read-only]*
  - : Returns the associated event's [`cancelable`](Web-API-Event-cancelable--d4f5d465e5.md) property.
- [PerformanceEventTiming.interactionId](Web-API-PerformanceEventTiming-interactionId--7178c2e65c.md) *[read-only]*
  - : Returns the ID that uniquely identifies the user interaction which triggered the associated event.
- [PerformanceEventTiming.processingStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming/processingStart) *[read-only]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time at which event dispatch started. To measure the time between a user action and the time the event handler starts to run, calculate `processingStart-startTime`.
- [PerformanceEventTiming.processingEnd](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming/processingEnd) *[read-only]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time at which the event dispatch ended. To measure the time the event handler took to run, calculate `processingEnd-processingStart`.
- [PerformanceEventTiming.target](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming/target) *[read-only]*
  - : Returns the associated event's last target, if it is not removed.

## Instance methods

- [PerformanceEventTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming/toJSON)
  - : Overrides the [PerformanceEntry.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/toJSON) method to return a JSON representation of the `PerformanceEventTiming` object.

## Description

This API enables visibility into slow events by providing event timestamps and duration for certain event types ([see below](#events_exposed)). For example, you can monitor the time between a user action and the start of its event handler, or the time an event handler takes to run.

This API is particularly useful for measuring the [Interaction to Next Paint](https://developer.mozilla.org/en-US/docs/Glossary/Interaction%20to%20Next%20Paint) (INP): the longest time (minus some outliers) from the point when a user interacts with your app to the point until the browser was actually able to respond to that interaction.

You typically work with `PerformanceEventTiming` objects by creating a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) instance and then calling its [`observe()`](Web-API-PerformanceObserver-observe--df92b05195.md) method, passing in `"event"` or `"first-input"` as the value of the [`type`](Web-API-PerformanceEntry-entryType--775e676772.md) option. The `PerformanceObserver` object's callback will then be called with a list of `PerformanceEventTiming` objects which you can analyze. See the [example below](#getting_event_timing_information) for more.

By default, `PerformanceEventTiming` entries are exposed when their `duration` is 104ms or greater. Research suggests that user input that is not handled within 100ms is considered slow and 104ms is the first multiple of 8 greater than 100ms (for security reasons, this API is rounded to the nearest multiple of 8ms).
However, you can set the [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) to a different threshold using the `durationThreshold` option in the [`observe()`](Web-API-PerformanceObserver-observe--df92b05195.md) method.

### Events exposed

The following event types are exposed by the Event Timing API:

<table>
  <tbody>
    <tr>
      <th scope="row">Click events</th>
      <td>
        [auxclick](Web-API-Element-auxclick_event--7020df6a04.md),
        [click](Web-API-Element-click_event--d744aafd10.md),
        [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md),
        [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
      </td>
    </tr>
    <tr>
      <th scope="row">Composition events</th>
      <td>
        [compositionend](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionend_event),
        [compositionstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionstart_event),
        [compositionupdate](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionupdate_event)
      </td>
    </tr>
    <tr>
      <th scope="row">Drag &amp; drop events</th>
      <td>
        [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event),
        [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md),
        [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md),
        [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md),
        [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event),
        [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md)
      </td>
    </tr>
    <tr>
      <th scope="row">Input events</th>
      <td>
        [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md),
        [input](Web-API-Element-input_event--250b05ab6d.md)
      </td>
    </tr>
    <tr>
      <th scope="row">Keyboard events</th>
      <td>
        [keydown](Web-API-Element-keydown_event--7523c4fd47.md),
        [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event),
        [keyup](Web-API-Element-keyup_event--239c5a6572.md)
      </td>
    </tr>
    <tr>
      <th scope="row">Mouse events</th>
      <td>
        [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md),
        [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md),
        [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md),
        [mouseout](Web-API-Element-mouseout_event--32527dfa98.md),
        [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event),
        [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
      </td>
    </tr>
    <tr>
      <th scope="row">Pointer events</th>
      <td>
        [pointerover](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerover_event),
        [pointerenter](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerenter_event),
        [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md),
        [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event),
        [pointercancel](Web-API-Element-pointercancel_event--a6a629fcce.md),
        [pointerout](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerout_event),
        [pointerleave](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerleave_event),
        [gotpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/gotpointercapture_event),
        [lostpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/lostpointercapture_event)
      </td>
    </tr>
    <tr>
      <th scope="row">Touch events</th>
      <td>
        [touchstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event),
        [touchend](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchend_event),
        [touchcancel](Web-API-Element-touchcancel_event--bff648eaa3.md)
      </td>
    </tr>
  </tbody>
</table>

Note that the following events are not included in the list because they are continuous events and no meaningful event counts or performance metrics can be obtained at this point: [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md), [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md),
[pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md), [touchmove](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchmove_event), [wheel](Web-API-Element-wheel_event--4e1097ed75.md), [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md).

To get a list of all exposed events, you can also look up keys in the [performance.eventCounts](https://developer.mozilla.org/en-US/docs/Web/API/performance/eventCounts) map:

```js
const exposedEventsList = [...performance.eventCounts.keys()];
```

## Examples

### Getting event timing information

To get event timing information, create a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) instance and then call its [`observe()`](Web-API-PerformanceObserver-observe--df92b05195.md) method, passing in `"event"` or `"first-input"` as the value of the [`type`](Web-API-PerformanceEntry-entryType--775e676772.md) option. You also need to set `buffered` to `true` to get access to events the user agent buffered while constructing the document. The `PerformanceObserver` object's callback will then be called with a list of `PerformanceEventTiming` objects which you can analyze.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    // Full duration
    const duration = entry.duration;

    // Input delay (before processing event)
    const delay = entry.processingStart - entry.startTime;

    // Synchronous event processing time
    // (between start and end dispatch)
    const eventHandlerTime = entry.processingEnd - entry.processingStart;
    console.log(`Total duration: ${duration}`);
    console.log(`Event delay: ${delay}`);
    console.log(`Event handler duration: ${eventHandlerTime}`);
  });
});

// Register the observer for events
observer.observe({ type: "event", buffered: true });
```

You can also set a different [`durationThreshold`](Web-API-PerformanceObserver-observe--df92b05195.md). The default is 104ms and the minimum possible duration threshold is 16ms.

```js
observer.observe({ type: "event", durationThreshold: 16, buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming)

## See also

- [Intersection Observer API](Web-API-Intersection_Observer_API--1f86403826.md)
- [Page Visibility API](Web-API-Page_Visibility_API--f315add42b.md)
