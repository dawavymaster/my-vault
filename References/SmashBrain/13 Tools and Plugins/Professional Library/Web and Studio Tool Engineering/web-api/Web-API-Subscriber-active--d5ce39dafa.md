---
title: 'MDN — Subscriber: active property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/active
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd40b796b5348b8779e0dc33d08352ccf58ee22672ba6ecc2897991e989ecba7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
upstream_status:
- experimental
---

# MDN — Subscriber: active property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md) · [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [Subscriber](Web-API-Subscriber--5439e61487.md) · [Subscriber: complete() method](Web-API-Subscriber-complete--2ca0abaed1.md) · [Subscriber: error() method](Web-API-Subscriber-error--cb10ff02f4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/active) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/active/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/active/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Subscriber.active`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/active)

The **`active`** read-only property of the [Subscriber](Web-API-Subscriber--5439e61487.md) interface indicates whether the subscription can still send values to observers.

## Value

A boolean that is `true` while the subscription is active and `false` after it ends.

## Description

A subscriber becomes inactive when [Subscriber.complete()](Web-API-Subscriber-complete--2ca0abaed1.md) or [Subscriber.error()](Web-API-Subscriber-error--cb10ff02f4.md) is called, or when all observers [unsubscribe](Web-API-Observable_API-Using_observables--65559d82df.md). Unsubscribing one observer does not make the subscriber inactive if other observers remain. The value is already `false` when teardown callbacks and the observers' `complete` or `error` callbacks run.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

If an already aborted signal is passed to [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md) when starting a new subscription, the producer callback receives an inactive `Subscriber`.

## Examples

### Demonstrating the value of `active` throughout the lifecycle

This example counts from 1 to 10 and displays whether the subscription is active.

```html hidden live-sample___basic-active
<button class="count">Start count</button>
<button class="abort" disabled>Abort count</button>
<p class="countOutput">Count not started</p>
<p class="active">Observable subscription active: false</p>
```

In the producer callback, we display the initial `active` value and start an interval. After sending the numbers 1 to 10, we call `complete()`. The teardown callback clears the interval and displays the updated `active` value. It runs both when the count completes and when the user aborts it.

```js live-sample___basic-active
const outputElem = document.querySelector(".countOutput");
const activeStatus = document.querySelector(".active");
const countBtn = document.querySelector(".count");
const abortBtn = document.querySelector(".abort");
let controller;

function init() {
  controller = new AbortController();

  const observable = new Observable((subscriber) => {
    countBtn.textContent = "Counting...";
    countBtn.disabled = true;
    abortBtn.disabled = false;
    activeStatus.textContent = `Observable subscription active: ${subscriber.active}`;

    let i = 1;
    const interval = setInterval(() => {
      if (i > 10) {
        subscriber.complete();
      } else {
        subscriber.next(i++);
      }
    }, 500);

    subscriber.addTeardown(() => {
      clearInterval(interval);
      activeStatus.textContent = `Observable subscription active: ${subscriber.active}`;
      countBtn.textContent = "Restart count";
      countBtn.disabled = false;
      abortBtn.disabled = true;
    });
  });

  observable.subscribe(
    {
      next(value) {
        outputElem.textContent = value;
      },
      complete() {
        outputElem.textContent = "Count complete";
      },
    },
    { signal: controller.signal },
  );
}

countBtn.addEventListener("click", init);
abortBtn.addEventListener("click", () => {
  controller.abort();
  outputElem.textContent = "Count aborted";
});
```

The signal passed to `subscribe()` lets the abort button unsubscribe the observer. Aborting does not invoke the observer's `complete` callback, so the abort button's handler sets the output to "Count aborted" itself.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/active)

Press the start button to begin a count. The `active` value becomes `true` when the subscription starts and `false` when it completes or is aborted.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/active)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/active)

## See also

- [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
