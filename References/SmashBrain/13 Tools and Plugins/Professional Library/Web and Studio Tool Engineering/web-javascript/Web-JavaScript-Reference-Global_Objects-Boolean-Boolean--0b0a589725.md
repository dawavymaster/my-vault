---
title: MDN — Boolean() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/Boolean
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a28ecb33c7921f9878a03f19ac1ec61be60210e7f05dece12f6d1287a849d62
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 347
---

# MDN — Boolean() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [new](Web-JavaScript-Reference-Operators-new--d988be5629.md) · [null](Web-JavaScript-Reference-Operators-null--50da0e10c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/Boolean) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/boolean/boolean/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/boolean/boolean/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Boolean.Boolean`

## Reference text

The **`Boolean()`** constructor creates [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) objects. When called as a function, it returns primitive values of type Boolean.

[MDN InteractiveExample — JavaScript Demo: Boolean() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/Boolean)

```js interactive-example
const flag = new Boolean();
console.log(typeof flag);
// Expected output: object
console.log(flag === false);
// Expected output: false

const flag2 = Boolean();
console.log(typeof flag2);
// Expected output: boolean
console.log(flag2 === false);
// Expected output: true
```

## Syntax

```js-nolint
new Boolean(value)
Boolean(value)
```

> [!NOTE]
> `Boolean()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md), but with different effects. See [Return value](#return_value).

### Parameters

- `value`
  - : The initial value of the `Boolean` object.

### Return value

When `Boolean()` is called as a function (without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md)), it returns `value` [coerced to a boolean primitive](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md).

When `Boolean()` is called as a constructor (with `new`), it coerces `value` to a boolean primitive and returns a wrapping [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) object, which is **not** a primitive.

> [!WARNING]
> You should rarely find yourself using `Boolean` as a constructor.

## Description

The value passed as the first parameter is [converted to a boolean value](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md). If the value is omitted or is `0`, `-0`, `0n`, [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md), `false`, [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md), [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md), or the empty string (`""`), then the object has an initial value of `false`. All other values, including any object, an empty array (`[]`), or the string `"false"`, create an object with an initial value of `true`.

> [!NOTE]
> When the non-standard property [`document.all`](https://developer.mozilla.org/en-US/docs/Web/API/Document/all) is used as an argument for this constructor, the result is a `Boolean` object with the value `false`. This property is legacy and non-standard and should not be used.

## Examples

### Creating Boolean objects with an initial value of false

```js
const bZero = new Boolean(0);
const bNull = new Boolean(null);
const bEmptyString = new Boolean("");
const bfalse = new Boolean(false);

typeof bfalse; // "object"
Boolean(bfalse); // true
```

Note how converting a `Boolean` object to a primitive with `Boolean()` always yields `true`, even if the object holds a value of `false`. You are therefore always advised to avoid constructing `Boolean` wrapper objects.

If you need to take the primitive value out from the wrapper object, instead of using the `Boolean()` function, use the object's [`valueOf()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/valueOf) method instead.

```js
const bfalse = new Boolean(false);

bfalse.valueOf(); // false
```

### Creating `Boolean` objects with an initial value of `true`

```js
const btrue = new Boolean(true);
const btrueString = new Boolean("true");
const bfalseString = new Boolean("false");
const bSuLin = new Boolean("Su Lin");
const bArrayProto = new Boolean([]);
const bObjProto = new Boolean({});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/Boolean)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/Boolean)

## See also

- [Boolean](https://developer.mozilla.org/en-US/docs/Glossary/Boolean)
