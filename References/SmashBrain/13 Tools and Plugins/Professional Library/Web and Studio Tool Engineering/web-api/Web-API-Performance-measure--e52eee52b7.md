---
title: 'MDN — Performance: measure() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance/measure
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2645b035df92dd7f80f64a676271ebf33b464f3a46c6703af6f381e4bf253139
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 962
---

# MDN — Performance: measure() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Event: timeStamp property](Web-API-Event-timeStamp--23de4a67ec.md) · [Performance: now() method](Web-API-Performance-now--d52a9670c0.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance/measure) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/measure/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/measure/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Performance.measure`

## Reference text

*[worker availability: see upstream page]*

The **`measure()`** method creates a named [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md) object representing a time measurement between two marks in the browser's performance timeline.

When measuring between two marks, there is a _start mark_ and _end mark_, respectively.
The named timestamp is referred to as a _measure_.

## Syntax

```js-nolint
measure(measureName)
measure(measureName, startMark)
measure(measureName, startMark, endMark)
measure(measureName, measureOptions)
measure(measureName, measureOptions, endMark)
```

If only `measureName` is specified, the start timestamp is set to zero, and the end timestamp (which is used to calculate the duration) is the value that would be returned by [Performance.now()](Web-API-Performance-now--d52a9670c0.md).

You can use strings to identify [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) objects as start and end marks.

To only provide an `endMark`, you need to provide an empty `measureOptions` object:
`performance.measure("myMeasure", {}, "myEndMarker")`.

### Parameters

- `measureName`
  - : A string representing the name of the measure.

- `measureOptions` *[optional]*
  - : An object that may contain measure options.
    - `detail` *[optional]*
      - : Arbitrary metadata to be included in the measure. Defaults to `null`. Must be [structured-cloneable](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).
        - `devtools`
          - : Some browsers have use a structured `devtools` object within the `detail` object as part of an Extensibility API that surfaces these in custom tracks in performance traces. See the [Chrome's Extensibility API documentation](https://developer.chrome.com/docs/devtools/performance/extension#inject_your_data_with_the_user_timings_api) for more information.
            - `dataType` *[experimental]*
              - : String with a value of `track-entry` (for defining a new track) or `marker` (for defining an entry in a track).
            - `color` *[optional]* *[experimental]*
              - : Defaults to `"primary"`. Must be one of `"primary"`, `"primary-light"`, `"primary-dark"`, `"secondary"`, `"secondary-light"`, `"secondary-dark"`, `"tertiary"`, `"tertiary-light"`, `"tertiary-dark"`, `"error"`.
            - `track` *[optional]* *[experimental]*
              - : String of the name of the custom track (required for `track-entry`)
            - `trackGroup` *[optional]* *[experimental]*
              - : String of the name of the grouping within a custom track (required for `track-entry`)
            - `properties` *[optional]* *[experimental]*
              - : Array of key-value pairs. Values can be any JSON-compatible type.
            - `tooltipText` *[optional]* *[experimental]*
              - : Short description for tooltip.

    - `start` *[optional]*
      - : Timestamp ([DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md)) to be used as the start time, or string that names a [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) to use for the start time.

        If this is a string naming a [PerformanceMark](Web-API-PerformanceMark--828fc97042.md), then it is defined in the same way as `startMark`.

    - `duration` *[optional]*
      - : Duration (in milliseconds) between the start and end mark times. If omitted, this defaults to [performance.now()](Web-API-Performance-now--d52a9670c0.md); the time that has elapsed since the context was created. If provided, you must also specify either `start` or `end` but not both.

    - `end` *[optional]*
      - : Timestamp ([DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md)) to be used as the end time, or string that names a [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) to use for the end time.

        If this is a string naming a [PerformanceMark](Web-API-PerformanceMark--828fc97042.md), then it is defined in the same way as `endMark`.

- `startMark` *[optional]*
  - : A string naming a [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) in the performance timeline. The [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) property of this mark will be used for calculating the measure.

- `endMark` *[optional]*
  - : A string naming a [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) in the performance timeline. The [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) property of this mark will be used for calculating the measure.
    If you want to pass this argument, you must also pass either `startMark` or an empty `measureOptions` object.

### Return value

The [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md) entry that was created.

The returned _measure_ will have the following property values:

- [entryType](Web-API-PerformanceEntry-entryType--775e676772.md) - set to `"measure"`.
- [name](Web-API-PerformanceEntry-name--186f495e5e.md) - set to the `name` argument.
- [startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) - set to:
  - a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md), if specified in `measureOptions.start`.
  - the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) of a start mark, if specified in `measureOptions.start` or `startMark`
  - a timestamp calculated from the `measureOptions.end` and `measureOptions.duration` (if `measureOptions.start` was not specified)
  - 0, if it isn't specified and can't be determined from other values.

- [duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) - set to a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that is the duration of the measure calculated by subtracting the `startTime` from the end timestamp.

  The end timestamp is one of:
  - a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md), if specified in `measureOptions.end`.
  - the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) of an end mark, if one is specified in `measureOptions.end` or `endMark`
  - a timestamp calculated from the `measureOptions.start` and `measureOptions.duration` (if `measureOptions.end` was not specified)
  - the value returned by [Performance.now()](Web-API-Performance-now--d52a9670c0.md), if no end mark is specified or can be determined from other values.

- [detail](Web-API-PerformanceMeasure--d751cd1ed6.md) - set to the value passed in `measureOptions`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : This can be thrown in any case where the start, end or duration might be ambiguous:
    - Both `endMark` and `measureOptions` are specified.
    - `measureOptions` is specified with `duration` but without specifying either `start` or `end`.
    - `measureOptions` is specified with all of `start`, `end`, and `duration`.

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The named mark does not exist.
    - An end mark is specified using either `endMark` or `measureOptions.end`, but there is no [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) in the performance buffer with the matching name.
    - An end mark is specified using either `endMark` or `measureOptions.end`, but it cannot be converted to match that of a read-only attribute in the [PerformanceTiming](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTiming) interface.
    - A start mark is specified using either `startMark` or `measureOptions.start`, but there is no [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) in the performance buffer with the matching name.
    - A start mark is specified using either `startMark` or `measureOptions.start`, but it cannot be converted to match that of a read-only attribute in the [PerformanceTiming](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTiming) interface.

- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The `measureOptions.detail` value is non-`null` and cannot be serialized using the HTML "StructuredSerialize" algorithm.

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : The `measureOptions.detail` value is non-`null` and memory cannot be allocated during serialization using the HTML "StructuredSerialize" algorithm.

## Examples

### Measuring duration between named markers

Given two of your own markers `"login-started"` and `"login-finished"`, you can create a measurement called `"login-duration"` as shown in the following example. The returned [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md) object will then provide a `duration` property to tell you the elapsed time between the two markers.

```js
const loginMeasure = performance.measure(
  "login-duration",
  "login-started",
  "login-finished",
);
console.log(loginMeasure.duration);
```

### Measuring duration with custom start and end times

To do more advanced measurements, you can pass a `measureOptions` parameter. For example, you can use the [`event.timeStamp`](Web-API-Event-timeStamp--23de4a67ec.md) property from a [`click` event](Web-API-Element-click_event--d744aafd10.md) as the start time.

```js
performance.measure("login-click", {
  start: myClickEvent.timeStamp,
  end: myMarker.startTime,
});
```

### Providing additional measurement details

You can use the `details` property to provide additional information of any type. Maybe you want to record which HTML element was clicked, for example.

```js
performance.measure("login-click", {
  detail: { htmlElement: myElement.id },
  start: myClickEvent.timeStamp,
  end: myMarker.startTime,
});
```

### DevTools Extensibility API

For browsers that support the [Extensibility API](https://developer.chrome.com/docs/devtools/performance/extension) you can use the `detail` parameter to provide more details in a `devtools` object that will be used to display this in performance profiles:

```js
const imageProcessingTimeStart = performance.now();

// ... later in your code

performance.measure("Image Processing Complete", {
  start: imageProcessingTimeStart,
  end: performance.now(),
  detail: {
    // This data appears in the "Summary"
    extraInfo: {
      imageId: "xyz-123",
      source: "cache",
      checkUrl: "https://example.com/check/xyz-123",
    },
    // The devtools object controls the track visualization
    devtools: {
      dataType: "track-entry",
      track: "Image Processing Tasks",
      trackGroup: "My Tracks",
      color: "tertiary-dark",
      properties: [
        ["Filter Type", "Gaussian Blur"],
        // Values can be objects, arrays, or other types
        ["Resize Dimensions", { w: 500, h: 300 }],
        // String values that are URLs get linkified
        ["Image URL", "https://example.com/img.png"],
      ],
      tooltipText: "Image processed successfully",
    },
  },
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/measure)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/measure)
