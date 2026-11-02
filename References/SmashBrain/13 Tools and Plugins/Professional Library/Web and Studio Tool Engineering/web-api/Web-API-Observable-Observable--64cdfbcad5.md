---
title: 'MDN — Observable: Observable() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/Observable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 886bc2c06d4b723fdca11dbc40d87a1f3dd11f3189331bb8d2f6f0002fdabe40
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
upstream_status:
- experimental
---

# MDN — Observable: Observable() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) · [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md) · [Subscriber](Web-API-Subscriber--5439e61487.md) · [Subscriber: addTeardown() method](Web-API-Subscriber-addTeardown--fb5b5c156a.md) · [Subscriber: complete() method](Web-API-Subscriber-complete--2ca0abaed1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/Observable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/observable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/observable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.Observable.Observable`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/Observable)

The **`Observable()`** constructor creates a new [Observable](Web-API-Observable--ff7cdb98e5.md) object whose values and lifecycle are controlled by a callback.

## Syntax

```js-nolint
new Observable(callback)
```

### Parameters

- `callback`
  - : A function that starts producing values when a subscription starts. Its return value is ignored. The function is called with the following argument:
    - `subscriber`
      - : A [Subscriber](Web-API-Subscriber--5439e61487.md) used to send values with [next()](Web-API-Subscriber-next--345d7cc772.md), signal completion or an error with [complete()](Web-API-Subscriber-complete--2ca0abaed1.md) or [error()](Web-API-Subscriber-error--cb10ff02f4.md), and register cleanup with [addTeardown()](Web-API-Subscriber-addTeardown--fb5b5c156a.md).

### Return value

A new [Observable](Web-API-Observable--ff7cdb98e5.md) object.

## Description

The constructor does not call `callback` immediately. It runs synchronously when the first observer subscribes. Additional observers share the same [Subscriber](Web-API-Subscriber--5439e61487.md) until it becomes inactive. A later subscription starts the callback again with a new subscriber. See [Creating an observable](Web-API-Observable_API-Creating_observables--65b8d160a6.md) for the subscription lifecycle.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

If `callback` throws an exception, it is passed to `subscriber.error()`. An async callback's returned promise is ignored, so its rejection is not handled automatically. Handle asynchronous errors explicitly and forward them with `subscriber.error()` while the subscriber is active.

## Examples

### Observing element size

This example reports a resizable panel's dimensions using a custom observable backed by [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md). Clicking Stop unsubscribes and disconnects the observer. Click Restart to observe the panel again. See [Observing element size](Web-API-Observable_API-Creating_observables--65b8d160a6.md) for a more detailed explanation.

```html hidden live-sample___constructor-resize
<div id="panel">Drag the corner to resize.</div>
<p></p>
<button>Stop</button>
<button id="restart" disabled>Restart</button>
```

```css hidden live-sample___constructor-resize
#panel {
  width: 200px;
  height: 100px;
  resize: both;
  overflow: auto;
  border: 1px solid;
}
```

```js live-sample___constructor-resize
const panel = document.querySelector("#panel");
const output = document.querySelector("p");
const btn = document.querySelector("button");

const sizes = new Observable((subscriber) => {
  const observer = new ResizeObserver(([entry]) => {
    subscriber.next(entry.contentRect);
  });
  observer.observe(panel);
  subscriber.addTeardown(() => observer.disconnect());
});

const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  sizes.takeUntil(btn.when("click")).subscribe({
    next({ width, height }) {
      output.textContent = `${Math.round(width)} × ${Math.round(height)} pixels`;
    },
    complete() {
      restart.disabled = false;
    },
  });
}

restart.when("click").subscribe(start);
start();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/Observable)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/Observable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/Observable)

## See also

- [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
