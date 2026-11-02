---
title: MDN — Reflect
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3d19c0238ca9b56a48d1bc4ce92b5adc1e7733a92fc95dfded03fcda06c87ffb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 701
---

# MDN — Reflect

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [get](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) · [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) · [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md) · [Object.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Object-preventExtensions--c10b374b91.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/reflect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/reflect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-namespace`
- browser-compat: `javascript.builtins.Reflect`

## Reference text

The **`Reflect`** namespace object contains static methods for invoking interceptable JavaScript object internal methods. The methods are the same as those of [proxy handlers](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md).

## Description

Unlike most global objects, `Reflect` is not a constructor. You cannot use it with the [`new` operator](Web-JavaScript-Reference-Operators-new--d988be5629.md) or invoke the `Reflect` object as a function. All properties and methods of `Reflect` are static (just like the [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md) object).

The `Reflect` object provides a collection of static functions which have the same names as the [proxy handler methods](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md).

The major use case of `Reflect` is to provide default forwarding behavior in `Proxy` handler traps. A [trap](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) is used to intercept an operation on an object — it provides a custom implementation for an [object internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md). The `Reflect` API is used to invoke the corresponding internal method. For example, the code below creates a proxy `p` with a [`deleteProperty`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-deletePropert--b3ef955fee.md) trap that intercepts the `[[Delete]]` internal method. `Reflect.deleteProperty()` is used to invoke the default `[[Delete]]` behavior on `targetObject` directly. You can replace it with [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md), but using `Reflect` saves you from having to remember the syntax that each internal method corresponds to.

```js
const p = new Proxy(
  {},
  {
    deleteProperty(targetObject, property) {
      // Custom functionality: log the deletion
      console.log("Deleting property:", property);

      // Execute the default introspection behavior
      return Reflect.deleteProperty(targetObject, property);
    },
  },
);
```

The `Reflect` methods also allow finer control of how the internal method is invoked. For example, [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md) is the only way to construct a target function with a specific [`new.target`](Web-JavaScript-Reference-Operators-new-target--1e1d9b15d5.md) value. If you use the [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator to invoke a function, the `new.target` value is always the function itself. This has important effects with [subclassing](Web-JavaScript-Reference-Operators-new-target--1e1d9b15d5.md). For another example, [Reflect.get()](Web-JavaScript-Reference-Global_Objects-Reflect-get--ab01aea126.md) allows you to run a [getter](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) with a custom `this` value, while [property accessors](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md) always use the current object as the `this` value.

Nearly every `Reflect` method's behavior can be done with some other syntax or method. Some of these methods have corresponding static methods of the same name on [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md), although they do have some subtle differences. For the exact differences, see the description for each `Reflect` method.

## Static properties

- `Reflect[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Reflect"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Static methods

- [Reflect.apply()](Web-JavaScript-Reference-Global_Objects-Reflect-apply--33145f3a9f.md)
  - : Calls a `target` function with arguments as specified by the `argumentsList` parameter. See also [Function.prototype.apply()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/apply).
- [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md)
  - : The [`new` operator](Web-JavaScript-Reference-Operators-new--d988be5629.md) as a function. Equivalent to calling `new target(...argumentsList)`. Also provides the option to specify a different prototype.
- [Reflect.defineProperty()](Web-JavaScript-Reference-Global_Objects-Reflect-defineProperty--9172fc39b9.md)
  - : Similar to [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md). Returns a boolean that is `true` if the property was successfully defined.
- [Reflect.deleteProperty()](Web-JavaScript-Reference-Global_Objects-Reflect-deleteProperty--5783646fb5.md)
  - : The [`delete` operator](Web-JavaScript-Reference-Operators-delete--952c51b794.md) as a function. Equivalent to calling `delete target[propertyKey]`.
- [Reflect.get()](Web-JavaScript-Reference-Global_Objects-Reflect-get--ab01aea126.md)
  - : Returns the value of the property. Works like getting a property from an object (`target[propertyKey]`) as a function.
- [Reflect.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Reflect-getOwnPropertyDes--b8be3ae4ec.md)
  - : Similar to [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md). Returns a property descriptor of the given property if it exists on the object, [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) otherwise.
- [Reflect.getPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-getPrototypeOf--0617667422.md)
  - : Same as [Object.getPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf).
- [Reflect.has()](Web-JavaScript-Reference-Global_Objects-Reflect-has--bd77de817c.md)
  - : Returns a boolean indicating whether the target has the property. Either as own or inherited. Works like the [`in` operator](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) as a function.
- [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md)
  - : Same as [Object.isExtensible()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isExtensible). Returns a boolean that is `true` if the target is extensible.
- [Reflect.ownKeys()](Web-JavaScript-Reference-Global_Objects-Reflect-ownKeys--bb665632a9.md)
  - : Returns an array of the target object's own (not inherited) property keys.
- [Reflect.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Reflect-preventExtensions--4cced3fcee.md)
  - : Similar to [Object.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Object-preventExtensions--c10b374b91.md). Returns a boolean that is `true` if the update was successful.
- [Reflect.set()](Web-JavaScript-Reference-Global_Objects-Reflect-set--3951e1bf42.md)
  - : A function that assigns values to properties. Returns a boolean that is `true` if the update was successful.
- [Reflect.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-setPrototypeOf--cd16579884.md)
  - : A function that sets the prototype of an object. Returns a boolean that is `true` if the update was successful.

## Examples

### Detecting whether an object contains certain properties

```js
const duck = {
  name: "Maurice",
  color: "white",
  greeting() {
    console.log(`Quaaaack! My name is ${this.name}`);
  },
};

Reflect.has(duck, "color");
// true
Reflect.has(duck, "haircut");
// false
```

### Returning the object's own keys

```js
Reflect.ownKeys(duck);
// [ "name", "color", "greeting" ]
```

### Adding a new property to the object

```js
Reflect.set(duck, "eyes", "black");
// returns "true" if successful
// "duck" now contains the property "eyes: 'black'"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect)

## See also

- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)
