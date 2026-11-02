---
title: MDN — Subscriber
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Subscriber
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ac63db7dd93e21482d69bd55f56c573b51565cbad73065fa392b35046c288128
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 627
upstream_status:
- experimental
---

# MDN — Subscriber

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Observable: Observable() constructor](Web-API-Observable-Observable--64cdfbcad5.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md) · [Observable API](Web-API-Observable_API--85cdaeda1c.md) · [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) · [Subscriber: active property](Web-API-Subscriber-active--d5ce39dafa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Subscriber`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber)

The **`Subscriber`** interface of the [Observable API](Web-API-Observable_API--85cdaeda1c.md) represents a subscription to a stream of observable values, and contains methods to manage the [lifecycle](Web-API-Observable_API-Creating_observables--65b8d160a6.md) of that subscription.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber)

## Instance properties

- [active](Web-API-Subscriber-active--d5ce39dafa.md) *[experimental]*
  - : A boolean value that indicates whether the subscription is active or not.
- [signal](Web-API-Subscriber-signal--b3706e7dd1.md) *[experimental]*
  - : An internally created [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that is aborted when the subscription completes, errors, or all observers unsubscribe.

## Instance methods

- [addTeardown()](Web-API-Subscriber-addTeardown--fb5b5c156a.md) *[experimental]*
  - : Registers a callback to clean up resources when the subscription completes, errors, or all observers unsubscribe.
- [complete()](Web-API-Subscriber-complete--2ca0abaed1.md) *[experimental]*
  - : Closes the subscription and notifies observers that the stream has completed successfully.
- [error()](Web-API-Subscriber-error--cb10ff02f4.md) *[experimental]*
  - : Closes the subscription and notifies observers of an error.
- [next()](Web-API-Subscriber-next--345d7cc772.md) *[experimental]*
  - : Sends a value to the observers of the subscription.

## Description

A `Subscriber` object is passed to the callback supplied to the [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) constructor when the first observer subscribes. Additional observers share this `Subscriber` while it is active. After the subscription completes, errors, or all observers unsubscribe, the next subscription invokes the callback with a new `Subscriber`. You cannot construct a `Subscriber` directly.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

The producer calls `Subscriber.next()`, `Subscriber.error()`, and `Subscriber.complete()` to send values and notifications to observers. The observers define how to handle these notifications through the corresponding callbacks passed to [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md). The producer can also register cleanup callbacks with [Subscriber.addTeardown()](Web-API-Subscriber-addTeardown--fb5b5c156a.md).

## Examples

For additional examples, see [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md).

### Basic `Observable()` example

In this example, we print the numbers 1 to 10 to the page. When the producer completes the subscription, the teardown callback clears the interval, and then the observer's `complete` callback displays a completion message.

#### HTML

The markup includes a single `<p>` element to display the count, and a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) to start the count.

```html live-sample___basic-observer
<button>Start count</button>
<p></p>
```

#### JavaScript

In the JavaScript, we first grab a reference to the `<p>` and `<button>` elements, then register an event listener on the `<button>` so that the count will start when it is clicked:

```js live-sample___basic-observer
const outputElem = document.querySelector("p");
const btn = document.querySelector("button");

btn.addEventListener("click", () => {
  btn.disabled = true;
  const observable = new Observable((subscriber) => {
    let i = 1;
    const interval = setInterval(() => {
      if (i === 11) {
        subscriber.complete();
      } else {
        subscriber.next(i);
      }
      i++;
    }, 500);
    subscriber.addTeardown(() => {
      if (btn.textContent === "Start count") {
        btn.textContent = "Restart count";
      }
      clearInterval(interval);
      btn.disabled = false;
    });
  });

  observable.subscribe({
    next(value) {
      outputElem.textContent = value;
    },
    complete() {
      outputElem.textContent = "Count complete";
    },
  });
});
```

Inside the `click` event handler function:

- We disable the button so that another click cannot start an overlapping count. We then use the [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) constructor to create a new observable. Inside its callback function, we declare a variable `i` with a value of `1`. We then use a [Window.setInterval()](Web-API-Window-setInterval--cb337cff91.md) call to check the value of `i` every 500 milliseconds. If the value has reached `11`, we call the [complete()](Web-API-Subscriber-complete--2ca0abaed1.md) method to complete the subscription. If not, we call [next()](Web-API-Subscriber-next--345d7cc772.md) to send the current count to the observer.
- At the end of the interval, `i` is incremented by 1.
- We also register a teardown callback using [addTeardown()](Web-API-Subscriber-addTeardown--fb5b5c156a.md). Inside it, we change the text on the `<button>` to "Restart count" if it doesn't already say that — this is more suitable if the count has already been run. And more importantly, we clear the interval (via [Window.clearInterval()](https://developer.mozilla.org/en-US/docs/Web/API/Window/clearInterval)) when the subscription ends and re-enable the button for the next count.
- Finally, we subscribe to the observable by calling [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md). Inside the `subscribe()` method's argument, we define the observer callbacks invoked by the `Subscriber` methods in the previous block — the `next()` callback prints the value passed to it to the `<p>` element (`i`, in the code above that calls it), and the `complete()` callback prints "Count complete" to the `<p>` element.

#### Result

The example renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber)

Press the button. Every 500 milliseconds, the current count is printed to the page. After displaying `10`, the next interval callback completes the subscription and displays "Count complete".

The teardown callback changes the button text to "Restart count" and re-enables it before the observer's `complete()` callback runs.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber)

## See also

- [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
