---
title: MDN — Observable
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 214ff9273a41849ef6200ddd1de0596b5a7dd41225badbec2af0e02e791a7e5a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 786
upstream_status:
- experimental
---

# MDN — Observable

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: when() method](Web-API-EventTarget-when--8b7630b71d.md) · [Observable: Observable() constructor](Web-API-Observable-Observable--64cdfbcad5.md) · [Observable: catch() method](Web-API-Observable-catch--94f115dd17.md) · [Observable: drop() method](Web-API-Observable-drop--baabdfbf23.md) · [Observable: every() method](Web-API-Observable-every--9ad5a59bfc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Observable`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable)

The **`Observable`** interface of the [Observable API](Web-API-Observable_API--85cdaeda1c.md) represents a stream of values that can be subscribed to.

`Observable` objects (commonly called **observables**) can be thought of as more powerful event listeners that integrate with [EventTarget](Web-API-EventTarget--2559768534.md). They improve event handling code in a similar way to how [promises](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) improved on callbacks, simplifying code by reducing the need for nested blocks.

Observables have several methods that return a new observable, and these methods can be chained together to create a pipeline to precisely control the stream of values as desired.

There are three main ways to obtain observables:

- The [EventTarget.when()](Web-API-EventTarget-when--8b7630b71d.md) method returns an `Observable` representing a stream of events fired on the `EventTarget`. You may also have libraries that return observables.
- You can create your own custom observables using the [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) constructor.
- You can convert objects such as [promises](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) and [iterables](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) into observables using the static [Observable.from()](Web-API-Observable-from_static--bea3625da9.md) method.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable)

## Constructor

- [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) *[experimental]*
  - : Creates a new `Observable` object instance.

## Static methods

- [from()](Web-API-Observable-from_static--bea3625da9.md) *[experimental]*
  - : Returns an observable converted from a promise, iterable, or async iterable, or returns an existing observable unchanged.

## Instance methods

- [subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md) *[experimental]*
  - : Subscribes to a value stream, most commonly a stream of events.

### Observable-returning instance methods

- [catch()](Web-API-Observable-catch--94f115dd17.md) *[experimental]*
  - : Returns a new observable that replaces an error from the source observable with values from another observable.
- [drop()](Web-API-Observable-drop--baabdfbf23.md) *[experimental]*
  - : Returns a new observable that skips the given number of values at the start of the source observable.
- [filter()](Web-API-Observable-filter--854e063970.md) *[experimental]*
  - : Returns a new observable that emits only those values of the source observable for which the provided callback function returns a truthy value.
- [finally()](Web-API-Observable-finally--b517028901.md) *[experimental]*
  - : Returns a new observable that mirrors the source observable and calls a callback when its subscription ends.
- [flatMap()](Web-API-Observable-flatMap--ec56c1a436.md) *[experimental]*
  - : Returns a new observable that maps each value of the source observable to an inner observable and emits the inner observables' values sequentially.
- [inspect()](Web-API-Observable-inspect--83df3cbbf7.md) *[experimental]*
  - : Returns a new observable that mirrors the source observable and calls callbacks to inspect its values and subscription lifecycle.
- [map()](Web-API-Observable-map--d26e86c32e.md) *[experimental]*
  - : Returns a new observable that emits the values of the source observable, each transformed by a mapping function.
- [switchMap()](Web-API-Observable-switchMap--ef79b66b68.md) *[experimental]*
  - : Returns a new observable that maps each value of the source observable to an inner observable and emits values from only the latest inner observable.
- [take()](Web-API-Observable-take--fa32c44ebf.md) *[experimental]*
  - : Returns a new observable that emits the given number of values from the start of the source observable and then completes.
- [takeUntil()](Web-API-Observable-takeUntil--a195acca3e.md) *[experimental]*
  - : Returns a new observable that emits values from the source observable until another observable emits a value or errors.

### Promise-returning instance methods

- [every()](Web-API-Observable-every--9ad5a59bfc.md) *[experimental]*
  - : Returns a promise that fulfills with a boolean indicating whether every value emitted by the source observable satisfies the provided testing function.
- [find()](Web-API-Observable-find--ff8f79d5a8.md) *[experimental]*
  - : Returns a promise that fulfills with the first value emitted by the source observable that satisfies the provided testing function, or [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) if the source completes without a match.
- [first()](Web-API-Observable-first--d376488b8c.md) *[experimental]*
  - : Returns a promise that fulfills with the first value emitted by the source observable.
- [forEach()](Web-API-Observable-forEach--a9f65e4238.md) *[experimental]*
  - : Returns a promise that fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) when the source observable completes, after executing a callback for each emitted value.
- [last()](Web-API-Observable-last--58184dd978.md) *[experimental]*
  - : Returns a promise that fulfills with the last value emitted by the source observable.
- [reduce()](Web-API-Observable-reduce--b7cb8f9d06.md) *[experimental]*
  - : Returns a promise that fulfills with a single value obtained by combining the source observable's values using a reducer function.
- [some()](Web-API-Observable-some--c910b954ff.md) *[experimental]*
  - : Returns a promise that fulfills with a boolean indicating whether any value emitted by the source observable satisfies the provided testing function.
- [toArray()](Web-API-Observable-toArray--da9c8200ab.md) *[experimental]*
  - : Returns a promise that fulfills with a new array containing the source observable's values in the order they were emitted.

## Examples

### Obtaining an observable from an EventTarget

This example displays the mouse coordinates in a `<p>` element only when the pointer moves over a `<div>` element. The pipeline filters the body's `mousemove` events by their target and extracts the coordinates. For the page setup, see [Transforming an observable](Web-API-Observable_API-Using_observables--65559d82df.md).

```js
const outputElem = document.querySelector("p");

document.body
  .when("mousemove")
  .filter((e) => e.target.matches("div"))
  .map((e) => ({ x: e.clientX, y: e.clientY }))
  .subscribe((p) => {
    outputElem.textContent = `${p.x},${p.y}`;
  });
```

For more working examples, see [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md).

### Creating a custom observable

This function creates an observable that emits an increasing count at a specified interval. It completes on the interval after the requested number of values has been emitted. The teardown callback clears the interval when the subscription ends, including when all observers unsubscribe. For a button-driven counter using this producer, see [Teardown](Web-API-Observable_API-Creating_observables--65b8d160a6.md).

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

```js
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

For more working examples, see [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable)

## See also

- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
