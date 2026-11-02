---
title: MDN — DisposableStack.prototype.use()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/use
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: efdf8b4a3d24057b33046487c04339bf6dc8a092e38d06e258f122dc889cdb63
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — DisposableStack.prototype.use()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](../web-api/Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStreamDefaultReader](../web-api/Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) · [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md) · [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md) · [DisposableStack.prototype.adopt()](Web-JavaScript-Reference-Global_Objects-DisposableStack-adopt--3fc7ab31cc.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/use) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/disposablestack/use/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/disposablestack/use/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.DisposableStack.use`

## Reference text

The **`use()`** method of [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md) instances registers a value that implements the [disposable protocol](Web-JavaScript-Guide-Resource_management--b18dba96bc.md) to the stack.

## Syntax

```js-nolint
use(value)
```

### Parameters

- `value`
  - : The value to register to the stack. Must either contain a `[Symbol.dispose]()` method, or be `null` or `undefined`.

### Return value

The same `value` that was passed in.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `value` is not `null` or `undefined`, and does not contain a `[Symbol.dispose]()` method.
- [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError)
  - : Thrown if the stack is already disposed.

## Description

The primary purpose of `use()` is to register a value that implements the disposable protocol to the stack, as the equivalent of the [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md) declaration. If the value does not implement the disposable protocol (it doesn't have the `[Symbol.dispose]()` method), use [adopt()](Web-JavaScript-Reference-Global_Objects-DisposableStack-adopt--3fc7ab31cc.md) instead, passing a callback that calls the resource's cleanup method.

You should make your resource registered as soon as it's declared. This means you should always wrap your resource acquisition expression in `use()`, instead of extracting it to a separate statement.

```js example-bad
using disposer = new DisposableStack();
const reader = stream.getReader();
disposer.use(reader);
```

## Examples

### Using use()

This code consumes a [ReadableStream](../web-api/Web-API-ReadableStream--7dbce3b88a.md) via a [ReadableStreamDefaultReader](../web-api/Web-API-ReadableStreamDefaultReader--4c24c78c2b.md). The reader is automatically closed when the function completes, assuming it implements a `[Symbol.dispose]()` method that synchronously releases the lock on the stream.

```js
{
  using disposer = new DisposableStack();
  const reader = disposer.use(stream.getReader());
  const { value, done } = reader.read();
  if (!done) {
    // Process the value
  }
  // The reader.releaseLock() method is called here before exiting
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/use)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/use)

## See also

- [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md)
- [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md)
- [DisposableStack.prototype.adopt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/prototype/adopt)
- [DisposableStack.prototype.defer()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/prototype/defer)
