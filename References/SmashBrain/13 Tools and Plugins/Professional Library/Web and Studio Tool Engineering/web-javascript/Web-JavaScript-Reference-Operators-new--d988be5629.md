---
title: MDN — new
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b6f6aaea5f6cb9fd02448e6b652932207b86e4f2c434f37eb7db4290d8f25a1a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1076
---

# MDN — new

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Object prototypes](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--c428a368e6.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) · [Array() constructor](Web-JavaScript-Reference-Global_Objects-Array-Array--dd2655bada.md) · [BigInt() constructor](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) · [Boolean() constructor](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/new/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/new/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.new`

## Reference text

The **`new`** operator lets developers create an instance of a user-defined object type or of one of the built-in object types that has a constructor function.

[MDN InteractiveExample — JavaScript Demo: new operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new)

```js interactive-example
function Car(make, model, year) {
  this.make = make;
  this.model = model;
  this.year = year;
}

const car1 = new Car("Eagle", "Talon TSi", 1993);

console.log(car1.make);
// Expected output: "Eagle"
```

## Syntax

```js-nolint
new constructor
new constructor()
new constructor(arg1)
new constructor(arg1, arg2)
new constructor(arg1, arg2, /* …, */ argN)
```

### Parameters

- `constructor`
  - : A class or function that specifies the type of the object instance. The expression can be anything with sufficient [precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md), including an identifier, a [property access](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md), or another `new` expression, but [optional chaining](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md) is not allowed.
- `arg1`, `arg2`, …, `argN`
  - : A list of values that the `constructor` will be called with. `new Foo` is equivalent to `new Foo()`, i.e., if no argument list is specified, `Foo` is called without arguments.

## Description

When a function is called with the **`new`** keyword, the function will be used as a constructor. `new` will do the following things:

1. Creates a blank, plain JavaScript object. For convenience, let's call it `newInstance`.
2. Points `newInstance`'s [[Prototype]] to the constructor function's `prototype` property, if the `prototype` is an [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md). Otherwise, `newInstance` stays as a plain object with `Object.prototype` as its [[Prototype]].

   > [!NOTE]
   > Properties/objects added to the constructor function's `prototype` property are therefore accessible to all instances created from the constructor function.

3. Executes the constructor function with the given arguments, binding `newInstance` as the [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md) context (i.e., all references to `this` in the constructor function now refer to `newInstance`).
4. If the constructor function returns a [non-primitive](Web-JavaScript-Guide-Data_structures--9be14f31a3.md), this return value becomes the result of the whole `new` expression. Otherwise, if the constructor function doesn't return anything or returns a primitive, `newInstance` is returned instead. (Normally constructors don't return a value, but they can choose to do so to override the normal object creation process.)

[Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) can only be instantiated with the `new` operator — attempting to call a class without `new` will throw a `TypeError`.

Creating an object with a user-defined constructor function requires two steps:

1. Define the object type by writing a function that specifies its name and properties.
   For example, a constructor function to create an object `Foo` might look like this:

   ```js
   function Foo(bar1, bar2) {
     this.bar1 = bar1;
     this.bar2 = bar2;
   }
   ```

2. Create an instance of the object with `new`.

   ```js
   const myFoo = new Foo("Bar 1", 2021);
   ```

> [!NOTE]
> An object can have a property that is itself another object. See the examples below.

You can always add a property to a previously defined object instance. For example, the statement `car1.color = "black"` adds a property `color` to `car1`, and assigns it a value of `"black"`.

However, this does not affect any other objects. To add the new property to all objects of the same type, you must add the property to the constructor's `prototype` property. This defines a property that is shared by all objects created with that function, rather than by just one instance of the object type. The following code adds a `color` property with value `"original color"` to all objects of type `Car`, and then overwrites that value with the string `"black"` only in the instance object `car1`. For more information, see [prototype](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--c428a368e6.md).

```js
function Car() {}
const car1 = new Car();
const car2 = new Car();

console.log(car1.color); // undefined

Car.prototype.color = "original color";
console.log(car1.color); // 'original color'

car1.color = "black";
console.log(car1.color); // 'black'

console.log(Object.getPrototypeOf(car1).color); // 'original color'
console.log(Object.getPrototypeOf(car2).color); // 'original color'
console.log(car1.color); // 'black'
console.log(car2.color); // 'original color'
```

> [!NOTE]
> While the constructor function can be invoked like any regular function (i.e., without the `new` operator),
> in this case a new object is not created and the value of `this` is also different.

A function can know whether it is invoked with `new` by checking [`new.target`](Web-JavaScript-Reference-Operators-new-target--1e1d9b15d5.md). `new.target` is only `undefined` when the function is invoked without `new`. For example, you can have a function that behaves differently when it's called versus when it's constructed:

```js
function Car(color) {
  if (!new.target) {
    // Called as function.
    return `${color} car`;
  }
  // Called with new.
  this.color = color;
}

const a = Car("red"); // a is "red car"
const b = new Car("red"); // b is `Car { color: "red" }`
```

Prior to ES6, which introduced [classes](Web-JavaScript-Reference-Classes--c65d330ac0.md), most JavaScript built-ins are both callable and constructible, although many of them exhibit different behaviors. To name a few:

- [`Array()`](Web-JavaScript-Reference-Global_Objects-Array-Array--dd2655bada.md), [`Error()`](Web-JavaScript-Reference-Global_Objects-Error-Error--195bf88491.md), and [`Function()`](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) behave the same when called as a function or a constructor.
- [`Boolean()`](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md), [`Number()`](Web-JavaScript-Reference-Global_Objects-Number-Number--c3be1c7ce0.md), and [`String()`](Web-JavaScript-Reference-Global_Objects-String-String--54b791b6b5.md) coerce their argument to the respective primitive type when called, and return wrapper objects when constructed.
- [`Date()`](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) returns a string representing the current date when called, equivalent to `new Date().toString()`.

After ES6, the language is stricter about which are constructors and which are functions. For example:

- [`Symbol()`](Web-JavaScript-Reference-Global_Objects-Symbol-Symbol--8747605646.md) and [`BigInt()`](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) can only be called without `new`. Attempting to construct them will throw a `TypeError`.
- [`Proxy`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) and [`Map`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/Map) can only be constructed with `new`. Attempting to call them will throw a `TypeError`.

## Examples

### Object type and object instance

Suppose you want to create an object type for cars. You want this type of object to be
called `Car`, and you want it to have properties for make, model, and year.
To do this, you would write the following function:

```js
function Car(make, model, year) {
  this.make = make;
  this.model = model;
  this.year = year;
}
```

Now you can create an object called `myCar` as follows:

```js
const myCar = new Car("Eagle", "Talon TSi", 1993);
```

This statement creates `myCar` and assigns it the specified values for its
properties. Then the value of `myCar.make` is the string "Eagle",
`myCar.year` is the integer 1993, and so on.

You can create any number of `car` objects by calls to `new`. For
example:

```js
const kensCar = new Car("Nissan", "300ZX", 1992);
```

### Object property that is itself another object

Suppose you define an object called `Person` as follows:

```js
function Person(name, age, sex) {
  this.name = name;
  this.age = age;
  this.sex = sex;
}
```

And then instantiate two new `Person` objects as follows:

```js
const rand = new Person("Rand McNally", 33, "M");
const ken = new Person("Ken Jones", 39, "M");
```

Then you can rewrite the definition of `Car` to include an
`owner` property that takes a `Person` object, as follows:

```js
function Car(make, model, year, owner) {
  this.make = make;
  this.model = model;
  this.year = year;
  this.owner = owner;
}
```

To instantiate the new objects, you then use the following:

```js
const car1 = new Car("Eagle", "Talon TSi", 1993, rand);
const car2 = new Car("Nissan", "300ZX", 1992, ken);
```

Instead of passing a literal string or integer value when creating the new objects, the
above statements pass the objects `rand` and `ken` as the
parameters for the owners. To find out the name of the owner of `car2`, you
can access the following property:

```js
car2.owner.name;
```

### Using `new` with classes

```js
class Person {
  constructor(name) {
    this.name = name;
  }
  greet() {
    console.log(`Hello, my name is ${this.name}`);
  }
}

const p = new Person("Caroline");
p.greet(); // Hello, my name is Caroline
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new)

## See also

- [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)
- [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md)
- [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)
