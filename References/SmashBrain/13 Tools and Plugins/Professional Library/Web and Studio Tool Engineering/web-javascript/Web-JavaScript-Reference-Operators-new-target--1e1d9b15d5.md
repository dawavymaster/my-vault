---
title: MDN — new.target
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new.target
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e73200b7f4c3be68f31a6e556d3d7cc8abfb82715ab870f4b191536c55a0454f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 706
---

# MDN — new.target

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) · [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) · [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new.target) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/new.target/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/new.target/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.operators.new_target`

## Reference text

The **`new.target`** meta-property lets you detect whether a function or constructor was called using the [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator. In constructors and functions invoked using the [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator, `new.target` returns a reference to the constructor or function that `new` was called upon. In normal function calls, `new.target` is [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

[MDN InteractiveExample — JavaScript Demo: new.target](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new.target)

```js interactive-example
function Foo() {
  if (!new.target) {
    throw new TypeError("calling Foo constructor without new is invalid");
  }
}

try {
  Foo();
} catch (e) {
  console.log(e);
  // Expected output: TypeError: calling Foo constructor without new is invalid
}
```

## Syntax

```js-nolint
new.target
```

### Value

`new.target` is guaranteed to be a constructable function value or `undefined`.

- In class constructors, it refers to the class that `new` was called upon, which may be a subclass of the current constructor, because subclasses transitively call the superclass's constructor through [`super()`](Web-JavaScript-Reference-Operators-super--6affcd72ae.md).
- In ordinary functions, if the function is constructed directly with [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md), `new.target` refers to the function itself. If the function is called without `new`, `new.target` is [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md). Functions can be used as the base class for [`extends`](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md), in which case `new.target` may refer to the subclass.
- If a constructor (class or function) is called via [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md), then `new.target` refers to the value passed as `newTarget` (which defaults to `target`).
- In [arrow functions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md), `new.target` is inherited from the surrounding scope. If the arrow function is not defined within another class or function which has a `new.target` [binding](https://developer.mozilla.org/en-US/docs/Glossary/binding), then a syntax error is thrown.
- In [static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md), `new.target` is [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

## Description

The `new.target` syntax consists of the keyword `new`, a dot, and the identifier `target`. Because `new` is a [reserved word](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md), not an identifier, this is not a [property accessor](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md), but a special expression syntax.

The `new.target` meta-property is available in all function/class bodies; using `new.target` outside of functions or classes is a syntax error.

## Examples

### new\.target in function calls

In normal function calls (as opposed to constructor function calls), `new.target` is [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md). This lets you detect whether a function was called with [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) as a constructor.

```js
function Foo() {
  if (!new.target) {
    throw new Error("Foo() must be called with new");
  }
  console.log("Foo instantiated with new");
}

new Foo(); // Logs "Foo instantiated with new"
Foo(); // Throws "Foo() must be called with new"
```

### new\.target in constructors

In class constructors, `new.target` refers to the constructor that was directly invoked by `new`. This is also the case if the constructor is in a parent class and was delegated from a child constructor. `new.target` points to the class that `new` was called upon. For example, when `b` was initialized using `new B()`, the name of `B` was printed; and similarly, in case of `a`, the name of class `A` was printed.

```js
class A {
  constructor() {
    console.log(new.target.name);
  }
}

class B extends A {
  constructor() {
    super();
  }
}

const a = new A(); // Logs "A"
const b = new B(); // Logs "B"
```

### new\.target using Reflect.construct()

Before [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md) or classes, it was common to implement inheritance by passing the value of [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md), and letting the base constructor mutate it.

```js example-bad
function Base() {
  this.name = "Base";
}

function Extended() {
  // Only way to make the Base() constructor work on the existing
  // `this` value instead of a new object that `new` creates.
  Base.call(this);
  this.otherProperty = "Extended";
}

Object.setPrototypeOf(Extended.prototype, Base.prototype);
Object.setPrototypeOf(Extended, Base);

console.log(new Extended()); // Extended { name: 'Base', otherProperty: 'Extended' }
```

However, [call()](Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md) and [apply()](Web-JavaScript-Reference-Global_Objects-Function-apply--d5cae233a8.md) actually _call_ the function instead of _constructing_ it, so `new.target` has value `undefined`. This means that if `Base()` checks whether it's constructed with `new`, an error will be thrown, or it may behave in other unexpected ways. For example, you can't extend [`Map`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/Map) this way, because the `Map()` constructor cannot be called without `new`.

All built-in constructors directly construct the entire prototype chain of the new instance by reading `new.target.prototype`. So to make sure that (1) `Base` is constructed with `new`, and (2) `new.target` points to the subclass instead of `Base` itself, we need to use [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md).

```js
function BetterMap(entries) {
  // Call the base class constructor, but setting `new.target` to the subclass,
  // so that the instance created has the correct prototype chain.
  return Reflect.construct(Map, [entries], BetterMap);
}

BetterMap.prototype.upsert = function (key, actions) {
  if (this.has(key)) {
    this.set(key, actions.update(this.get(key)));
  } else {
    this.set(key, actions.insert());
  }
};

Object.setPrototypeOf(BetterMap.prototype, Map.prototype);
Object.setPrototypeOf(BetterMap, Map);

const map = new BetterMap([["a", 1]]);
map.upsert("a", {
  update: (value) => value + 1,
  insert: () => 1,
});
console.log(map.get("a")); // 2
```

> [!NOTE]
> In fact, due to the lack of `Reflect.construct()`, it is not possible to properly subclass built-ins (like [`Error` subclassing](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)) when transpiling to pre-ES6 code.

However, if you are writing ES6 code, prefer using classes and `extends` instead, as it's more readable and less error-prone.

```js
class BetterMap extends Map {
  // The constructor is omitted because it's just the default one

  upsert(key, actions) {
    if (this.has(key)) {
      this.set(key, actions.update(this.get(key)));
    } else {
      this.set(key, actions.insert());
    }
  }
}

const map = new BetterMap([["a", 1]]);
map.upsert("a", {
  update: (value) => value + 1,
  insert: () => 1,
});
console.log(map.get("a")); // 2
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new.target)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new.target)

## See also

- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md)
- [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md)
- [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md)
