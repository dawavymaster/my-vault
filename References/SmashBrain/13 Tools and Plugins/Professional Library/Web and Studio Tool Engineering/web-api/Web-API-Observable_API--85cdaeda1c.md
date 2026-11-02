---
title: MDN — Observable API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c9485b95331945f44e97bfa791287ad26a24d250e9d273f2bb052d09a4b0925b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1073
upstream_status:
- experimental
---

# MDN — Observable API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: mousedown event](Web-API-Element-mousedown_event--83f9e3e2e2.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: when() method](Web-API-EventTarget-when--8b7630b71d.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: Observable() constructor](Web-API-Observable-Observable--64cdfbcad5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Observable`
- spec-urls: `https://wicg.github.io/observable`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API)[MDN DefaultAPISidebar — Observable API](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API)

The **Observable API** provides a mechanism for handling streams of values, including asynchronous events. You can declare a pipeline to filter and transform these values, subscribe to receive them, and unsubscribe when they are no longer needed.

## Concepts and usage

### Events and reactive programming

Events are fundamental to web development and JavaScript programming at large. Events originate from [EventTarget](Web-API-EventTarget--2559768534.md) objects:

```js
element.addEventListener("click", handler1);
element.addEventListener("click", handler2);
```

When the user clicks on the `element`, the element, controlled by the browser, is responsible for pushing a notification to each of its event listeners, which are `handler1` and `handler2` in this case. The notification is an [Event](Web-API-Event--dafe6b375e.md) object providing further context and data about the event. The handler then carries out some action in response to the event.

This paradigm is known as _reactive programming_, where actions are carried out passively in response to a trigger. Abstractly, there are four main kinds of reactive programming:

- _Single pull_: The initiator receives a single value. Normal functions implement this: in `const result = action();`, the caller of the `action()` function is the initiator, which pulls a single value `result` from the function.
- _Single push_: The initiator sends a single value, and the receiver waits before it receives that value. [Promises](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) implement this: in `promise.then((value) => { ... });`, the promise implementation is the initiator, which calls the callback function exactly once when the promise is fulfilled, sending a single value.
- _Multiple pulls_: The initiator pauses and resumes execution of the data source, eventually receiving multiple values. [Iterators](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) implement this: in `const result1 = iterator.next(); const result2 = iterator.next();`, the caller of the `next()` method is the initiator, which pulls multiple values from the iterator.
- _Multiple pushes_: The initiator sends multiple values, and the receiver pauses execution in between receiving those values. Events implement this: in `element.addEventListener("click", handler);`, the element is the initiator, which calls the `handler` function multiple times as the user clicks on the element, sending multiple event objects.

### Composing event streams

The problem with the `addEventListener()` model is that there's no neat way to _compose_ event handlers. Each handler is executed in isolation and doesn't inherently have knowledge about the other events in a sequence. For example, if you want to do something specifically for a `mousemove` event that happens after a `mousedown` event, you have to manage any shared state yourself, leading to complex and fragile code.

The Observable API addresses this problem by declaratively creating and manipulating streams of events using methods such as [Observable.map()](Web-API-Observable-map--d26e86c32e.md) and [Observable.filter()](Web-API-Observable-filter--854e063970.md). It doesn't fundamentally replace the event-driven model, but rather changes the way you organize your code, much like how promises changed the way asynchronous code is written compared to traditional callbacks.

> [!NOTE]
> The Observable API is not inherently related to the event API. While event handling is a major use case for observables, observables can represent any stream of data, not just events. Because of this, the observable API is actually more like a language primitive than a web-exclusive API, just like [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) or [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md). It is specified outside of TC39 for historical reasons, like [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) or [streams](Web-API-Streams_API--78e05f2d60.md).

### Obtaining observables

In the Observable API, an **observable** represents a stream of values, and an **observer** receives its notifications through callbacks. The code that sends values is called the _producer_, while the code that makes use of these values is called the _consumer_. You typically write the consumer code by using methods on the [Observable](Web-API-Observable--ff7cdb98e5.md) interface to transform and consume values from observables. If you are the implementor of an observable, you write the producer code by using the [Subscriber](Web-API-Subscriber--5439e61487.md) interface to send values to the observers. There are three main ways to obtain observables:

- The [EventTarget.when()](Web-API-EventTarget-when--8b7630b71d.md) method returns an [Observable](Web-API-Observable--ff7cdb98e5.md) representing a stream of events fired on the `EventTarget`. You may also have libraries that return observables.
- You can create your own custom observables using the [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) constructor.
- You can convert objects such as [promises](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) and [iterables](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) into observables using the static [Observable.from()](Web-API-Observable-from_static--bea3625da9.md) method.

### Transforming, subscribing, and unsubscribing

An observable can be transformed using various methods that return new observables, such as [Observable.map()](Web-API-Observable-map--d26e86c32e.md) and [Observable.filter()](Web-API-Observable-filter--854e063970.md).

To start receiving values from an observable, you subscribe to it using the [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md) method, or aggregate all values using [promise-returning methods](Web-API-Observable--ff7cdb98e5.md) like [Observable.reduce()](Web-API-Observable-reduce--b7cb8f9d06.md). Observables are _lazy_ — they don't start producing values until they have at least one subscriber.

You can also unsubscribe from an observable using an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) or certain methods like [Observable.takeUntil()](Web-API-Observable-takeUntil--a195acca3e.md).

Let's consider a brief example:

```js
document.body
  .when("mousedown")
  .filter((e) => e.target.matches("body"))
  .map((e) => ({ x: e.clientX, y: e.clientY }))
  .subscribe((p) => {
    console.log(`${p.x},${p.y}`);
  });
```

In this snippet, the page's [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element is an [EventTarget](Web-API-EventTarget--2559768534.md). We obtain a stream of [`mousedown`](Web-API-Element-mousedown_event--83f9e3e2e2.md) events fired on it using the `when()` method.

We then specify a pipeline:

- [Observable.filter()](Web-API-Observable-filter--854e063970.md) filters the events passed through the pipeline to only events fired on the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element (tested using the [Element.matches()](https://developer.mozilla.org/en-US/docs/Web/API/Element/matches) method) and not its descendants.
- [Observable.map()](Web-API-Observable-map--d26e86c32e.md) maps the fired `mousedown` event objects to new objects containing the coordinates of the mouse cursor when the event was fired.
- [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md) subscribes to the observable. Its callback logs the mouse coordinates to the console each time a `mousedown` event passes the filter.

You may notice that this paradigm is very similar to [iterators](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), where we can also transform with [`map()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator-map--adb2fec512.md) and [`filter()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator-filter--064397fbca.md) and consume with `next()` and [`toArray()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator-toArray--b4a80faa1b.md). Indeed, both observables and iterators represent streams of data; the key difference, as previously stated, is that iterators are pull-based (the consumer decides when to receive values), while observables are push-based (the producer decides when to send values).

See [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) and [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) for more information on the above concepts.

## Interfaces

- [Observable](Web-API-Observable--ff7cdb98e5.md) *[experimental]*
  - : Represents a stream of values that can be subscribed to.
- [Subscriber](Web-API-Subscriber--5439e61487.md) *[experimental]*
  - : Represents a subscription to a stream of observable values, and contains methods to manage the lifecycle of that subscription.

## Extensions to other interfaces

- [EventTarget.when()](Web-API-EventTarget-when--8b7630b71d.md) *[experimental]*
  - : Returns an observable representing a stream of events that will be fired on the `EventTarget`.

## Examples

See [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) and [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) for complete examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable_API)

## See also

- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
