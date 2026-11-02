---
title: MDN — Number.parseInt()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/parseInt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0250a7524177500eb96ebb83909ddce7e174a937a2a5e641c807a6a18f97679e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — Number.parseInt()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/parseInt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/parseint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/parseint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Number.parseInt`

## Reference text

The **`Number.parseInt()`** static method parses a string argument and
returns an integer of the specified radix or base.

[MDN InteractiveExample — JavaScript Demo: Number.parseInt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/parseInt)

```js interactive-example
function roughScale(x, base) {
  const parsed = Number.parseInt(x, base);
  if (Number.isNaN(parsed)) {
    return 0;
  }
  return parsed * 100;
}

console.log(roughScale(" 0xF", 16));
// Expected output: 1500

console.log(roughScale("321", 2));
// Expected output: 0
```

## Syntax

```js-nolint
Number.parseInt(string)
Number.parseInt(string, radix)
```

### Parameters

- `string`
  - : The value to parse, [coerced to a string](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md). Leading whitespace in this argument is ignored.
- `radix` *[optional]*
  - : An integer between `2` and `36` that represents the
    _radix_ (the base in mathematical numeral systems) of the
    `string`.

    If `radix` is undefined or `0`, it is assumed to be `10` except when the number begins with the code unit pairs `0x` or `0X`, in which case a radix of `16` is assumed.

### Return value

An integer parsed from the given `string`.

If the `radix` is smaller than `2` or bigger than
`36`, or the first non-whitespace character cannot be converted to a number,
[NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) is returned.

## Examples

### Number.parseInt vs. parseInt

This method has the same functionality as the global [parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md) function:

```js
Number.parseInt === parseInt; // true
```

Its purpose is modularization of globals. Please see
[parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md) for more detail and examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/parseInt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/parseInt)

## See also

- [Polyfill of `Number.parseInt` in `core-js`](https://github.com/zloirock/core-js#ecmascript-number)
- [es-shims polyfill of `Number.parseInt`](https://www.npmjs.com/package/number.parseInt)
- [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)
- [parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md)
