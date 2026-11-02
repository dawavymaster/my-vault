---
title: MDN — typeof
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d01ae3c4887466e02800eb0e8b02ccec4d563bbe5dd29d9f292e5275133d1d40
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 655
---

# MDN — typeof

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [Primitive](../glossary/Glossary-Primitive--bafe050827.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/typeof/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/typeof/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.typeof`

## Reference text

The **`typeof`** operator returns a string indicating the type of the operand's value.

[MDN InteractiveExample — JavaScript Demo: typeof operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof)

```js interactive-example
console.log(typeof 42);
// Expected output: "number"

console.log(typeof "blubber");
// Expected output: "string"

console.log(typeof true);
// Expected output: "boolean"

console.log(typeof undeclaredVariable);
// Expected output: "undefined"
```

## Syntax

```js-nolint
typeof operand
```

### Parameters

- `operand`
  - : An expression representing the object or [primitive](../glossary/Glossary-Primitive--bafe050827.md) whose type is to be returned.

## Description

The following table summarizes the possible return values of `typeof`. For more information about types and primitives, see also the [JavaScript data structure](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) page.

| Type                                                                                                                                                                                                     | Result                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- |
| [Undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)                                                                                                                               | `"undefined"`                       |
| [Null](Web-JavaScript-Reference-Operators-null--50da0e10c7.md)                                                                                                                                              | `"object"` ([reason](#typeof_null)) |
| [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)                                                                                                                                   | `"boolean"`                         |
| [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)                                                                                                                                     | `"number"`                          |
| [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md)                                                                                                                                     | `"bigint"`                          |
| [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)                                                                                                                                     | `"string"`                          |
| [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)                                                                                                                                     | `"symbol"`                          |
| [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) (implements [[Call]] in ECMA-262 terms; [classes](Web-JavaScript-Reference-Statements-class--d25325ef06.md) are functions as well) | `"function"`                        |
| Any other object                                                                                                                                                                                         | `"object"`                          |

This list of values is exhaustive. No spec-compliant engines are reported to produce (or had historically produced) values other than those listed.

## Examples

### Basic usage

```js
// Numbers
typeof 37 === "number";
typeof 3.14 === "number";
typeof 42 === "number";
typeof Math.LN2 === "number";
typeof Infinity === "number";
typeof NaN === "number"; // Despite being "Not-A-Number"
typeof Number("1") === "number"; // Number tries to parse things into numbers
typeof Number("shoe") === "number"; // including values that cannot be type coerced to a number

typeof 42n === "bigint";

// Strings
typeof "" === "string";
typeof "bla" === "string";
typeof `template literal` === "string";
typeof "1" === "string"; // note that a number within a string is still typeof string
typeof typeof 1 === "string"; // typeof always returns a string
typeof String(1) === "string"; // String converts anything into a string, safer than toString

// Booleans
typeof true === "boolean";
typeof false === "boolean";
typeof Boolean(1) === "boolean"; // Boolean() will convert values based on if they're truthy or falsy
typeof !!1 === "boolean"; // two calls of the ! (logical NOT) operator are equivalent to Boolean()

// Symbols
typeof Symbol() === "symbol";
typeof Symbol("foo") === "symbol";
typeof Symbol.iterator === "symbol";

// Undefined
typeof undefined === "undefined";
typeof declaredButUndefinedVariable === "undefined";
typeof undeclaredVariable === "undefined";

// Objects
typeof { a: 1 } === "object";

// use Array.isArray or Object.prototype.toString.call
// to differentiate regular objects from arrays
typeof [1, 2, 4] === "object";

typeof new Date() === "object";
typeof /regex/ === "object";

// The following are confusing, dangerous, and wasteful. Avoid them.
typeof new Boolean(true) === "object";
typeof new Number(1) === "object";
typeof new String("abc") === "object";

// Functions
typeof function () {} === "function";
typeof class C {} === "function";
typeof Math.sin === "function";
```

### typeof null

```js
// This stands since the beginning of JavaScript
typeof null === "object";
```

In the first implementation of JavaScript, JavaScript values were represented as a type tag and a value. The type tag for objects was `0`. `null` was represented as the NULL pointer (`0x00` in most platforms). Consequently, `null` had `0` as type tag, hence the `typeof` return value `"object"`. ([reference](https://2ality.com/2013/10/typeof-null.html))

A fix was proposed for ECMAScript (via an opt-in), but [was rejected](https://web.archive.org/web/20160331031419/http://wiki.ecmascript.org:80/doku.php?id=harmony:typeof_null). It would have resulted in `typeof null === "null"`.

### Using new operator

All constructor functions called with [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) will return non-primitives (`"object"` or `"function"`). Most return objects, with the notable exception being [`Function`](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md), which returns a function.

```js
const str = new String("String");
const num = new Number(100);

typeof str; // "object"
typeof num; // "object"

const func = new Function();

typeof func; // "function"
```

### Need for parentheses in syntax

The `typeof` operator has higher [precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md) than binary operators like addition (`+`). Therefore, parentheses are needed to evaluate the type of an addition result.

```js
// Parentheses can be used for determining the data type of expressions.
const someData = 99;

typeof someData + " foo"; // "number foo"
typeof (someData + " foo"); // "string"
```

### Interaction with undeclared and uninitialized variables

`typeof` works with undeclared identifiers, returning `"undefined"` instead of throwing an error.

```js
typeof undeclaredVariable; // "undefined"
```

However, using `typeof` on lexical declarations ([let](Web-JavaScript-Reference-Statements-let--3f91581b25.md) [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md), [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md) [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md), and [`class`](Web-JavaScript-Reference-Statements-class--d25325ef06.md)) in the same block before the place of declaration will throw a [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError). Block scoped variables are in a _[temporal dead zone](Web-JavaScript-Reference-Statements-let--3f91581b25.md)_ from the start of the block until the initialization is processed, during which it will throw an error if accessed.

```js example-bad
typeof newLetVariable; // ReferenceError
typeof newConstVariable; // ReferenceError
typeof newClass; // ReferenceError

let newLetVariable;
const newConstVariable = "hello";
class newClass {}
```

See [`typeof` operator and `undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) for more details.

### Exceptional behavior of document.all

All current browsers expose a non-standard host object [`document.all`](https://developer.mozilla.org/en-US/docs/Web/API/Document/all) with type `undefined`.

```js
typeof document.all === "undefined";
```

Although `document.all` is also [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) and [loosely equal](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) to `undefined`, it is not [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md). The case of `document.all` having type `"undefined"` is classified in the web standards as a "willful violation" of the original ECMAScript standard for web compatibility.

### Custom method that gets a more specific type

`typeof` is very useful, but it's not as versatile as might be required. For example, `typeof []` is `"object"`, as well as `typeof new Date()`, `typeof /abc/`, etc.

For greater specificity in checking types, here we present a custom `type(value)` function, which mostly mimics the behavior of `typeof`, but for non-primitives (i.e., objects and functions), it returns a more granular type name where possible.

```js
function type(value) {
  if (value === null) {
    return "null";
  }
  const baseType = typeof value;
  // Primitive types
  if (!["object", "function"].includes(baseType)) {
    return baseType;
  }

  // Symbol.toStringTag often specifies the "display name" of the
  // object's class. It's used in Object.prototype.toString().
  const tag = value[Symbol.toStringTag];
  if (typeof tag === "string") {
    return tag;
  }

  // If it's a function whose source code starts with the "class" keyword
  if (
    baseType === "function" &&
    Function.prototype.toString.call(value).startsWith("class")
  ) {
    return "class";
  }

  // The name of the constructor; for example `Array`, `GeneratorFunction`,
  // `Number`, `String`, `Boolean` or `MyCustomClass`
  const className = value.constructor.name;
  if (typeof className === "string" && className !== "") {
    return className;
  }

  // At this point there's no robust way to get the type of value,
  // so we use the base implementation.
  return baseType;
}
```

For checking potentially non-existent variables that would otherwise throw a [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError), use `typeof nonExistentVar === "undefined"` because this behavior cannot be mimicked with custom code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof)

## See also

- [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)
- [`document.all` willful violation of the standard](https://github.com/tc39/ecma262/issues/668)
