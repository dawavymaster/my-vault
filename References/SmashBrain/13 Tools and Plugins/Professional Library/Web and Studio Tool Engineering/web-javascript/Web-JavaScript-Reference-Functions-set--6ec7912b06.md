---
title: MDN — set
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/set
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9de5fcbfd991cae170d203e507945276defeddb8827b0e4721c3bcb365301cac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 496
---

# MDN — set

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Working with objects](Web-JavaScript-Guide-Working_with_objects--5b1504f144.md) · [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [static](Web-JavaScript-Reference-Classes-static--0076ca4236.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [get](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/set) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/functions/set/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/functions/set/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.functions.set`

## Reference text

The **`set`** syntax binds an object property to a function to be called when there is an attempt to set that property. It can also be used in [classes](Web-JavaScript-Reference-Classes--c65d330ac0.md).

[MDN InteractiveExample — JavaScript Demo: Setter declaration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/set)

```js interactive-example
const language = {
  set current(name) {
    this.log.push(name);
  },
  log: [],
};

language.current = "EN";
language.current = "FA";

console.log(language.log);
// Expected output: Array ["EN", "FA"]
```

## Syntax

```js-nolint
{ set prop(val) { /* … */ } }
{ set [expression](val) { /* … */ } }
```

There are some additional syntax restrictions:

- A setter must have exactly one parameter.

### Parameters

- `prop`
  - : The name of the property to bind to the given function. In the same way as other properties in [object initializers](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md), it can be a string literal, a number literal, or an identifier.
- `val`
  - : An alias for the variable that holds the value attempted to be assigned to
    `prop`.
- `expression`
  - : You can also use expressions for a computed property name to bind to the given function.

## Description

In JavaScript, a setter can be used to execute a function whenever an attempt is made to change a property's value. Setters are most often used in conjunction with getters.

An object property is either a data property or an accessor property, but it cannot simultaneously be both. Read [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) for more information. The setter syntax allows you to specify the setter function in an object initializer.

```js
const obj = {
  set prop(val) {
    // setter, the code executed when setting obj.prop
  },
};
```

Properties defined using this syntax are own properties of the created object, and they are configurable and enumerable.

## Examples

### Defining a setter on new objects in object initializers

The following example defines a pseudo-property `current` of object
`language`. When `current` is assigned a value, it updates
`log` with that value:

```js
const language = {
  set current(name) {
    this.log.push(name);
  },
  log: [],
};

language.current = "EN";
console.log(language.log); // ['EN']

language.current = "FA";
console.log(language.log); // ['EN', 'FA']
```

Note that `current` is not defined, and any attempts to access it will
result in `undefined`.

### Using setters in classes

You can use the exact same syntax to define public instance setters that are available on class instances. In classes, you don't need the comma separator between methods.

```js
class ClassWithGetSet {
  #msg = "hello world";
  get msg() {
    return this.#msg;
  }
  set msg(x) {
    this.#msg = `hello ${x}`;
  }
}

const instance = new ClassWithGetSet();
console.log(instance.msg); // "hello world"

instance.msg = "cake";
console.log(instance.msg); // "hello cake"
```

Setter properties are defined on the `prototype` property of the class and are thus shared by all instances of the class. Unlike setter properties in object literals, setter properties in classes are not enumerable.

Static setters and private setters use similar syntaxes, which are described in the [`static`](Web-JavaScript-Reference-Classes-static--0076ca4236.md) and [private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) pages.

### Removing a setter with the `delete` operator

If you want to remove the setter, you can just [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md)
it:

```js
delete language.current;
```

### Defining a setter on existing objects using `defineProperty`

To append a setter to an _existing_ object, use
[Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md).

```js
const o = { a: 0 };

Object.defineProperty(o, "b", {
  set(x) {
    this.a = x / 2;
  },
});

o.b = 10;
// Runs the setter, which assigns 10 / 2 (5) to the 'a' property

console.log(o.a); // 5
```

### Using a computed property name

```js
const expr = "foo";

const obj = {
  baz: "bar",
  set [expr](v) {
    this.baz = v;
  },
};

console.log(obj.baz); // "bar"

obj.foo = "baz";
// Run the setter

console.log(obj.baz); // "baz"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/set)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/set)

## See also

- [Working with objects](Web-JavaScript-Guide-Working_with_objects--5b1504f144.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [`get`](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md)
- [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md)
- [Object initializer](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md)
- [class](Web-JavaScript-Reference-Statements-class--d25325ef06.md)
- [Property accessors](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)
- [Incompatible ES5 change: literal getter and setter functions must now have exactly zero or one arguments](https://whereswalden.com/2010/08/22/incompatible-es5-change-literal-getter-and-setter-functions-must-now-have-exactly-zero-or-one-arguments/) by Jeff Walden (2010)
- [More SpiderMonkey changes: ancient, esoteric, very rarely used syntax for creating getters and setters is being removed](https://whereswalden.com/2010/04/16/more-spidermonkey-changes-ancient-esoteric-very-rarely-used-syntax-for-creating-getters-and-setters-is-being-removed/) by Jeff Walden (2010)
