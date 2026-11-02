---
title: MDN — PerformanceServerTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5e1aa59437089cdcc642816b075e73e8c389ec40f3fc176881b97b7e8c957df
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — PerformanceServerTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceResourceTiming: serverTiming property](Web-API-PerformanceResourceTiming-serverTiming--8fbd638d19.md) · [Server-Timing header](../web-http/Web-HTTP-Reference-Headers-Server-Timing--accc6006bc.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceservertiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceservertiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceServerTiming`

## Reference text

*[worker availability: see upstream page]**[secure context required]*

The **`PerformanceServerTiming`** interface surfaces server metrics that are sent with the response in the [Server-Timing](../web-http/Web-HTTP-Reference-Headers-Server-Timing--accc6006bc.md) HTTP header.

This interface is restricted to the same origin, but you can use the [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) header to specify the domains that are allowed to access the server metrics. Note that this interface is only available in secure contexts (HTTPS) in some browsers.

## Instance properties

- [PerformanceServerTiming.description](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming/description) *[read-only]*
  - : A string value of the server-specified metric description, or an empty string.
- [PerformanceServerTiming.duration](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming/duration) *[read-only]*
  - : A double that contains the server-specified metric duration, or value `0.0`.
- [PerformanceServerTiming.name](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming/name) *[read-only]*
  - : A string value of the server-specified metric name.

## Instance methods

- [PerformanceServerTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming/toJSON)
  - : Returns a JSON-serializable plain object representing the `PerformanceServerTiming` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

Given a server that sends the [Server-Timing](../web-http/Web-HTTP-Reference-Headers-Server-Timing--accc6006bc.md) header, for example a Node.js server like this:

```js
const http = require("http");

function requestHandler(request, response) {
  const headers = {
    "Server-Timing": `
      cache;desc="Cache Read";dur=23.2,
      db;dur=53,
      app;dur=47.2
    `.replace(/\n/g, ""),
  };
  response.writeHead(200, headers);
  response.write("");
  return setTimeout(() => {
    response.end();
  }, 1000);
}

http.createServer(requestHandler).listen(3000).on("error", console.error);
```

The `PerformanceServerTiming` entries are now observable from JavaScript via the [PerformanceResourceTiming.serverTiming](Web-API-PerformanceResourceTiming-serverTiming--8fbd638d19.md) property and live on `navigation` and `resource` entries.

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `navigation` and `resource` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    entry.serverTiming.forEach((serverEntry) => {
      console.log(
        `${serverEntry.name} (${serverEntry.description}) duration: ${serverEntry.duration}`,
      );
      // Logs "cache (Cache Read) duration: 23.2"
      // Logs "db () duration: 53"
      // Logs "app () duration: 47.2"
    });
  });
});

["navigation", "resource"].forEach((type) =>
  observer.observe({ type, buffered: true }),
);
```

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `navigation` and `resource` performance entries present in the browser's performance timeline at the time you call this method:

```js
for (const entryType of ["navigation", "resource"]) {
  for (const { name: url, serverTiming } of performance.getEntriesByType(
    entryType,
  )) {
    if (serverTiming) {
      for (const { name, description, duration } of serverTiming) {
        console.log(`${name} (${description}) duration: ${duration}`);
        // Logs "cache (Cache Read) duration: 23.2"
        // Logs "db () duration: 53"
        // Logs "app () duration: 47.2"
      }
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming)

## See also

- [Server-Timing](../web-http/Web-HTTP-Reference-Headers-Server-Timing--accc6006bc.md)
- [PerformanceResourceTiming.serverTiming](Web-API-PerformanceResourceTiming-serverTiming--8fbd638d19.md)
