---
title: 'MDN — Observable: catch() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/catch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c361e94c51c56f9935a1b3ecb633762eaa7e439e63d59cdd0d0eb9a89b9cc72
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
upstream_status:
- experimental
---

# MDN — Observable: catch() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: finally() method](Web-API-Observable-finally--b517028901.md) · [Observable: flatMap() method](Web-API-Observable-flatMap--ec56c1a436.md) · [Observable: from() static method](Web-API-Observable-from_static--bea3625da9.md) · [Observable: switchMap() method](Web-API-Observable-switchMap--ef79b66b68.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/catch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/catch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/catch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.catch`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/catch)

The **`catch()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a new observable that replaces an error from the source observable with values from another observable.

## Syntax

```js-nolint
catch(callback)
```

### Parameters

- `callback`
  - : A function to execute when the source observable errors. It must return a value that can be converted to an observable by [Observable.from()](Web-API-Observable-from_static--bea3625da9.md): an [Observable](Web-API-Observable--ff7cdb98e5.md), a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), an iterable object, or an async iterable object. The function is called with the following argument:
    - `error`
      - : The error from the source observable.

### Return value

A new [Observable](Web-API-Observable--ff7cdb98e5.md). When subscribed to, it emits the source observable's values until the source errors, then calls `callback` and emits values from the observable converted from its return value. It completes when the source completes without an error, or when the replacement observable completes.

## Description

Like other observable-returning operators, this method is lazy: calling it creates a new observable without subscribing to the source. Processing starts when the returned observable is subscribed to.

If `callback` throws an exception or its return value cannot be converted to an observable, the returned observable errors. Errors from the replacement observable are also forwarded; they do not call `callback` again.

`catch()` does not resume the source subscription or retry it automatically. The source subscription has already ended when `callback` runs. To handle an error from one inner observable while continuing to receive source values, place `catch()` inside the mapper passed to [flatMap()](Web-API-Observable-flatMap--ec56c1a436.md) or [switchMap()](Web-API-Observable-switchMap--ef79b66b68.md).

## Examples

### Handling errors in an inner observable

This example reports the distance dragged until it exceeds 100 pixels. The error handler ends the current drag's stream while allowing future drags to start.

```html hidden live-sample___catch-drag
<div>Press here and move the mouse.</div>
<p>Waiting for a drag</p>
```

```css hidden live-sample___catch-drag
div {
  padding: 20px;
  border: 1px solid;
  user-select: none;
}
```

```js live-sample___catch-drag
const target = document.querySelector("div");
const output = document.querySelector("p");

target
  .when("mousedown")
  .switchMap((start) =>
    document
      .when("mousemove")
      .takeUntil(document.when("mouseup"))
      .map((move) => {
        const distance = Math.hypot(
          move.clientX - start.clientX,
          move.clientY - start.clientY,
        );
        if (distance > 100) {
          throw new Error("Too far! Start a new drag.");
        }
        return distance;
      })
      .catch((error) => {
        output.textContent = error.message;
        return [];
      }),
  )
  .subscribe((distance) => {
    output.textContent = `Distance: ${Math.round(distance)} pixels`;
  });
```

Placing `catch()` inside [switchMap()](Web-API-Observable-switchMap--ef79b66b68.md) keeps the error within the inner stream. The empty array completes that stream without emitting another value.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/catch)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/catch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/catch)

## See also

- [Observable.finally()](Web-API-Observable-finally--b517028901.md)
- [Observable.switchMap()](Web-API-Observable-switchMap--ef79b66b68.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
