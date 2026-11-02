---
title: 'MDN — Observable: finally() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/finally
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 29686fc15da0088b03ed74c583c09b452694f5c4ce47c109ee5a92f50f7bd233
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
upstream_status:
- experimental
---

# MDN — Observable: finally() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: catch() method](Web-API-Observable-catch--94f115dd17.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [Subscriber](Web-API-Subscriber--5439e61487.md) · [Subscriber: addTeardown() method](Web-API-Subscriber-addTeardown--fb5b5c156a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/finally) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/finally/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/finally/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.finally`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/finally)

The **`finally()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a new observable that mirrors the source observable and calls a callback when its subscription ends.

## Syntax

```js-nolint
finally(callback)
```

### Parameters

- `callback`
  - : A function to execute when the subscription ends through completion, an error, or all observers unsubscribing. The function is called without arguments. Its return value is ignored.

### Return value

A new [Observable](Web-API-Observable--ff7cdb98e5.md). When subscribed to, it emits the source observable's values and forwards its completion or error, running `callback` when the subscription ends.

## Description

Like other observable-returning operators, this method is lazy: calling it creates a new observable without subscribing to the source. Processing starts when the returned observable is subscribed to.

The callback is registered as a teardown on the returned observable's [Subscriber](Web-API-Subscriber--5439e61487.md). It runs synchronously before the observers' completion or error callbacks, and also runs if all observers unsubscribe. For details on teardown behavior, see [Subscriber.addTeardown()](Web-API-Subscriber-addTeardown--fb5b5c156a.md).

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

If `callback` throws an exception, it is reported to the global object without changing the stream's completion or error. A returned promise is not awaited, and its rejection is not handled by `finally()`.

## Examples

### Using finally()

This example displays mouse coordinates until the Stop button is clicked. The `finally()` callback adds a message when coordinate reporting ends. Click Restart after the stream ends to try again.

```html hidden live-sample___basic-finally
<button>Stop</button>
<p>Move the mouse</p>
<button id="restart" disabled>Restart</button>
```

```css hidden live-sample___basic-finally
html {
  height: 100%;
}

body {
  box-sizing: border-box;
  min-height: 100%;
  margin: 0;
  padding: 8px;
}
```

```js live-sample___basic-finally
const btn = document.querySelector("button");
const output = document.querySelector("p");

const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  output.textContent = "Move the mouse";
  document.body
    .when("mousemove")
    .takeUntil(btn.when("click"))
    .finally(() => {
      restart.disabled = false;
      output.textContent += " — Reporting stopped.";
    })
    .subscribe((event) => {
      output.textContent = `${event.clientX},${event.clientY}`;
    });
}

restart.when("click").subscribe(start);
start();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/finally)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/finally)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/finally)

## See also

- [Observable.catch()](Web-API-Observable-catch--94f115dd17.md)
- [Subscriber.addTeardown()](Web-API-Subscriber-addTeardown--fb5b5c156a.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
