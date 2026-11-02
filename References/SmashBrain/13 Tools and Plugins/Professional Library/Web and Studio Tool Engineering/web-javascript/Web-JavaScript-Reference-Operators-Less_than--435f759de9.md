---
title: MDN — Less than (<)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Less_than
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 935d80c4201b47e65753025ec24cb7ffa8ecedd119720c05e63ee2817dd7af27
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 553
---

# MDN — Less than (<)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [BigInt() constructor](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Object.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) · [Object.prototype.valueOf()](Web-JavaScript-Reference-Global_Objects-Object-valueOf--c89180c090.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Less_than) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/less_than/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/less_than/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.less_than`

## Reference text

The **less than (`<`)** operator returns `true` if the left operand is less than the right operand, and `false` otherwise.

[MDN InteractiveExample — JavaScript Demo: Less than (<) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Less_than)

```js interactive-example
console.log(5 < 3);
// Expected output: false

console.log(3 < 3);
// Expected output: false

// Compare bigint to number
console.log(3n < 5);
// Expected output: true

console.log("aa" < "ab");
// Expected output: true
```

## Syntax

```js-nolint
x < y
```

## Description

The operands are compared with multiple rounds of coercion, which can be summarized as follows:

- First, objects are [converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) by calling its [`[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Symbol-toPrimitive--008e4bead8.md) (with `"number"` as hint), [`valueOf()`](Web-JavaScript-Reference-Global_Objects-Object-valueOf--c89180c090.md), and [`toString()`](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) methods, in that order. The left operand is always coerced before the right one. Note that although `[Symbol.toPrimitive]()` is called with the `"number"` hint (meaning there's a slight preference for the object to become a number), the return value is not [converted to a number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), since strings are still specially handled.
- If both values are strings, they are compared as strings, based on the values of the UTF-16 code units (not Unicode code points) they contain.
- Otherwise JavaScript attempts to convert non-numeric types to numeric values:
  - Boolean values `true` and `false` are converted to 1 and 0 respectively.
  - `null` is converted to 0.
  - `undefined` is converted to `NaN`.
  - Strings are converted based on the values they contain, and are converted as `NaN` if they do not contain numeric values.
- If either value is [`NaN`](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md), the operator returns `false`.
- Otherwise the values are compared as numeric values. BigInt and number values can be compared together.

Other operators, including [`>`](Web-JavaScript-Reference-Operators-Greater_than--de12bb5542.md), [`>=`](Web-JavaScript-Reference-Operators-Greater_than_or_equal--1d3ad5194c.md), and [`<=`](Web-JavaScript-Reference-Operators-Less_than_or_equal--df7e19665c.md), use the same algorithm as `<`. There are two cases where all four operators return `false`:

- If one of the operands gets converted to a BigInt, while the other gets converted to a string that cannot be converted to a BigInt value (it throws a [syntax error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_BigInt_syntax) when passed to [`BigInt()`](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md)).
- If one of the operands gets converted to `NaN`. (For example, strings that cannot be converted to numbers, or `undefined`.)

For all other cases, the four operators have the following relationships:

```js
x < y === !(x >= y);
x <= y === !(x > y);
x > y === y < x;
x >= y === y <= x;
```

> [!NOTE]
> One observable difference between `<` and `>` is the order of coercion, especially if the coercion to primitive has side effects. All comparison operators coerce the left operand before the right operand.

## Examples

### String to string comparison

```js
"a" < "b"; // true
"a" < "a"; // false
"a" < "3"; // false

"\uD855\uDE51" < "\uFF3A"; // true
```

### String to number comparison

```js
"5" < 3; // false
"3" < 3; // false
"3" < 5; // true

"hello" < 5; // false
5 < "hello"; // false

"5" < 3n; // false
"3" < 5n; // true
```

### Number to Number comparison

```js
5 < 3; // false
3 < 3; // false
3 < 5; // true
```

### Number to BigInt comparison

```js
5n < 3; // false
3 < 5n; // true
```

### Comparing Boolean, null, undefined, NaN

```js
true < false; // false
false < true; // true

0 < true; // true
true < 1; // false

null < 0; // false
null < 1; // true

undefined < 3; // false
3 < undefined; // false

3 < NaN; // false
NaN < 3; // false
```

### Comparison with side effects

Comparisons always coerce their operands to primitives. This means the same object may end up having different values within one comparison expression. For example, you may have two values that are both greater than and less than the other.

```js
class Mystery {
  static #coercionCount = -1;
  valueOf() {
    Mystery.#coercionCount++;
    // The left operand is coerced first, so this will return 0
    // Then it returns 1 for the right operand
    return Mystery.#coercionCount % 2;
  }
}

const l = new Mystery();
const r = new Mystery();
console.log(l < r && r < l);
// true
```

> [!WARNING]
> This can be a source of confusion. If your objects provide custom primitive conversion logic, make sure it is _idempotent_: multiple coercions should return the same value.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Less_than)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Less_than)

## See also

- [Greater than (`>`)](Web-JavaScript-Reference-Operators-Greater_than--de12bb5542.md)
- [Greater than or equal (`>=`)](Web-JavaScript-Reference-Operators-Greater_than_or_equal--1d3ad5194c.md)
- [Less than or equal (`<=`)](Web-JavaScript-Reference-Operators-Less_than_or_equal--df7e19665c.md)
