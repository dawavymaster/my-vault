---
title: 'MDN — WorkerGlobalScope: queueMicrotask() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/queueMicrotask
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 932e18d4e4bbda88abffeca9e6e0e1187e751ca761137ca6990d221bb8346fd1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — WorkerGlobalScope: queueMicrotask() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Asynchronous JavaScript](../learn_web_development/Learn_web_development-Extensions-Async_JS--cb6956a1cd.md) · [Using microtasks in JavaScript with queueMicrotask()](Web-API-HTML_DOM_API-Microtask_guide--f1e36865ae.md) · [Window: queueMicrotask() method](Web-API-Window-queueMicrotask--7dc61a17ca.md) · [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) · [Function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/queueMicrotask) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/queuemicrotask/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/queuemicrotask/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.queueMicrotask`

## Reference text

*[worker availability: see upstream page]*

The **`queueMicrotask()`** method of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface
queues a microtask to be executed at a safe time prior to control returning to the
browser's event loop.

The microtask is a short function which will run after
the current task has completed its work and when there is no other code waiting to be
run before control of the execution context is returned to the browser's event loop.

This lets your code run without interfering with any other, potentially higher
priority, code that is pending, but before the browser regains control over the
execution context, potentially depending on work you need to complete. You can learn
more about how to use microtasks and why you might choose to do so in our [microtask guide](Web-API-HTML_DOM_API-Microtask_guide--f1e36865ae.md).

The importance of microtasks comes in its ability to perform tasks asynchronously but
in a specific order. See [Using microtasks in JavaScript with `queueMicrotask()`](Web-API-HTML_DOM_API-Microtask_guide--f1e36865ae.md) for more details.

Microtasks are especially useful for libraries and frameworks that need to perform
final cleanup or other just-before-rendering tasks.

## Syntax

```js-nolint
queueMicrotask(callback)
```

### Parameters

- `callback`
  - : A [Function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) to be executed when the browser engine determines it is
    safe to call your code. Enqueued microtasks are executed after all pending tasks have
    completed but before yielding control to the browser's event loop.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
queueMicrotask(() => {
  // function contents here
});
```

Taken from the [queueMicrotask spec](https://html.spec.whatwg.org/multipage/timers-and-user-prompts.html#microtask-queuing):

```js
MyElement.prototype.loadData = function (url) {
  if (this._cache[url]) {
    queueMicrotask(() => {
      this._setData(this._cache[url]);
      this.dispatchEvent(new Event("load"));
    });
  } else {
    fetch(url)
      .then((res) => res.arrayBuffer())
      .then((data) => {
        this._cache[url] = data;
        this._setData(data);
        this.dispatchEvent(new Event("load"));
      });
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/queueMicrotask)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/queueMicrotask)

## See also

- [Window.queueMicrotask()](Web-API-Window-queueMicrotask--7dc61a17ca.md)
- [Polyfill of `queueMicrotask()` in `core-js`](https://github.com/zloirock/core-js#queuemicrotask)
- [Using microtasks in JavaScript with queueMicrotask()](Web-API-HTML_DOM_API-Microtask_guide--f1e36865ae.md)
- [Asynchronous JavaScript](../learn_web_development/Learn_web_development-Extensions-Async_JS--cb6956a1cd.md)
- [queueMicrotask explainer](https://github.com/fergald/docs/blob/master/explainers/queueMicrotask.md)
- [Tasks, microtasks, queues and schedules](https://jakearchibald.com/2015/tasks-microtasks-queues-and-schedules/) by Jake Archibald
