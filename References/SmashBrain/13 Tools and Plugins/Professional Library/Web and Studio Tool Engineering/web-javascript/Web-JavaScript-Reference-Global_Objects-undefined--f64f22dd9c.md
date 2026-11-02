---
title: MDN — undefined
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a6de585268976c89977451b4a341b2eb97f85f22a11d91a7ac443dca1d217c30
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 552
---

# MDN — undefined

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Primitive](../glossary/Glossary-Primitive--bafe050827.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Equality comparisons and sameness](Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md) · [globalThis](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/undefined/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/undefined/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-global-property`
- browser-compat: `javascript.builtins.undefined`

## Reference text

The **`undefined`** global property represents the primitive value [`undefined`](Web-JavaScript-Guide-Data_structures--9be14f31a3.md). It is one of JavaScript's [primitive types](../glossary/Glossary-Primitive--bafe050827.md).

[MDN InteractiveExample — JavaScript Demo: undefined](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined)

```js interactive-example
function test(t) {
  if (t === undefined) {
    return "Undefined value!";
  }
  return t;
}

let x;

console.log(test(x));
// Expected output: "Undefined value!"
```

## Value

The primitive value [`undefined`](Web-JavaScript-Guide-Data_structures--9be14f31a3.md).

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined)

## Description

`undefined` is a property of the _global object_. That is, it is a variable in global scope.

In all non-legacy browsers, `undefined` is a non-configurable, non-writable property. Even when this is not the case, avoid overriding it.

A variable that has not been assigned a value is of type `undefined`. A function returns `undefined` if a value was not [returned](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md). Accessing a property that does not exist also returns `undefined`. The [void](Web-JavaScript-Reference-Operators-void--ce5ef28def.md) operator always returns `undefined`.

> [!NOTE]
> While you can use `undefined` as an [identifier](https://developer.mozilla.org/en-US/docs/Glossary/identifier) (variable name) in any scope other than the global scope (because `undefined` is not a [reserved word](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md)), doing so is a very bad idea that will make your code difficult to maintain and debug.
>
> ```js example-bad
> // DON'T DO THIS
>
> (() => {
>   const undefined = "foo";
>   console.log(undefined, typeof undefined); // foo string
> })();
>
> ((undefined) => {
>   console.log(undefined, typeof undefined); // foo string
> })("foo");
> ```

## Examples

### Strict equality and undefined

You can use `undefined` and the strict equality and inequality operators to determine whether a variable has a value. In the following code, the variable `x` is not initialized, and the `if` statement evaluates to true.

```js
let x;
if (x === undefined) {
  // these statements execute
} else {
  // these statements do not execute
}
```

> [!NOTE]
> The _strict equality_ operator (as opposed to the _loose equality_ operator) must be used here, because `x == undefined` also checks whether `x` is `null`, while strict equality doesn't. This is because `null` is not equivalent to `undefined`.
>
> See [Equality comparison and sameness](Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md) for details.

### typeof operator and undefined

[typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md) can also determine whether a variable is `undefined`:

```js
let x;
if (typeof x === "undefined") {
  // these statements execute
}
```

One reason to use [typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md) is that it does not throw an error if the variable does not exist in the current scope.

```js
// x has not been declared before
// evaluates to true without errors
if (typeof x === "undefined") {
  // these statements execute
}

// Throws a ReferenceError
if (x === undefined) {
}
```

It also works with variables declared with `var` _after_ the check, because the declaration is hoisted to the top of the scope with value `undefined`.

```js
if (typeof x === "undefined") {
  // these statements execute
}
var x = 1;
```

This technique is usually only useful for testing global variables. You can know if a variable exists at any other scope (blocks, functions, modules, etc.) just by looking at the source code. The global scope is bound to the [global object](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md), so checking the existence of a variable in the global context can be done by checking the existence of a property on the _global object_, such as by using the [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) operator:

```js
if ("x" in window) {
  // These statements execute only if x is defined globally
}
```

However, none of the techniques above work if the variable is declared with `let`, `const`, or other lexical declarations. Using `typeof` before the line of declaration still produces a `ReferenceError`, due to the [temporal dead zone (TDZ)](Web-JavaScript-Reference-Statements-let--3f91581b25.md).

```js example-bad
if (typeof z === "undefined") {
  // Uncaught ReferenceError: Cannot access 'z' before initialization
}
let z = 1;
```

Furthermore, `let` and `const` declarations do not create properties on the global object, so they cannot be checked with the `in` operator either.

```js example-bad
let z;
if ("z" in window) {
  // false, even if z is declared globally with let or const
}
```

If you want to share global variables across different scripts, it is more advisable to use `var` or explicitly attach them to the global object:

```js
window.myGlobalVar = "foo";
```

### void operator and undefined

The [void](Web-JavaScript-Reference-Operators-void--ce5ef28def.md) operator can also be used to produce the `undefined` value. This is very commonly seen in minified code because `void 0` is 3 bytes shorter and cannot be overridden. You should usually avoid this pattern in your own code.

```js
let x;
if (x === void 0) {
  // these statements execute
}

// y has not been declared before
if (y === void 0) {
  // throws Uncaught ReferenceError: y is not defined
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined)

## See also

- [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
- [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md)
