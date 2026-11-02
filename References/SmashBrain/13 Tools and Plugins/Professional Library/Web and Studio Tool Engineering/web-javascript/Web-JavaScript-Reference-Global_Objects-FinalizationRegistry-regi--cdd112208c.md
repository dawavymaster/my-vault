---
title: MDN — FinalizationRegistry.prototype.register()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/FinalizationRegistry/register
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d08576dd079f9318cef72d845f2cc54b21b5c8c87ee7fb7ada129f3aa378ea42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 274
---

# MDN — FinalizationRegistry.prototype.register()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md) · [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/FinalizationRegistry/register) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/finalizationregistry/register/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/finalizationregistry/register/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.FinalizationRegistry.register`

## Reference text

The **`register()`** method of [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md) instances registers a value with this `FinalizationRegistry` so that if the value is garbage-collected, the registry's callback may get called.

## Syntax

```js-nolint
register(target, heldValue)
register(target, heldValue, unregisterToken)
```

### Parameters

- `target`
  - : The target value to register.
- `heldValue`
  - : The value to pass to the finalizer for this `target`. This cannot be the `target` itself but can be anything else, including functions and primitives.
- `unregisterToken` *[optional]*
  - : A token that may be used with the `unregister` method later to unregister the target value. If provided (and not `undefined`), this must be an object or a [non-registered symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md). If not provided, the target cannot be unregistered.

### Return value

None ([undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown in one of the following cases:
    - `target` is not an object or a [non-registered symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) (object as opposed to primitives; functions are objects as well)
    - `target` is the same as `heldValue` (`target === heldValue`)
    - `unregisterToken` is not an object or a [non-registered symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)

## Description

See the [Avoid where possible](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md)
and [Notes on cleanup callbacks](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md)
sections of the [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md) page for important caveats.

## Examples

### Using register

The following registers the value referenced by `target`,
passing in the held value `"some value"` and passing the target itself
as the unregistration token:

```js
registry.register(target, "some value", target);
```

The following registers the value referenced by `target`,
passing in another object as the held value, and not passing in any unregistration token
(which means `target` can't be unregistered):

```js
registry.register(target, { useful: "info about target" });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/FinalizationRegistry/register)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/FinalizationRegistry/register)

## See also

- [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md)
