---
title: 'MDN — Window: history property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/history
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f221b97f310cff54f3ea55dcc896270077380e273ca11d81bf414a2e34e522f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — Window: history property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [History](Web-API-History--03b1b9a6f2.md) · [History: pushState() method](Web-API-History-pushState--0aca46369f.md) · [History: replaceState() method](Web-API-History-replaceState--d480054be2.md) · [History API](Web-API-History_API--cb1219a339.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/history) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/history/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/history/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Window.history`

## Reference text

The `Window.history` read-only property returns a reference to the [History](Web-API-History--03b1b9a6f2.md) object, which provides an interface for manipulating the browser _session history_ (pages visited in the tab or frame that the current page is loaded in).

See [Manipulating the browser history](Web-API-History_API--cb1219a339.md) for examples and details. In particular, that article explains security features of the [pushState()](Web-API-History-pushState--0aca46369f.md) and [replaceState()](Web-API-History-replaceState--d480054be2.md) methods that you should be aware of before using them.

## Value

A reference to the [History](Web-API-History--03b1b9a6f2.md) object.

## Examples

```js
history.back(); // equivalent to clicking back button
history.go(-1); // equivalent to history.back();
```

## Notes

For top-level pages you can see the list of pages in the session history, accessible via the `History` object, in the browser's dropdowns next to the back and forward buttons.

For security reasons the `History` object doesn't allow the non-privileged code to access the [URLs](https://developer.mozilla.org/en-US/docs/Glossary/URL) of other pages in the session history, but it does allow it to navigate the session history.

There is no way to clear the session history or to disable the back/forward navigation from unprivileged code. The closest available solution is the [location.replace()](https://developer.mozilla.org/en-US/docs/Web/API/Location/replace) method, which replaces the current item of the session history with the provided URL.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/history)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/history)
