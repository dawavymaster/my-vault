---
title: MDN — Hoisting
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Hoisting
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 125917fba1192cfd785154d95409219b6bd7313ae90a05cd940f552098c54380
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 627
---

# MDN — Hoisting

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scope](Glossary-Scope--b99b598c9c.md) · [Functions](../web-javascript/Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Grammar and types](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) · [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) · [Using classes](../web-javascript/Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Hoisting) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/hoisting/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/hoisting/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

JavaScript **Hoisting** refers to the process whereby the interpreter appears to move the _declaration_ of functions, variables, classes, or imports to the top of their [scope](Glossary-Scope--b99b598c9c.md), prior to execution of the code.

_Hoisting_ is not a term normatively defined in the ECMAScript specification. The spec does define a group of declarations as [_HoistableDeclaration_](https://tc39.es/ecma262/multipage/ecmascript-language-statements-and-declarations.html#prod-HoistableDeclaration), but this only includes [`function`](../web-javascript/Web-JavaScript-Reference-Statements-function--10e92f578e.md), [`function*`](../web-javascript/Web-JavaScript-Reference-Statements-function--b3fcef6eea.md), [`async function`](../web-javascript/Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md), and [`async function*`](../web-javascript/Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md) declarations. Hoisting is often considered a feature of [`var`](../web-javascript/Web-JavaScript-Reference-Statements-var--473f77edc4.md) declarations as well, although in a different way. In colloquial terms, any of the following behaviors may be regarded as hoisting:

1. Being able to use a variable's value in its scope before the line it is declared. ("Value hoisting")
2. Being able to reference a variable in its scope before the line it is declared, without throwing a [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError), but the value is always [`undefined`](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md). ("Declaration hoisting")
3. The declaration of the variable causes behavior changes in its scope before the line in which it is declared.
4. The side effects of a declaration are produced before evaluating the rest of the code that contains it.

The four function declarations above are hoisted with type 1 behavior; `var` declaration is hoisted with type 2 behavior; [`let`](../web-javascript/Web-JavaScript-Reference-Statements-let--3f91581b25.md), [`const`](../web-javascript/Web-JavaScript-Reference-Statements-const--96a2e8d097.md), and [`class`](../web-javascript/Web-JavaScript-Reference-Statements-class--d25325ef06.md) declarations (also collectively called _lexical declarations_) are hoisted with type 3 behavior; [`import`](../web-javascript/Web-JavaScript-Reference-Statements-import--c86a159b3c.md) declarations are hoisted with type 1 and type 4 behavior.

Some prefer to see `let`, `const`, and `class` as non-hoisting, because the [temporal dead zone](../web-javascript/Web-JavaScript-Reference-Statements-let--3f91581b25.md) strictly forbids any use of the variable before its declaration. This dissent is fine, since hoisting is not a universally-agreed term. However, the temporal dead zone can cause other observable changes in its scope, which suggests there's some form of hoisting:

```js
const x = 1;
{
  console.log(x); // ReferenceError
  const x = 2;
}
```

If the `const x = 2` declaration is not hoisted at all (as in, it only comes into effect when it's executed), then the `console.log(x)` statement should be able to read the `x` value from the outer scope. However, because the `const` declaration still "taints" the entire scope it's defined in, the `console.log(x)` statement reads the `x` from the `const x = 2` declaration instead, which is not yet initialized, and throws a [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError). Still, it may be more useful to characterize lexical declarations as non-hoisting, because from a utilitarian perspective, the hoisting of these declarations doesn't bring any meaningful features.

Note that the following is not a form of hoisting:

```js
{
  var x = 1;
}
console.log(x); // 1
```

There's no "access before declaration" here; it's simply because `var` declarations are not scoped to blocks.

For more information on hoisting, see:

- `var`/`let`/`const` hoisting — [Grammar and types guide](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
- `function` hoisting — [Functions guide](../web-javascript/Web-JavaScript-Guide-Functions--4bf49778b1.md)
- `class` hoisting — [Classes guide](../web-javascript/Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md)
- `import` hoisting — [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md)

## See also

- [`var` statement](../web-javascript/Web-JavaScript-Reference-Statements-var--473f77edc4.md)
- [`let` statement](../web-javascript/Web-JavaScript-Reference-Statements-let--3f91581b25.md)
- [`const` statement](../web-javascript/Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
- [`function` statement](../web-javascript/Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [`class` statement](../web-javascript/Web-JavaScript-Reference-Statements-class--d25325ef06.md)
- [`import` statement](../web-javascript/Web-JavaScript-Reference-Statements-import--c86a159b3c.md)
