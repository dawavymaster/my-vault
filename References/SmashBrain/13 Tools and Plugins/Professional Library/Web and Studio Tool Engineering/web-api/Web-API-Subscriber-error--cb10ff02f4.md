---
title: 'MDN — Subscriber: error() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/error
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad64def31f6db97ac82dfaf6729a2fc4f8c44d3db99b16a7fec3c90ef152811c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 535
upstream_status:
- experimental
---

# MDN — Subscriber: error() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable: Observable() constructor](Web-API-Observable-Observable--64cdfbcad5.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md) · [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) · [Subscriber](Web-API-Subscriber--5439e61487.md) · [Subscriber: active property](Web-API-Subscriber-active--d5ce39dafa.md) · [Subscriber: addTeardown() method](Web-API-Subscriber-addTeardown--fb5b5c156a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/error) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/error/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/error/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Subscriber.error`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/error)

The **`error()`** method of the [Subscriber](Web-API-Subscriber--5439e61487.md) interface closes the subscription and notifies observers of an error.

## Syntax

```js-nolint
error(error)
```

### Parameters

- `error`
  - : A value representing the error. This can be any JavaScript value, but is typically an [Error](../web-javascript/Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) object.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

Calling this method sets [active](Web-API-Subscriber-active--d5ce39dafa.md) to `false`, aborts [signal](Web-API-Subscriber-signal--b3706e7dd1.md), and runs the registered [teardown callbacks](Web-API-Subscriber-addTeardown--fb5b5c156a.md). It then synchronously invokes each observer's `error` callback, as supplied in the `observer` object passed to [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md), passing the error value. The observers' `complete` callbacks are not invoked.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

If an observer has no `error` callback, the error is reported to the global object. Calling `error()` on an already inactive subscriber also reports the error to the global object. Calling this method does not throw the error back to the caller or stop execution of the producer's code.

## Examples

### An observable value checker

This example uses a custom observable to check that each string in an array is nonempty and contains only ASCII digits (`0`–`9`).

We first define a custom observable using the [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) constructor. This defines a [regular expression](../web-javascript/Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) that matches a string containing only ASCII digits, then uses a [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loop to process each value in a `values` array. Each value is tested against the regex:

- If the value is nonempty and contains only ASCII digits, it is passed into a [Subscriber.next()](Web-API-Subscriber-next--345d7cc772.md) call.
- If the value is empty or contains non-digit characters, it is inserted into an error message and passed into an `error()` call. We then return from the producer callback to stop processing further values.

Finally, after all the values are processed, [Subscriber.complete()](Web-API-Subscriber-complete--2ca0abaed1.md) is called to complete the stream of values.

```js
const observable = new Observable((subscriber) => {
  const regex = /^\d+$/;
  for (const value of values) {
    if (!subscriber.active) {
      return;
    }
    if (regex.test(value)) {
      subscriber.next(value);
    } else {
      subscriber.error(`Error: "${value}" must contain ASCII digits only`);
      return;
    }
  }

  subscriber.complete();
});
```

Next, we define a `values` array that the producer callback reads when the observable is subscribed to. In this case, we define an array containing only strings of ASCII digits, which will all pass the regex test:

```js
const values = ["1234", "354567", "87654", "007", "98765", "999"];
```

Finally, we subscribe to the observable using an [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md) call. Inside, we define `next()`, `error()`, and `complete()` callbacks, which log a value to the console as appropriate:

```js
observable.subscribe({
  next(value) {
    console.log(value);
  },
  error(error) {
    console.log(error);
  },
  complete() {
    console.log("Checking complete. No errors found.");
  },
});
```

When the above code is run, all the values pass the regex test, so they are all logged to the console as per the `next()` callback. When all values have been tested, the observer's `complete()` callback runs, which logs `"Checking complete. No errors found."` to the console.

#### Success case result

The final console output will look something like this:

```plain
1234
354567
87654
007
98765
999
Checking complete. No errors found.
```

#### An error case

So what happens when one of the strings passed into the array contains non-digit characters? In such a case, `subscriber.error()` closes the subscription and invokes the observer's `error()` callback. The subsequent `return` stops the loop, so the other values are never processed and `subscriber.complete()` is never called. The `active` check also stops processing if the observer unsubscribes while handling a value.

For example, if the `values` array is defined as follows:

```js
const values = ["1234", "354567", "87654", "gg567", "007", "98765"];
```

The final console output will look something like this:

```plain
1234
354567
87654
Error: "gg567" must contain ASCII digits only
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/error)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/error)

## See also

- [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
