---
title: MDN — Web performance
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Performance
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00c94311b94941b065724684defcd5fa65a95e63a0ba71f4764ae2368434b3dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3021
---

# MDN — Web performance

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CDN](../glossary/Glossary-CDN--86c95fcbcc.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [HTTP/2](../glossary/Glossary-HTTP_2--1b29724c74.md) · [Packet](../glossary/Glossary-Packet--e2410585e1.md) · [Parse](../glossary/Glossary-Parse--f9d910a246.md) · [Prefetch](../glossary/Glossary-Prefetch--4c7ac8b4d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Performance) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

Web performance is the objective measurements and the perceived user experience of load time and runtime.
Web performance is how long a site takes to load, become interactive and responsive, and how smooth the content is during user interactions.
Performance concerns questions like: Is scrolling smooth? Are buttons responsive? Do pop-ups load quickly and animate fluidly?
The objective measurements include time to load, frames per second, and time to become interactive, and subjective experience means how long it feels like it takes for content to load.

The longer it takes for a site to respond, the more users will abandon the site. It is important to minimize the loading and response times and add additional features to conceal latency by making the experience as available and interactive as possible, as soon as possible, while asynchronously loading in the longer tail parts of the experience.

There are tools, APIs, and best practices that help us measure and improve web performance. We cover them in the following pages.

## Web performance guides

The [Performance guides](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides) are resources that describe how browsers work, what affects performance, and how to measure, optimize, and monitor performance across various aspects of your application.

- [Performance fundamentals](Web-Performance-Guides-Fundamentals--948c0b5eff.md)
  - : Performance means efficiency. In the context of Open Web Apps, this document explains in general what performance is, how the browser platform helps improve it, and what tools and processes you can use to test and improve it.
- [Populating the page: how browsers work](Web-Performance-Guides-How_browsers_work--b1ce4900f0.md)
  - : Users want web experiences with content that is fast to load and smooth to interact with. Therefore, a developer should strive to achieve these two goals.
    To understand how to improve performance and perceived performance, it helps to understand how the browser works.
- [Understanding latency](Web-Performance-Guides-Understanding_latency--f1345d5947.md)
  - : **Latency** is the time it takes for a packet of data to travel from source to a destination. In terms of performance optimization, it's important to optimize to reduce causes of latency and to test site performance emulating high latency to optimize for users with slow or unreliable connections.
- [Recommended Web Performance Timings: How long is too long?](Web-Performance-Guides-How_long_is_too_long--7857dfe74a.md)
  - : There are no clear set rules as to what constitutes a slow pace when loading pages, but there are specific guidelines for indicating content will load (1 second), idling (50ms), animating (16.7ms) and responding to user input (50 to 200ms).
- [Using dns-prefetch](Web-Performance-Guides-dns-prefetch--803244afc9.md)
  - : **`DNS-prefetch`** is an attempt to resolve domain names before resources get requested. This could be a file loaded later or link target a user tries to follow.
- [Navigation and resource timings](Web-Performance-Guides-Navigation_and_resource_timings--5fe038e6f6.md)
  - : **Navigation timings** are metrics measuring a browser's document navigation events. **Resource timings** are detailed network timing measurements regarding the loading of an application's resources. Both provide the same read-only properties, but navigation timing measures the main document's timings whereas the resource timing provides the times for all the assets or resources called in by that main document and the resources' requested resources.
- [Optimizing startup performance](Web-Performance-Guides-Optimizing_startup_performance--5d6dfe44fe.md)
  - : Improving your startup performance is often one of the highest value performance optimizations that can be made.
    Good user experience includes ensuring your app loads quickly. This article provides performance tips and suggestions for both writing new applications and porting applications to the web from other platforms.
- [Critical rendering path](Web-Performance-Guides-Critical_rendering_path--4b4c9fe3d5.md)
  - : The Critical Rendering Path is the sequence of steps the browser goes through to convert the HTML, CSS, and JavaScript into pixels on the screen. Optimizing the critical render path improves render performance.
    The critical rendering path includes the [Document Object Model](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) (DOM), [CSS Object Model](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) (CSSOM), render tree and layout.
- [Lazy loading](Web-Performance-Guides-Lazy_loading--8a97483dd4.md)
  - : **Lazy loading** is a strategy to identify resources as non-blocking (non-critical) and load these only when needed. It's a way to shorten the length of the [critical rendering path](Web-Performance-Guides-Critical_rendering_path--4b4c9fe3d5.md), which translates into reduced page load times.
- [Speculative loading](Web-Performance-Guides-Speculative_loading--90cb44a9d1.md)
  - : **Speculative loading** refers to the practice of performing navigation actions (such as DNS fetching, fetching resources, or rendering documents) before the associated pages are actually visited, based on predictions as to what pages the user is most likely to visit next.
- [Performance budgets](Web-Performance-Guides-Performance_budgets--cae770791c.md)
  - : A performance budget is a limit to prevent regressions. It can apply to a file, a file type, all files loaded on a page, a specific metric (e.g., [Time to Interactive](https://developer.mozilla.org/en-US/docs/Glossary/Time_to_interactive)), a custom metric (e.g., Time to Hero Element), or a threshold over a period of time.
- [Performance Monitoring: RUM vs. synthetic monitoring](Web-Performance-Guides-Rum-vs-Synthetic--a2c989e3e5.md)
  - : **Synthetic monitoring** and **real user monitoring (RUM)** are two approaches for monitoring and providing insight into web performance. RUM and synthetic monitoring provide for different views of performance and have benefits, good use cases and shortfalls. RUM is generally best suited for understanding long-term trends whereas synthetic monitoring is very well suited to regression testing and mitigating shorter-term performance issues during development. In this article we define and compare these two performance monitoring approaches.
- [CSS and JavaScript animation performance](Web-Performance-Guides-CSS_JavaScript_animation_performance--b824ba366b.md)
  - : Animations are critical for a pleasurable user experience on many applications. There are many ways to implement web animations, such as CSS [transitions](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md)/[animations](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md) or JavaScript-based animations (using [requestAnimationFrame()](../web-api/Web-API-Window-requestAnimationFrame--4318688d87.md)). In this article, we analyze the performance differences between CSS-based and JavaScript-based animation.
- [Animation performance and frame rate](Web-Performance-Guides-Animation_performance_and_frame_rate--3d562c298b.md)
  - : Animation on the web can be done via [SVG](../web-api/Web-API-SVGAnimationElement--167c4c221b.md), [JavaScript](../web-api/Web-API-Window-requestAnimationFrame--4318688d87.md), including [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) and [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md), CSS [animation](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), animated GIFs and even animated PNGs and other image types.
    The performance cost of animating a CSS property can vary from one property to another, and animating expensive CSS properties can result in [Jank](https://developer.mozilla.org/en-US/docs/Glossary/Jank) as the browser struggles to hit a smooth [frame rate](https://developer.mozilla.org/en-US/docs/Glossary/FPS).

## Tutorials for beginners

The MDN [Web Performance Learning Area](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md) contains modern, up-to-date tutorials covering Performance essentials. Start here if you are a newcomer to performance:

- [The "why" of web performance](../learn_web_development/Learn_web_development-Extensions-Performance-why_web_performance--fae0a4ec6d.md)
  - : This article discusses why web performance is important for accessibility, user experience and your business goals.
- [What is web performance?](../learn_web_development/Learn_web_development-Extensions-Performance-What_is_web_performa--0d1882c9c5.md)
  - : You know web performance is important, but what factors affect web performance and how is it measured? This article introduces the components of performance, from web page loading and rendering, including how your content makes it into your users' browser to be viewed, to what groups of people we need to consider when thinking about performance.
- [How do users perceive performance?](../learn_web_development/Learn_web_development-Extensions-Performance-Perceived_performanc--3190a89e37.md)
  - : More important than how fast your website is in milliseconds, is how fast your users perceive your site to be. These perceptions are impacted by actual page load time, idling, responsiveness to user interaction, and the smoothness of scrolling and other animations. In this article, we discuss the various loading metrics, animation, and responsiveness metrics, along with best practices to improve user perception, if not the actual timings.
- [Measuring performance](../learn_web_development/Learn_web_development-Extensions-Performance-Measuring_performanc--d58e0afbba.md)
  - : Now that you understand a few performance metrics, we take a deeper dive into performance tools, metrics, and APIs and how we can make performance part of the web development workflow.
- [Multimedia: images](../learn_web_development/Learn_web_development-Extensions-Performance-Multimedia--39138e06e3.md)
  - : The lowest hanging fruit of web performance is often media optimization. Serving different media files based on each user agent's capability, size, and pixel density is possible. In this article we discuss the impact images have on performance, and the methods to reduce the number of bytes sent per image.
- [Multimedia: video](../learn_web_development/Learn_web_development-Extensions-Performance-video--23b8bdcc44.md)
  - : The lowest hanging fruit of web performance is often media optimization. In this article we discuss the impact video content has on performance, and cover tips like removing audio tracks from background videos can improve performance.
- [JavaScript performance optimization](../learn_web_development/Learn_web_development-Extensions-Performance-JavaScript--d8805d12cc.md)
  - : JavaScript, when used properly, can allow for interactive and immersive web experiences — or it can significantly harm download time, render time, in-app performance, battery life, and user experience. This article outlines some JavaScript best practices that should be considered to ensure even complex content is as performant as possible.
- [HTML performance optimization](../learn_web_development/Learn_web_development-Extensions-Performance-HTML--a0536fdfbc.md)
  - : Some attributes and the source order of your markup can impact the performance or your website. By minimizing the number of DOM nodes, making sure the best order and attributes are used for including content such as styles, scripts, media, and third-party scripts, you can drastically improve the user experience. This article looks in detail at how HTML can be used to ensure maximum performance.
- [CSS performance optimization](../learn_web_development/Learn_web_development-Extensions-Performance-CSS--03b038e299.md)
  - : CSS may be a less important optimization focus for improved performance, but there are some CSS features that impact performance more than others. In this article we look at some CSS properties that impact performance and suggested ways of handling styles to ensure performance is not negatively impacted.
- [The business case for web performance](../learn_web_development/Learn_web_development-Extensions-Performance-business_case_for_pe--e825f3bc28.md)
  - : There are many things a developer can do to improve performance, but how fast is fast enough? How can you convince powers that be of the importance of these efforts? Once optimized, how can you ensure bloat doesn't come back? In this article we look at convincing management, developing a performance culture and performance budget, and introduce ways to ensure regressions don't sneak into your code base.
- [Web Performance best practices & tips](../learn_web_development/Learn_web_development-Extensions-Performance-Best_practices--d80aff1ede.md)
  - : This article covers several topics at a basic level and provides links to deeper dives to improve performance for each topic. In addition to front-end topics such as HTML, CSS, JavaScript, and media files, it also covers APIs, developer tools, best practices, and bad practices relating to web performance.

## Performance APIs

The [Performance API](../web-api/Web-API-Performance_API--59b9cc3174.md) is a group of standards used to measure the performance of web applications.
The following pages provide overviews of the Performance APIs including information on how to use them:

- [High precision timing](../web-api/Web-API-Performance_API-High_precision_timing--526a0b2666.md)
  - : The Performance API allows high precision measurements that are based on time in potential sub-millisecond resolution and a stable monotonic clock that is not subject to system clock skew or adjustments.
    The high resolution timers are needed for accurate benchmarking instead of the less precise and non-monotonic [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) timestamps.
- [Long animation frame timing](../web-api/Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)
  - : **Long animation frames** (LoAFs) can impact the user experience of a website.
    They can cause slow user interface (UI) updates, resulting in seemingly unresponsive controls and [janky](https://developer.mozilla.org/en-US/docs/Glossary/Jank) (or non-smooth) animated effects and scrolling, leading to user frustration.
    The [Long Animation Frames API](https://w3c.github.io/long-animation-frames/) allows developers to get information about the long animation frames and better understand their root causes. This article shows how to use the Long Animation Frames API.
- [Monitoring bfcache blocking reasons](../web-api/Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md)
  - : The [PerformanceNavigationTiming.notRestoredReasons](../web-api/Web-API-PerformanceNavigationTiming-notRestoredReasons--5aab0fb961.md) property reports information on why the current document was blocked from using the [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) on navigation.
    Developers can use this information to identify pages that need updates to make them bfcache-compatible, thereby improving site performance.
- [Navigation timing](../web-api/Web-API-Performance_API-Navigation_timing--14fbc75117.md)
  - : Navigation Timing provides metrics associated with navigating from one page to another via the [PerformanceNavigationTiming](../web-api/Web-API-PerformanceNavigationTiming--8894a90058.md) API.
    For example, you can determine how much time it takes to load or unload a document, or log the time it took until [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) construction has finished and interaction with the DOM is possible.
- [Performance data](../web-api/Web-API-Performance_API-Performance_data--afdf77d25b.md)
  - : The Performance API doesn't provide performance data analysis, or visualizations.
    However, the Performance API is integrated well with developer tools and its data is often sent to analytics end points and libraries to record performance metrics which help you to evaluate the data to find performance bottlenecks affecting your users.
    This page provides an overview about what sorts of Performance API data exists, how it is collected, and how it can be accessed.
- [Resource Timing API](../web-api/Web-API-Performance_API-Resource_timing--1b80352855.md)
  - : Resource Timing enables retrieving and analyzing detailed network timing data for the loading of an application's resources.
    An application can use the timing metrics to determine, for example, the length of time it takes to load a specific resource (such as an image or a script) either implicitly as part of page load or explicitly from JavaScript, for example using the [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) API.
- [Server timing](../web-api/Web-API-Performance_API-Server_timing--d7b9a76897.md)
  - : Server-Timing allows servers to communicate metrics about the request-response cycle to the user agent.
    You can collect this information and act on server-side metrics in the same way as all the other metrics processed with the Performance API.
- [User Timing API](../web-api/Web-API-Performance_API-User_timing--66cfae260d.md)
  - : Create application specific timestamps using the [user timing API](../web-api/Web-API-Performance_API-User_timing--66cfae260d.md)'s "mark" and "measure" entry types using [high-precision timestamps](../web-api/Web-API-DOMHighResTimeStamp--f5e466eace.md) that are part of the browser's performance timeline.

### Related APIs

The following APIs are also useful for measuring and influencing page performance:

- [Page Visibility API](../web-api/Web-API-Page_Visibility_API--f315add42b.md)
  - : Provides events you can watch for to know when a document becomes visible or hidden, as well as features to look at the current visibility state of the page.
- [Background Tasks API](../web-api/Web-API-Background_Tasks_API--26ba2d1355.md)
  - : The **Cooperative Scheduling of Background Tasks API** (also referred to as the Background Tasks API or the [`requestIdleCallback()`](../web-api/Web-API-Window-requestIdleCallback--b055af3f32.md) API) provides the ability to queue tasks to be executed automatically by the user agent when it determines that there is free time to do so.
- [Beacon API](../web-api/Web-API-Beacon_API--69f8dc5a5b.md)
  - : The [Beacon](../web-api/Web-API-Beacon_API--69f8dc5a5b.md) interface schedules an asynchronous and non-blocking request to a web server.
- [Intersection Observer API](../web-api/Web-API-Intersection_Observer_API--1f86403826.md)
  - : The Intersection Observer API provides a way to asynchronously observe changes in the intersection of a target element with an ancestor element or with a top-level document's [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md).
    This enabled use cases such as [Timing element visibility](../web-api/Web-API-Intersection_Observer_API-Timing_element_visibility--4fd5055876.md) to get asynchronously notified when elements of interest become visible.
- [Media Capabilities API](../web-api/Web-API-Media_Capabilities_API-Using_the_Media_Capabilities_API--11ff997116.md)
  - : Exposes decoding and encoding abilities of a client device, such as whether media is supported and whether playback should be smooth and power efficient, with real time feedback about playback to better enable adaptive streaming, and access to display property information.
- [Network Information API](../web-api/Web-API-Network_Information_API--ac59281c5a.md)
  - : Information about the system's connection in terms of general connection type (e.g., 'wifi, 'cellular', etc.).
    This can be used to select high definition content or low definition content based on the user's connection.
- [Battery Status API](../web-api/Web-API-Battery_Status_API--0d51033e82.md)
  - : The **Battery API**, provides information about the system's battery charge level and lets you be notified by events that are sent when the battery level or charging status change.
    This can be used to adjust your app's resource usage to reduce battery drain when the battery is low, or to save changes before the battery runs out in order to prevent data loss.
- [Navigator.deviceMemory](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deviceMemory)
  - : The **`deviceMemory`** read-only property of the [Navigator](../web-api/Web-API-Navigator--b2cd0cceb8.md) interface returns the approximate amount of device memory in gigabytes.
- [FetchEvent.preloadResponse](../web-api/Web-API-FetchEvent-preloadResponse--8c151cce4f.md)
  - : The **`preloadResponse`** read-only property of the [FetchEvent](../web-api/Web-API-FetchEvent--91be10df86.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the navigation preload [Response](../web-api/Web-API-Response--3be930f95e.md) if [navigation preload](../web-api/Web-API-NavigationPreloadManager--4ffc939b95.md) was triggered, or `undefined` otherwise.

## Profiling and tooling

- [Firefox Profiler Performance Features](https://profiler.firefox.com/docs/#/)
  - : This website provides information on how to use and understand the performance features in your developer tools, including [Call Tree](https://profiler.firefox.com/docs/#/./guide-ui-tour-panels?id=the-call-tree), [Flame Graph](https://profiler.firefox.com/docs/#/./guide-ui-tour-panels?id=the-flame-graph), [Stack Chart](https://profiler.firefox.com/docs/#/./guide-ui-tour-panels?id=the-stack-chart), [Marker Chart](https://profiler.firefox.com/docs/#/./guide-ui-tour-panels?id=the-marker-chart) and [Network Chart](https://profiler.firefox.com/docs/#/./guide-ui-tour-panels?id=the-network-chart).
- [Profiling with the built-in profiler](https://profiler.firefox.com/docs/#/./guide-getting-started)
  - : Learn how to profile app performance with Firefox's built-in profiler.

## References

### HTML

- [`<picture>`](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md) element
- [`<video>`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element
- [`<source>`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element
- [`<img>`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attributes (like `srcset`) for responsive images
- [`rel="preload"`](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) attribute for preloading content via HTML

### CSS

- [will-change](../web-css/Web-CSS-Reference-Properties-will-change--12f5db4229.md)

### JavaScript

- [DOMContentLoaded](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md)
- [Garbage collection](https://developer.mozilla.org/en-US/docs/Glossary/Garbage_collection)
- [requestAnimationFrame](../web-api/Web-API-Window-requestAnimationFrame--4318688d87.md)

### HTTP

- [Content-encoding](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
- Resource hints via [dns-prefetch](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-DNS-Prefetch-Control), [preconnect](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md), [prefetch](../glossary/Glossary-Prefetch--4c7ac8b4d3.md), and prerender
- [HTTP/2](../web-http/Web-HTTP-Guides-Messages--c4b55980c7.md)
- [Client Hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)

## See also

- [Responsive images](../web-html/Web-HTML-Guides-Responsive_images--7a568dc8f4.md) HTML guide
- [Web Workers API](../web-api/Web-API-Web_Workers_API--375311b38e.md), including [Using Service Workers](../web-api/Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md) and [Using Web Workers](../web-api/Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
- [Offline and background operation](../web-progressive_web_apps/Web-Progressive_web_apps-Guides-Offline_and_background_operation--e19b49ff29.md)
- [Caching](../web-http/Web-HTTP-Guides-Caching--c7a858d8c2.md)
- [Client hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)
- Glossary terms:
  - [Beacon](https://developer.mozilla.org/en-US/docs/Glossary/Beacon)
  - [Brotli compression](https://developer.mozilla.org/en-US/docs/Glossary/Brotli%20compression)
  - [Content Delivery Networks (CDN)](../glossary/Glossary-CDN--86c95fcbcc.md)
  - [Cumulative Layout Shifts (CLS)](https://developer.mozilla.org/en-US/docs/Glossary/CLS)
  - [Code splitting](https://developer.mozilla.org/en-US/docs/Glossary/Code%20splitting)
  - [CSSOM](https://developer.mozilla.org/en-US/docs/Glossary/CSSOM)
  - [Domain sharding](https://developer.mozilla.org/en-US/docs/Glossary/Domain%20sharding)
  - [Effective connection type](https://developer.mozilla.org/en-US/docs/Glossary/Effective%20connection%20type)
  - [First contentful paint (FCP)](https://developer.mozilla.org/en-US/docs/Glossary/First%20contentful%20paint)
  - [First CPU idle](https://developer.mozilla.org/en-US/docs/Glossary/First%20CPU%20idle)
  - [First paint](https://developer.mozilla.org/en-US/docs/Glossary/First%20paint)
  - [gzip_compression](https://developer.mozilla.org/en-US/docs/Glossary/gzip_compression)
  - [HTTP/2](../glossary/Glossary-HTTP_2--1b29724c74.md)
  - [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md)
  - [Interaction to next paint (INP)](https://developer.mozilla.org/en-US/docs/Glossary/Interaction%20to%20next%20paint)
  - [Jank](https://developer.mozilla.org/en-US/docs/Glossary/Jank)
  - [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20contentful%20paint)
  - [Latency](https://developer.mozilla.org/en-US/docs/Glossary/Latency)
  - [Lazy load](https://developer.mozilla.org/en-US/docs/Glossary/Lazy%20load)
  - [Long task](https://developer.mozilla.org/en-US/docs/Glossary/Long%20task)
  - [Lossless compression](https://developer.mozilla.org/en-US/docs/Glossary/Lossless%20compression)
  - [Lossy compression](https://developer.mozilla.org/en-US/docs/Glossary/Lossy%20compression)
  - [Main thread](https://developer.mozilla.org/en-US/docs/Glossary/Main%20thread)
  - [Minification](https://developer.mozilla.org/en-US/docs/Glossary/Minification)
  - [Network throttling](https://developer.mozilla.org/en-US/docs/Glossary/Network%20throttling)
  - [Packet](../glossary/Glossary-Packet--e2410585e1.md)
  - [Page load time](https://developer.mozilla.org/en-US/docs/Glossary/Page%20load%20time)
  - [Page prediction](https://developer.mozilla.org/en-US/docs/Glossary/Page%20prediction)
  - [Parse](../glossary/Glossary-Parse--f9d910a246.md)
  - [Perceived performance](https://developer.mozilla.org/en-US/docs/Glossary/Perceived%20performance)
  - [Prefetch](../glossary/Glossary-Prefetch--4c7ac8b4d3.md)
  - [Prerender](../glossary/Glossary-Prerender--b20e851161.md)
  - [QUIC](../glossary/Glossary-QUIC--1e772d48b2.md)
  - [RAIL](../glossary/Glossary-RAIL--1d14d6c9a2.md)
  - [Real User Monitoring (RUM)](https://developer.mozilla.org/en-US/docs/Glossary/Real%20User%20Monitoring)
  - [Resource Timing](https://developer.mozilla.org/en-US/docs/Glossary/Resource%20Timing)
  - [Round Trip Time (RTT)](https://developer.mozilla.org/en-US/docs/Glossary/Round%20Trip%20Time)
  - [Server Timing](https://developer.mozilla.org/en-US/docs/Glossary/Server%20Timing)
  - [Speculative parsing](https://developer.mozilla.org/en-US/docs/Glossary/Speculative%20parsing)
  - [Speed index](https://developer.mozilla.org/en-US/docs/Glossary/Speed%20index) (and Perceptual Speed Index)
  - [SSL](https://developer.mozilla.org/en-US/docs/Glossary/SSL)
  - [Synthetic monitoring](https://developer.mozilla.org/en-US/docs/Glossary/Synthetic%20monitoring)
  - [TCP handshake](https://developer.mozilla.org/en-US/docs/Glossary/TCP%20handshake)
  - [TCP slow start](https://developer.mozilla.org/en-US/docs/Glossary/TCP%20slow%20start)
  - [Transmission Control Protocol (TCP)](https://developer.mozilla.org/en-US/docs/Glossary/TCP)
  - [Time to first byte (TTFB)](https://developer.mozilla.org/en-US/docs/Glossary/Time%20to%20first%20byte)
  - [Time to interactive (TTI)](https://developer.mozilla.org/en-US/docs/Glossary/Time%20to%20interactive)
  - [TLS](../glossary/Glossary-TLS--e0a20952b0.md)
  - [Tree shaking](https://developer.mozilla.org/en-US/docs/Glossary/Tree%20shaking)
  - [Web performance](https://developer.mozilla.org/en-US/docs/Glossary/Web%20performance)
- [Performance in Firefox Developer Tools](https://profiler.firefox.com/docs/#/)
