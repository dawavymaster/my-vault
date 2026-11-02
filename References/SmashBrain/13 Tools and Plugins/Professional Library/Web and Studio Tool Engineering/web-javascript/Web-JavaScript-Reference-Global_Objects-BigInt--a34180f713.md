---
title: MDN — BigInt
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24d62b5632e1d72692274a2e6e274164fbfc362ff77bd5e98b3f0f45f47f0107
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1573
---

# MDN — BigInt

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [Primitive](../glossary/Glossary-Primitive--bafe050827.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [BigInt() constructor](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) · [BigInt.asIntN()](Web-JavaScript-Reference-Global_Objects-BigInt-asIntN--361c734dba.md) · [BigInt.asUintN()](Web-JavaScript-Reference-Global_Objects-BigInt-asUintN--2ef94c6886.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/bigint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/bigint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.BigInt`

## Reference text

**`BigInt`** values represent integer values which are [too high](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md) or [too low](Web-JavaScript-Reference-Global_Objects-Number-MIN_SAFE_INTEGER--8fe0303312.md) to be represented by the `number` [primitive](../glossary/Glossary-Primitive--bafe050827.md).

## Description

A **BigInt value**, also sometimes just called a **BigInt**, is a `bigint` [primitive](../glossary/Glossary-Primitive--bafe050827.md), created by appending `n` to the end of an integer literal, or by calling the [BigInt()](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) function (without the `new` operator) and giving it an integer value or string value.

```js
const previouslyMaxSafeInteger = 9007199254740991n;

const alsoHuge = BigInt(9007199254740991);
// 9007199254740991n

const hugeString = BigInt("9007199254740991");
// 9007199254740991n

const hugeHex = BigInt("0x1fffffffffffff");
// 9007199254740991n

const hugeOctal = BigInt("0o377777777777777777");
// 9007199254740991n

const hugeBin = BigInt(
  "0b11111111111111111111111111111111111111111111111111111",
);
// 9007199254740991n
```

BigInt values are similar to Number values in some ways, but also differ in a few key matters: A BigInt value cannot be used with methods in the built-in [`Math`](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md) object and cannot be mixed with a Number value in operations; they must be coerced to the same type. Be careful coercing values back and forth, however, as the precision of a BigInt value may be lost when it is coerced to a Number value.

### Type information

When tested against `typeof`, a BigInt value (`bigint` primitive) will give `"bigint"`:

```js
typeof 1n === "bigint"; // true
typeof BigInt("1") === "bigint"; // true
```

A BigInt value can also be wrapped in an `Object`:

```js
typeof Object(1n) === "object"; // true
```

### Operators

Most operators support BigInts, however most do not permit operands to be of mixed types — both operands must be BigInt or neither:

- [Arithmetic operators](Web-JavaScript-Reference-Operators--acb6be4d83.md): `+`, `-`, `*`, `/`, `%`, `**`
- [Bitwise operators](Web-JavaScript-Reference-Operators--acb6be4d83.md): `>>`, `<<`, `&`, `|`, `^`, `~`
- [Unary negation (`-`)](Web-JavaScript-Reference-Operators-Unary_negation--dbfb9d59b2.md)
- [Increment/decrement](Web-JavaScript-Reference-Operators--acb6be4d83.md): `++`, `--`

The boolean-returning operators allow mixing numbers and BigInts as operands:

- [Relational operators](Web-JavaScript-Reference-Operators--acb6be4d83.md) and [equality operators](Web-JavaScript-Reference-Operators--acb6be4d83.md): `>`, `<`, `>=`, `<=`, `==`, `!=`, `===`, `!==`
- [Logical operators](Web-JavaScript-Reference-Operators--acb6be4d83.md) only rely on the [truthiness](https://developer.mozilla.org/en-US/docs/Glossary/Truthy) of operands

A couple of operators do not support BigInt at all:

- [Unary plus (`+`)](Web-JavaScript-Reference-Operators-Unary_plus--395d8a09ee.md) cannot be supported due to conflicting usage in asm.js, so it has been left out [in order to not break asm.js](https://github.com/tc39/proposal-bigint/blob/master/ADVANCED.md#dont-break-asmjs).
- [Unsigned right shift (`>>>`)](Web-JavaScript-Reference-Operators-Unsigned_right_shift--7be33acab6.md) is the only bitwise operator that's unsupported, as every BigInt value is signed.

Special cases:

- Addition (`+`) involving a string and a BigInt returns a string.
- Division (`/`) truncates fractional components towards zero, since BigInt is unable to represent fractional quantities.

```js
const previousMaxSafe = BigInt(Number.MAX_SAFE_INTEGER); // 9007199254740991n
const maxPlusOne = previousMaxSafe + 1n; // 9007199254740992n
const theFuture = previousMaxSafe + 2n; // 9007199254740993n, this works now!
const prod = previousMaxSafe * 2n; // 18014398509481982n
const diff = prod - 10n; // 18014398509481972n
const mod = prod % 10n; // 2n
const bigN = 2n ** 54n; // 18014398509481984n
bigN * -1n; // -18014398509481984n
const expected = 4n / 2n; // 2n
const truncated = 5n / 2n; // 2n, not 2.5n
```

### Comparisons

A BigInt value is not strictly equal to a Number value, but it _is_ loosely so:

```js
0n === 0; // false
0n == 0; // true
```

A Number value and a BigInt value may be compared as usual:

```js
1n < 2; // true
2n > 1; // true
2 > 2; // false
2n > 2; // false
2n >= 2; // true
```

BigInt values and Number values may be mixed in arrays and sorted:

```js
const mixed = [4n, 6, -12n, 10, 4, 0, 0n];
// [4n, 6, -12n, 10, 4, 0, 0n]

mixed.sort(); // default sorting behavior
// [ -12n, 0, 0n, 10, 4n, 4, 6 ]

mixed.sort((a, b) => a - b);
// won't work since subtraction will not work with mixed types
// TypeError: can't convert BigInt value to Number value

// sort with an appropriate numeric comparator
mixed.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
// [ -12n, 0, 0n, 4n, 4, 6, 10 ]
```

Note that comparisons with `Object`-wrapped BigInt values act as with other objects, only indicating equality when the same object instance is compared:

```js
Object(0n) === 0n; // false
Object(0n) === Object(0n); // false

const o = Object(0n);
o === o; // true
```

Because coercing between Number values and BigInt values can lead to loss of precision, the following are recommended:

- Only use a BigInt value when values greater than 2<sup>53</sup> are reasonably expected.
- Don't coerce between BigInt values and Number values.

### Conditionals

A BigInt value follows the same conversion rules as Numbers when:

- it is converted to a [`Boolean`](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md): via the [`Boolean`](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) function;
- when used with [logical operators](Web-JavaScript-Reference-Operators--acb6be4d83.md) `||`, `&&`, and `!`; or
- within a conditional test like an [`if`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md) statement.

Namely, only `0n` is [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md); everything else is [truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy).

```js
if (0n) {
  console.log("Hello from the if!");
} else {
  console.log("Hello from the else!");
}
// "Hello from the else!"

0n || 12n; // 12n
0n && 12n; // 0n
Boolean(0n); // false
Boolean(12n); // true
!12n; // false
!0n; // true
```

### Cryptography

The operations supported on BigInt values are not constant-time and are thus open to [timing attacks](https://en.wikipedia.org/wiki/Timing_attack). JavaScript BigInts therefore could be dangerous for use in cryptography without mitigating factors. As a very generic example, an attacker could measure the time difference between `101n ** 65537n` and `17n ** 9999n`, and deduce the magnitude of secrets, such as private keys, based on the time elapsed. If you still have to use BigInts, take a look at the [Timing attack FAQ](https://timing.attacks.cr.yp.to/programming.html) for general advice regarding the issue.

### Use within JSON

Using [`JSON.stringify()`](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) with any BigInt value will raise a `TypeError`, as BigInt values aren't serialized in JSON by default. However, `JSON.stringify()` specifically leaves a backdoor for BigInt values: it would try to call the BigInt's `toJSON()` method. (It doesn't do so for any other primitive values.) Therefore, you can implement your own `toJSON()` method (which is one of the few cases where patching built-in objects is not explicitly discouraged):

```js
BigInt.prototype.toJSON = function () {
  return { $bigint: this.toString() };
};
```

Instead of throwing, `JSON.stringify()` now produces a string like this:

```js
console.log(JSON.stringify({ a: 1n }));
// {"a":{"$bigint":"1"}}
```

If you do not wish to patch `BigInt.prototype`, you can use the [`replacer`](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) parameter of `JSON.stringify` to serialize BigInt values:

```js
const replacer = (key, value) =>
  typeof value === "bigint" ? { $bigint: value.toString() } : value;

const data = {
  number: 1,
  big: 18014398509481982n,
};
const stringified = JSON.stringify(data, replacer);

console.log(stringified);
// {"number":1,"big":{"$bigint":"18014398509481982"}}
```

You can then use the [`reviver`](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) parameter of `JSON.parse` to handle them:

```js
const reviver = (key, value) =>
  value !== null &&
  typeof value === "object" &&
  "$bigint" in value &&
  typeof value.$bigint === "string"
    ? BigInt(value.$bigint)
    : value;

const payload = '{"number":1,"big":{"$bigint":"18014398509481982"}}';
const parsed = JSON.parse(payload, reviver);

console.log(parsed);
// { number: 1, big: 18014398509481982n }
```

> [!NOTE]
> While it's possible to make the replacer of `JSON.stringify()` generic and properly serialize BigInt values for all objects as shown above, the reviver of `JSON.parse()` has to be used with caution, because the serialization is _irreversible_: it's not possible to distinguish between an object that happens to have a property called `$bigint` and an actual BigInt.
>
> In addition, the example above creates an entire object during replacing and reviving, which may have performance or storage implications for larger objects containing many BigInts. If you know the shape of the payload, it may be better to just serialize them as strings and revive them based on the property key's name instead.

In fact, JSON allows number literals that are arbitrarily long; they just cannot be parsed to full precision in JavaScript. If you are communicating with another program in a language that supports longer integers (such as 64-bit integers), and you want to transmit the BigInt as a JSON number instead of a JSON string, see [Lossless number serialization](Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md).

### BigInt coercion

Many built-in operations that expect BigInts first coerce their arguments to BigInts. [The operation](https://tc39.es/ecma262/multipage/abstract-operations.html#sec-tobigint) can be summarized as follows:

- BigInts are returned as-is.
- [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) and [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- `true` turns into `1n`; `false` turns into `0n`.
- Strings are converted by parsing them as if they contain an integer literal. Any parsing failure results in a [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError). The syntax is a subset of [string numeric literals](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), where decimal points or exponent indicators are not allowed.
- [Numbers](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) to prevent unintended implicit coercion causing loss of precision.
- [Symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- Objects are first [converted to a primitive](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) by calling their [`[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Symbol-toPrimitive--008e4bead8.md) (with `"number"` as hint), `valueOf()`, and `toString()` methods, in that order. The resulting primitive is then converted to a BigInt.

The best way to achieve nearly the same effect in JavaScript is through the [`BigInt()`](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) function: `BigInt(x)` uses the same algorithm to convert `x`, except that [Numbers](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) don't throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), but are converted to BigInts if they are integers.

Note that built-in operations expecting BigInts often truncate the BigInt to a fixed width after coercion. This includes [BigInt.asIntN()](Web-JavaScript-Reference-Global_Objects-BigInt-asIntN--361c734dba.md), [BigInt.asUintN()](Web-JavaScript-Reference-Global_Objects-BigInt-asUintN--2ef94c6886.md), and methods of [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) and [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md).

## Constructor

- [BigInt()](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md)
  - : Returns primitive values of type BigInt. Throws an error when called with `new`.

## Static methods

- [BigInt.asIntN()](Web-JavaScript-Reference-Global_Objects-BigInt-asIntN--361c734dba.md)
  - : Truncates a `BigInt` value to the given number of least significant bits and returns that value as a signed integer.
- [BigInt.asUintN()](Web-JavaScript-Reference-Global_Objects-BigInt-asUintN--2ef94c6886.md)
  - : Truncates a `BigInt` value to the given number of least significant bits and returns that value as an unsigned integer.

## Instance properties

These properties are defined on `BigInt.prototype` and shared by all `BigInt` instances.

- [BigInt.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `BigInt` instances, the initial value is the [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) constructor.
- `BigInt.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"BigInt"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString). However, because `BigInt` also has its own [`toString()`](Web-JavaScript-Reference-Global_Objects-BigInt-toString--c269a7e421.md) method, this property is not used unless you call [`Object.prototype.toString.call()`](Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md) with a BigInt as `thisArg`.

## Instance methods

- [BigInt.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt/prototype/toLocaleString)
  - : Returns a string with a language-sensitive representation of this BigInt value. Overrides the [`Object.prototype.toLocaleString()`](Web-JavaScript-Reference-Global_Objects-Object-toLocaleString--1c0a51e11b.md) method.
- [BigInt.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt/prototype/toString)
  - : Returns a string representing this BigInt value in the specified radix (base). Overrides the [`Object.prototype.toString()`](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) method.
- [BigInt.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt/prototype/valueOf)
  - : Returns this BigInt value. Overrides the [`Object.prototype.valueOf()`](Web-JavaScript-Reference-Global_Objects-Object-valueOf--c89180c090.md) method.

## Examples

### Calculating Primes

```js
function isPrime(n) {
  if (n < 2n) {
    return false;
  }
  if (n % 2n === 0n) {
    return n === 2n;
  }
  for (let factor = 3n; factor * factor <= n; factor += 2n) {
    if (n % factor === 0n) {
      return false;
    }
  }
  return true;
}

// Takes a BigInt value as an argument, returns nth prime number as a BigInt value
function nthPrime(nth) {
  let maybePrime = 2n;
  let prime = 0n;

  while (nth >= 0n) {
    if (isPrime(maybePrime)) {
      nth--;
      prime = maybePrime;
    }
    maybePrime++;
  }

  return prime;
}

nthPrime(20n);
// 73n
```

> [!NOTE]
> The `isPrime()` implementation is for demonstration only. For a real-world application, you would want to use a heavily [memoized](https://developer.mozilla.org/en-US/docs/Glossary/Memoization) algorithm such as the [Sieve of Eratosthenes](https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes) to avoid repeated calculations.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt)

## See also

- [`Number`](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)
- [`Number.MAX_SAFE_INTEGER`](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md)
