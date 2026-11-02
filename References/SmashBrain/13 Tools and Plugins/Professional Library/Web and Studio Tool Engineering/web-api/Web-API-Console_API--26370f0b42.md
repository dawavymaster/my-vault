---
title: MDN — Console API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Console_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ae1df860c14cc74d0eac5c6f1783b36043243504c6cb6b6a5587a80d18795da9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — Console API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [console](Web-API-console--614132cbee.md) · [console: log() static method](Web-API-console-log_static--e8f16ac90e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Console_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.console`

## Reference text

[MDN DefaultAPISidebar — Console API](https://developer.mozilla.org/en-US/docs/Web/API/Console_API) *[worker availability: see upstream page]*

The Console API provides functionality to allow developers to perform debugging tasks, such as logging messages or the values of variables at set points in your code, or timing how long an operation takes to complete.

## Concepts and usage

The Console API started as a largely proprietary API, with different browsers implementing it, albeit in inconsistent ways. [The Console API spec](https://console.spec.whatwg.org/) was created to define consistent behavior, and all modern browsers eventually settled on implementing this behavior — although some implementations still have their own additional proprietary functions. Find out about these at:

- [Google Chrome DevTools implementation](https://developer.chrome.com/docs/devtools/console/api/)
- [Safari DevTools implementation](https://webkit.org/web-inspector/console-object-api/)

Usage is very simple — the [console](Web-API-console--614132cbee.md) object contains many methods that you can call to perform rudimentary debugging tasks, generally focused around logging various values to the browser's [Web Console](https://firefox-source-docs.mozilla.org/devtools-user/web_console/index.html).

By far the most commonly-used method is [console.log()](Web-API-console-log_static--e8f16ac90e.md), which is used to log the current value contained inside a specific variable.

## Interfaces

- [console](Web-API-console--614132cbee.md)
  - : Provides rudimentary debugging functionality, including logging, stack traces, timers, and counters.

## Examples

```js
let myString = "Hello world";

// Output "Hello world" to the console
console.log(myString);
```

See the [console](Web-API-console--614132cbee.md) reference page for more examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Console_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Console_API)

## See also

- [Tools](https://firefox-source-docs.mozilla.org/devtools-user/index.html)
- [Web Console](https://firefox-source-docs.mozilla.org/devtools-user/web_console/index.html) — how the Web Console in Firefox handles console API calls
- [about:debugging](https://firefox-source-docs.mozilla.org/devtools-user/about_colon_debugging/index.html) — how to see console output when the debugging target is a mobile device
