---
title: MDN — Creating custom observables
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable_API/Creating_observables
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a3e81ea25994244a674b8b7a1d499e9e10d39003c2efc5020bc335a14d22220
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1532
---

# MDN — Creating custom observables

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Observable: Observable() constructor](Web-API-Observable-Observable--64cdfbcad5.md) · [Observable API](Web-API-Observable_API--85cdaeda1c.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API/Creating_observables) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable_api/creating_observables/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable_api/creating_observables/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Observable API](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API/Creating_observables)

The [Observable API](Web-API-Observable_API--85cdaeda1c.md) lets you create custom streams of values using the [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) constructor. This guide explains how to produce values, complete a stream, and clean up resources when a subscription ends.

Before proceeding, read [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) to familiarize yourself with subscribing to and consuming observable streams.

## Creating an observable

Like promises, observables are created by passing a callback to the [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) constructor. The callback's job is to do work and push data to the observable's subscribers. The callback isn't called immediately: it's called when the first observer subscribes, either via `subscribe()`, an [aggregation method](Web-API-Observable_API-Using_observables--65559d82df.md), or subscribing to a downstream observable created by a [transformation method](Web-API-Observable_API-Using_observables--65559d82df.md).

The `Observable()` callback receives a [Subscriber](Web-API-Subscriber--5439e61487.md) object. You can call methods on this object to dispatch data to all observers subscribed to the observable. Additional observers share the same underlying subscription until it completes, errors, or all observers unsubscribe. After that, the callback is called again when the next observer subscribes.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

The `Subscriber` object has the following methods:

- [next(value)](Web-API-Subscriber-next--345d7cc772.md): Sends a value to each observer's `next` callback. This can be called any number of times while the subscription is active.
- [complete()](Web-API-Subscriber-complete--2ca0abaed1.md): Ends the subscription successfully and calls each observer's `complete` callback without arguments.
- [error(error)](Web-API-Subscriber-error--cb10ff02f4.md): Ends the subscription with an error and passes the error to each observer's `error` callback. If an observer has no `error` callback, the error is reported as an uncaught error to the [global object](https://developer.mozilla.org/en-US/docs/Glossary/global%20object).
- [addTeardown(callback)](Web-API-Subscriber-addTeardown--fb5b5c156a.md): Registers a callback to clean up resources when the subscription ends. See [Teardown](#teardown) for details.

With a subscription set up, the custom observable can send any number of values by calling `subscriber.next()`, optionally followed by a call to `subscriber.complete()` or `subscriber.error()` to signal that the stream of data is finished.

In this example, we print the numbers 1 to 10 to the page, then print a message to say that the count is complete. We won't show the HTML because it just includes a single `<p>` element to display the count and a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) to start the count.

```html hidden live-sample___basic-constructor-example live-sample___basic-teardown-example
<button>Start count</button>
<p></p>
```

In the JavaScript, we use the [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) constructor to create a new observable. Inside its callback function, we declare a variable `i` with a value of `1`. We then use a [Window.setInterval()](Web-API-Window-setInterval--cb337cff91.md) call to check the value of `i` every `timerInterval` milliseconds. If the value has exceeded the specified number of iterations, we call the `Subscriber.complete()` method to complete the subscription. If not, we call `Subscriber.next()` to send the current value of `i` to the observers. At the end of the interval callback, `i` is incremented by 1.

```js live-sample___basic-constructor-example
function makeTimer(timerInterval, iterations = Infinity) {
  return new Observable((subscriber) => {
    let i = 1;
    const interval = setInterval(() => {
      if (i === iterations + 1) {
        subscriber.complete();
        clearInterval(interval);
      } else {
        subscriber.next(i);
      }
      i++;
    }, timerInterval);
  });
}
```

> [!NOTE]
> This function is not currently production-ready! It allows multiple intervals to be created when the user clicks the button multiple times before the count finishes. We'll fix this problem in the [Teardown](#teardown) section.

Next, we define an `init()` function in which we subscribe to the observable by calling `Observable.subscribe()`. The object passed to `subscribe()` defines the observer's callbacks: `next()` prints the value received from the producer to the `<p>` element, and `complete()` displays a completion message.

```js hidden live-sample___basic-constructor-example live-sample___basic-teardown-example
const outputElem = document.querySelector("p");
const btn = document.querySelector("button");
```

```js live-sample___basic-constructor-example
function init() {
  makeTimer(500, 10).subscribe({
    next(value) {
      outputElem.textContent = value;
    },
    complete() {
      outputElem.textContent = "Count complete; click to restart.";
    },
  });
}
```

Finally, the `init()` function is called in response to the [`click`](Web-API-Element-click_event--d744aafd10.md) event on the `<button>` element, using `when()` and `subscribe()`.

```js live-sample___basic-constructor-example
btn.when("click").subscribe(init);
```

The rendered output looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API/Creating_observables)

Click the button. Every 500 milliseconds, the value of `i` is printed to the page and then incremented by 1. On the next interval after printing `10`, the subscription completes and the paragraph displays "Count complete; click to restart."

> [!NOTE]
> The producer calls methods on the `Subscriber` object to send notifications; the consumer defines the corresponding callbacks in the object passed to `subscribe()`. As you'll see in the next section, cleanup is also registered by the producer, using `Subscriber.addTeardown()` inside the constructor callback.

## Teardown

The [previous example](#creating_an_observable) is not production-ready because subscribing to each new `makeTimer()` observable creates a new interval. If the user clicks the `<button>` multiple times, they will create multiple intervals, all trying to update the same `<p>` element. To fix this, we need to unsubscribe from the previous observable and clear its interval before starting a new count.

First of all, we'll use an `AbortController` to unsubscribe when the user clicks the button again:

```js live-sample___basic-teardown-example
let controller;

function init() {
  controller?.abort();
  controller = new AbortController();
  makeTimer(500, 10).subscribe(
    {
      next(value) {
        outputElem.textContent = value;
      },
      complete() {
        outputElem.textContent = "Count complete; click to restart.";
      },
    },
    { signal: controller.signal },
  );
}

btn.when("click").subscribe(init);
```

The `makeTimer()` observable is stopped, but unfortunately, the interval created inside it is not cleared until the count reaches `11`. This is fine for our example because the interval will eventually clear itself, but in a real-world scenario this could lead to memory leaks and unexpected behavior. We need to make sure that `clearInterval` is called deterministically when the observable becomes inactive, not just when it reaches the termination point. We do this by adding a _teardown_ to the observable.

The teardown logic is passed as a callback to [Subscriber.addTeardown()](Web-API-Subscriber-addTeardown--fb5b5c156a.md):

```js live-sample___basic-teardown-example
function makeTimer(timerInterval, iterations = Infinity) {
  return new Observable((subscriber) => {
    let i = 1;
    const interval = setInterval(() => {
      if (i === iterations + 1) {
        subscriber.complete();
      } else {
        subscriber.next(i);
      }
      i++;
    }, timerInterval);
    subscriber.addTeardown(() => {
      clearInterval(interval);
    });
  });
}
```

The callback registered with `addTeardown()` runs when `Subscriber.complete()` or `Subscriber.error()` closes the subscription, before the observers' completion or error callbacks. It also runs when all observers unsubscribe.

In this case, the teardown callback clears the interval via [Window.clearInterval()](https://developer.mozilla.org/en-US/docs/Web/API/Window/clearInterval), so it stops running as soon as the subscription ends.

The example now renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API/Creating_observables)

Press the `<button>` while the count is running; the count will restart from `1`.

## Producing values synchronously

An observable does not have to wait for an event or asynchronous operation. The constructor callback runs synchronously when a subscription starts, and `subscriber.next()` invokes observers' callbacks synchronously. A subscription can therefore receive values and complete before `subscribe()` returns:

```js
const numbers = new Observable((subscriber) => {
  for (let value = 1; value <= 10; value++) {
    if (!subscriber.active) {
      return;
    }
    subscriber.next(value);
  }
  subscriber.complete();
});

console.log("Before subscribing");
numbers.take(3).subscribe({
  next(value) {
    console.log(value);
  },
  complete() {
    console.log("Complete");
  },
});
console.log("After subscribing");

// Before subscribing
// 1
// 2
// 3
// Complete
// After subscribing
```

After receiving three values, `take(3)` completes its output and unsubscribes from `numbers`. With no observers remaining, the producer's [active](Web-API-Subscriber-active--d5ce39dafa.md) property becomes `false`. Checking it before each iteration stops the producer from doing unnecessary work. This check also handles a subscription started with an already aborted signal.

Calling `subscriber.complete()` or `subscriber.error()` does not stop the producer's JavaScript execution. Use `return`, `break`, or a `Subscriber.active` check to stop producing values when appropriate. Functionality intended to interrupt synchronous production needs to be available before `subscribe()` is called, such as through an `AbortSignal` supplied in its options.

## Canceling asynchronous work

When a consumer unsubscribes, the producer is responsible for stopping work that is no longer needed. For APIs that accept an [AbortSignal](Web-API-AbortSignal--c81bb27051.md), such as [fetch()](Web-API-Window-fetch--920006feb5.md), you can pass [subscriber.signal](Web-API-Subscriber-signal--b3706e7dd1.md) directly. This signal is aborted when the shared subscription ends, including when all observers unsubscribe.

The following function creates an observable that fetches JSON, emits the parsed data, and completes. The request starts when the observable is subscribed to:

```js
function fetchJSON(url) {
  return new Observable((subscriber) => {
    fetch(url, { signal: subscriber.signal })
      .then((response) => {
        if (!response.ok) {
          throw new Error(`Request failed: ${response.status}`);
        }
        return response.json();
      })
      .then((data) => {
        subscriber.next(data);
        subscriber.complete();
      })
      .catch((error) => {
        if (subscriber.active) {
          subscriber.error(error);
        }
      });
  });
}
```

If the subscription ends while the request or response body is pending, aborting `subscriber.signal` cancels that work and causes the fetch or body-reading promise to reject. The rejection handler checks `subscriber.active` before forwarding the error: calling `subscriber.error()` after cancellation would report the error to the global object. While the subscription is active, request and JSON-parsing failures are forwarded to its observers.

The `Observable()` constructor callback is not asynchronous. Its return value is ignored, so returning a promise would not make the observable wait for it or automatically forward its rejection. Instead, this example explicitly calls `next()`, `complete()`, and `error()` from the promise handlers.

We can use `fetchJSON()` in a search pipeline like the one in [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md). Suppose the page contains a search input and a results element:

```js
const searchInput = document.querySelector("input[type='search']");
const results = document.querySelector("#results");

searchInput
  .when("input")
  .map(() => searchInput.value)
  .switchMap((query) =>
    fetchJSON(`/search?q=${encodeURIComponent(query)}`).catch((error) => {
      results.textContent = error.message;
      return [];
    }),
  )
  .subscribe((data) => {
    results.textContent = JSON.stringify(data);
  });
```

Each new input event makes `switchMap()` unsubscribe from the previous inner observable. Because that request has no other observers, its `subscriber.signal` is aborted, canceling the pending request. This both prevents obsolete results from being displayed and stops the underlying work. The inner `catch()` handles request failures without ending the input subscription, so the user can try another search.

## Example: observing element size

Custom observables can wrap APIs that deliver notifications through callbacks. In this example, we wrap a [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md) to create a stream of an element's dimensions. Resizing an element does not fire a `resize` event on that element, so we cannot obtain this stream using `when()`.

### HTML and CSS

The markup contains a resizable panel and a paragraph to display its dimensions, as well as the Stop and Restart buttons. The [resize](../web-css/Web-CSS-Reference-Properties-resize--3ee7927915.md) property lets the user resize the panel by dragging its corner.

```html live-sample___resize-example
<div id="panel">Drag my corner to resize me.</div>
<p id="dimensions"></p>
<button>Stop</button>
<button id="restart" disabled>Restart</button>
```

```css live-sample___resize-example
#panel {
  width: 200px;
  height: 100px;
  min-width: 100px;
  max-width: 90%;
  min-height: 50px;
  max-height: 200px;
  overflow: auto;
  resize: both;
  border: 1px solid;
}
```

### JavaScript

Inside a custom observable's callback, we create a `ResizeObserver` and start observing the panel. Each notification passes the panel's content rectangle to [Subscriber.next()](Web-API-Subscriber-next--345d7cc772.md). We also register a teardown callback to disconnect the `ResizeObserver` when the subscription ends.

In this example, clicking Stop completes the stream returned by `takeUntil()` and unsubscribes its only observer from `sizes`, triggering the teardown. Clicking Restart starts a new subscription and creates a new `ResizeObserver`.

```js live-sample___resize-example
const panel = document.getElementById("panel");
const dimensions = document.getElementById("dimensions");

const sizes = new Observable((subscriber) => {
  const observer = new ResizeObserver(([entry]) => {
    subscriber.next(entry.contentRect);
  });
  observer.observe(panel);
  subscriber.addTeardown(() => observer.disconnect());
});

const stop = document.querySelector("button");
const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  sizes.takeUntil(stop.when("click")).subscribe({
    next({ width, height }) {
      dimensions.textContent = `Content size: ${Math.round(width)} × ${Math.round(height)} pixels`;
    },
    complete() {
      restart.disabled = false;
    },
  });
}

restart.when("click").subscribe(start);
start();
```

Subscribing starts the `ResizeObserver`, which reports the initial size and subsequent size changes. The subscription callback displays these dimensions outside the panel so updating the output does not affect the observed element's size.

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API/Creating_observables)

## See also

- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
