---
title: MDN — Performance APIs
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a04b5e7d58d2ed61709f96bbef5ab7b2f916c5c3aa2c746d221a0dc145e312be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 833
---

# MDN — Performance APIs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md) · [EventCounts](Web-API-EventCounts--ca41efa52c.md) · [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) · [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) · [LayoutShift](Web-API-LayoutShift--923ea952f1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `['https://wicg.github.io/element-timing/', 'https://w3c.github.io/event-timing/', 'https://w3c.github.io/hr-time/', 'https://w3c.github.io/largest-contentful-paint/', 'https://wicg.github.io/layout-instability/', 'https://w3c.github.io/longtasks/', 'https://w3c.github.io/navigation-timing/', 'https://w3c.github.io/paint-timing/', 'https://w3c.github.io/performance-timeline/', 'https://w3c.github.io/resource-timing/', 'https://w3c.github.io/server-timing/', 'https://wicg.github.io/soft-navigations/', 'https://w3c.github.io/user-timing/', 'https://w3c.github.io/long-animation-frames/', 'https://wicg.github.io/performance-measure-memory/', 'https://html.spec.whatwg.org/multipage/interaction.html#the-visibilitystateentry-interface', 'https://html.spec.whatwg.org/multipage/nav-history-apis.html#the-notrestoredreasons-interface']`

## Reference text

[MDN DefaultAPISidebar — Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API)*[worker availability: see upstream page]*

The Performance API is a group of standards used to measure the performance of web applications.

## Concepts and usage

To ensure web applications are fast, it's important to measure and analyze various performance metrics. The Performance API provides important built-in metrics and the ability to add your own measurements to the browser's performance timeline. The performance timeline contains high precision timestamps and can be displayed in developer tools. You can also send its data to analytics end points to record performance metrics over time.

Each performance metric is represented by a single [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md). A performance entry has a `name`, a `duration`, a `startTime`, and a `type`. All performance metrics extend the `PerformanceEntry` interface and qualify it further.

Most of the performance entries are recorded for you without you having to do anything, and are then accessible either through [Performance.getEntries()](Web-API-Performance-getEntries--2d7171829b.md) or (preferably) through [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md). For example, [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md) entries are recorded for events that take longer than a set threshold. But the Performance API also enables you to define and record your own custom events, using the [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) and [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md) interfaces.

The main [Performance](Web-API-Performance--756d1d4876.md) interface is available in both [Window](https://developer.mozilla.org/en-US/docs/Web/API/Window/performance) and [Worker](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/performance) global scopes, and enables you to add custom performance entries, to clear performance entries, and to retrieve performance entries.

The [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) interface enables you to listen for various types of performance entry as they are recorded.

For more conceptual information, see the [Performance API guides](#guides) below.

[Source image: UML diagram of Performance APIs](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/diagram.svg)

## Reference

The following interfaces are present in the Performance API:

- [EventCounts](Web-API-EventCounts--ca41efa52c.md)
  - : A read-only map returned by [performance.eventCounts](https://developer.mozilla.org/en-US/docs/Web/API/performance/eventCounts) containing the number of events which have been dispatched per event type.
- [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) *[experimental]*
  - : Measures the render time of [contentful paints](https://developer.mozilla.org/en-US/docs/Glossary/contentful%20paint) attributed to an interaction.
- [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md)
  - : Measures the render time of the largest image or text block visible within the viewport, recorded from when the page first begins to load.
- [LayoutShift](Web-API-LayoutShift--923ea952f1.md) *[experimental]*
  - : Provides insights into the layout stability of web pages based on movements of the elements on the page.
- [LayoutShiftAttribution](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShiftAttribution) *[experimental]*
  - : Provides debugging information about elements which have shifted. This is available through [LayoutShift](Web-API-LayoutShift--923ea952f1.md) entries.
- [NotRestoredReasonDetails](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasonDetails) *[experimental]*
  - : Represents a single reason why a navigated page was blocked from using the back/forward cache ([bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)). This is available through [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) entries.
- [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) *[experimental]*
  - : Provides report data containing reasons why the current document was blocked from using the back/forward cache ([bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)) on navigation. This is available through [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) entries.
- [Performance](Web-API-Performance--756d1d4876.md)
  - : Main interface to access performance measurements. Available to window and worker contexts using [Window.performance](https://developer.mozilla.org/en-US/docs/Web/API/Window/performance) or [WorkerGlobalScope.performance](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/performance).
- `PerformanceContainerTiming` *[experimental]*
  - : Measures rendering timestamps of specific containers of multiple elements.
- [PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md) *[experimental]*
  - : Measures rendering timestamps of specific elements.
- [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md)
  - : An entry on the performance timeline encapsulating a single performance metric. All performance metrics inherit from this interface.
- [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md)
  - : Measures latency of events and [Interaction to Next Paint](https://developer.mozilla.org/en-US/docs/Glossary/Interaction%20to%20Next%20Paint) (INP).
- [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) *[experimental]*
  - : Provides metrics on [long animation frames (LoAFs)](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md) that occupy rendering and block other tasks from being executed.
- [PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md) *[experimental]*
  - : Provides metrics on [long tasks](https://developer.mozilla.org/en-US/docs/Glossary/Long_task) that occupy rendering and block other tasks from being executed.
- [PerformanceMark](Web-API-PerformanceMark--828fc97042.md)
  - : Custom marker for your own entry on the performance timeline.
- [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md)
  - : Custom time measurement between two performance entries.
- [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md)
  - : Measures document navigation events, like how much time it takes to load a document.
- [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md)
  - : Listens for new performance entries as they are recorded in the performance timeline.
- [PerformanceObserverEntryList](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList)
  - : List of entries that were observed in a performance observer.
- [PerformancePaintTiming](Web-API-PerformancePaintTiming--6e97975a0e.md)
  - : Measures render operations during web page construction.
- [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md)
  - : Measures network loading metrics such as redirect start and end times, fetch start, DNS lookup start and end times, response start and end times for resources such as images, scripts, fetch calls, etc.
- [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) *[experimental]*
  - : Provides metrics on individual scripts causing [long animation frames (LoAFs)](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md).
- [PerformanceServerTiming](Web-API-PerformanceServerTiming--15d684a733.md)
  - : Surfaces server metrics sent with the response in the [Server-Timing](../web-http/Web-HTTP-Reference-Headers-Server-Timing--accc6006bc.md) HTTP header. This is available through [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) and [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) entries.
- [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) *[experimental]*
  - : Measures when [Soft Navigations](https://developer.mozilla.org/en-US/docs/Glossary/Soft%20Navigation) occur.
- [TaskAttributionTiming](Web-API-TaskAttributionTiming--8642189c86.md) *[experimental]*
  - : Identifies the type of task and the container that is responsible for a [long task](https://developer.mozilla.org/en-US/docs/Glossary/long%20task). This is available through [PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md) entries.
- [VisibilityStateEntry](Web-API-VisibilityStateEntry--b0c98b9bea.md)
  - : Measures the timing of page visibility state changes, i.e., when a tab changes from the foreground to the background or vice versa.

## Guides

The following guides help you to understand key concepts of the Performance API and provide an overview about its abilities:

- [Performance data](Web-API-Performance_API-Performance_data--afdf77d25b.md): Collecting, accessing, and working with performance data.
- [High precision timing](Web-API-Performance_API-High_precision_timing--526a0b2666.md): Measuring with high precision time and monotonic clocks.
- [Resource timing](Web-API-Performance_API-Resource_timing--1b80352855.md): Measuring network timing for fetched resources, such as images, CSS, and JavaScript.
- [Navigation timing](Web-API-Performance_API-Navigation_timing--14fbc75117.md): Measuring navigation timing of a document.
- [User timing](Web-API-Performance_API-User_timing--66cfae260d.md): Measuring and recording performance data custom to your application.
- [Server timing](Web-API-Performance_API-Server_timing--d7b9a76897.md): Collecting server-side metrics.
- [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md): Collecting metrics on long animation frames (LoAFs) and their causes.
- [Monitoring bfcache blocking reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md): Reporting on why the current document was blocked from using the back/forward cache ([bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API)

## See also

- [Web performance](../web-performance/Web-Performance--52fd4fa095.md)
- [Learn: Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md)
