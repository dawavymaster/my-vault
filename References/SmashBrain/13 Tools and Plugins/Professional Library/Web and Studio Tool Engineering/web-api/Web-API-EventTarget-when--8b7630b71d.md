---
title: 'MDN — EventTarget: when() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/when
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b6c32c129fb23fa57fc4140e1365906e369eee13b1758be65bf81e60dd638db3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 388
upstream_status:
- experimental
---

# MDN — EventTarget: when() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOM events](Web-API-Document_Object_Model-Events--0f770d0111.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/when) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventtarget/when/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventtarget/when/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.EventTarget.when`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/when)

The **`when()`** method of the [EventTarget](Web-API-EventTarget--2559768534.md) interface returns an [Observable](Web-API-Observable--ff7cdb98e5.md) object representing a stream of events fired on the event target it is called on.

You can call [subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md) on the resulting observable to subscribe to the event stream.

The returned observable uses an event listener in the background, the same as listeners created by [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md). This listener's creation, sharing among observers, and removal follow the same lifecycle as the [Subscriber](Web-API-Subscriber--5439e61487.md) object for a custom observable.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

## Syntax

```js-nolint
when(type)
when(type, options)
```

### Parameters

- `type`
  - : A case-sensitive string representing the [event type](Web-API-Document_Object_Model-Events--0f770d0111.md) to listen for.
- `options` *[optional]*
  - : An object that specifies characteristics about the event listener. The available options are:
    - `capture` *[optional]*
      - : A boolean value indicating that events of the specified type will be dispatched to the listener registered in the background before being dispatched to any `EventTarget` beneath it in the DOM tree. If not specified, defaults to `false`.
    - `passive` *[optional]*
      - : A boolean value that, if `true`, indicates that callbacks processing the events will never call [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md). If a passive listener calls `preventDefault()`, nothing will happen and a console warning may be generated.

        If this option is not specified, it defaults to the same value as for `addEventListener()`. See [Using passive listeners](Web-API-EventTarget-addEventListener--62919e8c7d.md) to learn more.

### Return value

An [Observable](Web-API-Observable--ff7cdb98e5.md).

## Examples

### Using when()

This example is a simple click counter app.

#### HTML

The markup contains a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element to click, and a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element to display the number of clicks.

```html live-sample___basic-when
<button>Click me</button>
<p>Click count: 0</p>
```

#### JavaScript

We call `when("click")` on the `btn`, which obtains an observable for the `click` event stream. We then chain a `subscribe()` call onto the observable to subscribe the `increment()` function to the observable, so it is called each time the button is clicked.

```js live-sample___basic-when
const btn = document.querySelector("button");
const para = document.querySelector("p");

let countValue = 0;

function increment() {
  countValue++;
  para.textContent = `Click count: ${countValue}`;
}

btn.when("click").subscribe(increment);
```

> [!NOTE]
> For this particular example, `.when("click").subscribe(increment)` and `.addEventListener("click", increment)` are almost exactly equivalent. However, using `when()` allows you to compose event streams using observables. The [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) guide has more examples.

#### Result

The rendered result is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/when)

Try clicking the button to see the click count increment.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/when)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/when)

## See also

- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
