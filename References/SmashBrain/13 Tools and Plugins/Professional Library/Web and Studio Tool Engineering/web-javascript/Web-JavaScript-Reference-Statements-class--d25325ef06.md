---
title: MDN — class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/class
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cc64ccdb6c7fd02d98059463fd4db23e32ed698f2e0d552e8d645b1ea080f737
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
---

# MDN — class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Hoisting](../glossary/Glossary-Hoisting--c501fe7e98.md) · [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) · [globalThis](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md) · [class expression](Web-JavaScript-Reference-Operators-class--61131ef869.md) · [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md) · [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/class) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/class/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/class/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.class`

## Reference text

The **`class`** declaration creates a [binding](https://developer.mozilla.org/en-US/docs/Glossary/binding) of a new [class](Web-JavaScript-Reference-Classes--c65d330ac0.md) to a given name.

You can also define classes using the [`class` expression](Web-JavaScript-Reference-Operators-class--61131ef869.md).

[MDN InteractiveExample — JavaScript Demo: class declaration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/class)

```js interactive-example
class Polygon {
  constructor(height, width) {
    this.area = height * width;
  }
}

console.log(new Polygon(4, 3).area);
// Expected output: 12
```

## Syntax

```js-nolint
class name {
  // class body
}
class name extends otherName {
  // class body
}
```

## Description

The class body of a class declaration is executed in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md). The `class` declaration is very similar to [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md):

- `class` declarations are scoped to blocks as well as functions.
- `class` declarations can only be accessed after the place of declaration is reached (see [temporal dead zone](Web-JavaScript-Reference-Statements-let--3f91581b25.md)). For this reason, `class` declarations are commonly regarded as [non-hoisted](../glossary/Glossary-Hoisting--c501fe7e98.md) (unlike [function declarations](Web-JavaScript-Reference-Statements-function--10e92f578e.md)).
- `class` declarations do not create properties on [globalThis](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md) when declared at the top level of a script (unlike [function declarations](Web-JavaScript-Reference-Statements-function--10e92f578e.md)).
- `class` declarations cannot be [redeclared](Web-JavaScript-Reference-Statements-let--3f91581b25.md) by any other declaration in the same scope.

Outside the class body, `class` declarations can be re-assigned like `let`, but you should avoid doing so. Within the class body, the binding is constant like `const`.

```js
class Foo {
  static {
    Foo = 1; // TypeError: Assignment to constant variable.
  }
}

class Foo2 {
  bar = (Foo2 = 1); // TypeError: Assignment to constant variable.
}

class Foo3 {}
Foo3 = 1;
console.log(Foo3); // 1
```

## Examples

### A class declaration

In the following example, we first define a class named `Rectangle`, then extend it to create a class named `FilledRectangle`.

Note that `super()`, used in the `constructor`, can only be used in constructors, and _must_ be called _before_ the `this` keyword can be used.

```js
class Rectangle {
  constructor(height, width) {
    this.name = "Rectangle";
    this.height = height;
    this.width = width;
  }
}

class FilledRectangle extends Rectangle {
  constructor(height, width, color) {
    super(height, width);
    this.name = "Filled rectangle";
    this.color = color;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/class)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/class)

## See also

- [`function`](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [`class` expression](Web-JavaScript-Reference-Operators-class--61131ef869.md)
- [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md)
