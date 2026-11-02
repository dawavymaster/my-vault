---
title: MDN — Classes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1a4c0622a47f35f6b4d2b7113bf014be55071c9510085cb0817a960c48aa8300
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1562
---

# MDN — Classes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) · [Using classes](Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [Public class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md) · [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) · [constructor](Web-JavaScript-Reference-Classes-constructor--2d58f240b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/classes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/classes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `javascript.classes`

## Reference text

Classes are a template for creating objects. They encapsulate data with code to work on that data. Classes in JS are built on [prototypes](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) but also have some syntax and semantics that are unique to classes.

For more examples and explanations, see the [Using classes](Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md) guide.

## Description

### Defining classes

Classes are in fact "special [functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)", and just as you can define [function expressions](Web-JavaScript-Reference-Operators-function--a458c48745.md) and [function declarations](Web-JavaScript-Reference-Statements-function--10e92f578e.md), a class can be defined in two ways: a [class expression](Web-JavaScript-Reference-Operators-class--61131ef869.md) or a [class declaration](Web-JavaScript-Reference-Statements-class--d25325ef06.md).

```js
// Declaration
class Rectangle {
  constructor(height, width) {
    this.height = height;
    this.width = width;
  }
}

// Expression; the class is anonymous but assigned to a variable
const Rectangle = class {
  constructor(height, width) {
    this.height = height;
    this.width = width;
  }
};

// Expression; the class has its own name
const Rectangle = class Rectangle2 {
  constructor(height, width) {
    this.height = height;
    this.width = width;
  }
};
```

Like function expressions, class expressions may be anonymous, or have a name that's different from the variable that it's assigned to. However, unlike function declarations, class declarations have the same [temporal dead zone](Web-JavaScript-Reference-Statements-let--3f91581b25.md) restrictions as `let` or `const` and behave as if they are [not hoisted](Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md).

### Class body

The body of a class is the part that is in curly braces `{}`. This is where you define class members, such as methods or constructor.

The body of a class is executed in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md) even without the `"use strict"` directive.

A class element can be characterized by three aspects:

- Kind: Getter, setter, method, or field
- Location: Static or instance
- Visibility: Public or private

Together, they add up to 16 possible combinations. To divide the reference more logically and avoid overlapping content, the different elements are introduced in detail in different pages:

- [Method definitions](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md)
  - : Public instance method
- [getter](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md)
  - : Public instance getter
- [setter](Web-JavaScript-Reference-Functions-set--6ec7912b06.md)
  - : Public instance setter
- [Public class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md)
  - : Public instance field
- [`static`](Web-JavaScript-Reference-Classes-static--0076ca4236.md)
  - : Public static method, getter, setter, and field
- [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md)
  - : Everything that's private

> [!NOTE]
> Private elements have the restriction that all private names declared in the same class must be unique. All other public properties do not have this restriction — you can have multiple public properties with the same name, and the last one overwrites the others. This is the same behavior as in [object initializers](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md).

In addition, there are two special class element syntaxes: [`constructor`](#constructor) and [static initialization blocks](#static_initialization_blocks), with their own references.

#### Constructor

The [constructor](Web-JavaScript-Reference-Classes-constructor--2d58f240b5.md) method is a special method for creating and initializing an object created with a class. There can only be one special method with the name "constructor" in a class — a [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError) is thrown if the class contains more than one occurrence of a `constructor` method.

A constructor can use the [`super`](Web-JavaScript-Reference-Operators-super--6affcd72ae.md) keyword to call the constructor of the super class.

You can create instance properties inside the constructor:

```js
class Rectangle {
  constructor(height, width) {
    this.height = height;
    this.width = width;
  }
}
```

Alternatively, if your instance properties' values do not depend on the constructor's arguments, you can define them as [class fields](#field_declarations).

#### Static initialization blocks

[Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) allow flexible initialization of [static properties](#static_methods_and_fields), including the evaluation of statements during initialization, while granting access to the private scope.

Multiple static blocks can be declared, and these can be interleaved with the declaration of static fields and methods (all static items are evaluated in declaration order).

#### Methods

Methods are defined on the prototype of each class instance and are shared by all instances. Methods can be plain functions, async functions, generator functions, or async generator functions. For more information, see [method definitions](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md).

```js
class Rectangle {
  constructor(height, width) {
    this.height = height;
    this.width = width;
  }
  // Getter
  get area() {
    return this.calcArea();
  }
  // Method
  calcArea() {
    return this.height * this.width;
  }
  *getSides() {
    yield this.height;
    yield this.width;
    yield this.height;
    yield this.width;
  }
}

const square = new Rectangle(10, 10);

console.log(square.area); // 100
console.log([...square.getSides()]); // [10, 10, 10, 10]
```

#### Static methods and fields

The [static](Web-JavaScript-Reference-Classes-static--0076ca4236.md) keyword defines a static method or field for a class. Static properties (fields and methods) are defined on the class itself instead of each instance. Static methods are often used to create utility functions for an application, whereas static fields are useful for caches, fixed-configuration, or any other data that doesn't need to be replicated across instances.

```js
class Point {
  constructor(x, y) {
    this.x = x;
    this.y = y;
  }

  static displayName = "Point";
  static distance(a, b) {
    const dx = a.x - b.x;
    const dy = a.y - b.y;

    return Math.hypot(dx, dy);
  }
}

const p1 = new Point(5, 5);
const p2 = new Point(10, 10);
p1.displayName; // undefined
p1.distance; // undefined
p2.displayName; // undefined
p2.distance; // undefined

console.log(Point.displayName); // "Point"
console.log(Point.distance(p1, p2)); // 7.0710678118654755
```

#### Field declarations

With the class field declaration syntax, the [constructor](#constructor) example can be written as:

```js
class Rectangle {
  height = 0;
  width;
  constructor(height, width) {
    this.height = height;
    this.width = width;
  }
}
```

Class fields are similar to object properties, not variables, so we don't use keywords such as `const` to declare them. In JavaScript, [private elements](#private_elements) use a special identifier syntax, so modifier keywords like `public` and `private` should not be used either.

As seen above, the fields can be declared with or without a default value. Fields without default values default to `undefined`. By declaring fields up-front, class definitions become more self-documenting, and the fields are always present, which help with optimizations.

See [public class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md) for more information.

#### Private elements

Using private fields, the definition can be refined as below.

```js
class Rectangle {
  #height = 0;
  #width;
  constructor(height, width) {
    this.#height = height;
    this.#width = width;
  }
}
```

It's an error to reference private fields from outside of the class; they can only be read or written within the class body.
By defining things that are not visible outside of the class, you ensure that your classes' users can't depend on internals, which may change from version to version.

Private fields can only be declared up-front in a field declaration. They cannot be created later through assigning to them, the way that normal properties can.

Private methods and accessors can also be defined using the same syntax as their public counterparts, but with the identifier starting with `#`.

For more information, see [private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md).

### Inheritance

The [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) keyword is used in _class declarations_ or _class expressions_ to create a class as a child of another constructor (either a class or a function).

```js
class Animal {
  constructor(name) {
    this.name = name;
  }

  speak() {
    console.log(`${this.name} makes a noise.`);
  }
}

class Dog extends Animal {
  constructor(name) {
    super(name); // call the super class constructor and pass in the name parameter
  }

  speak() {
    console.log(`${this.name} barks.`);
  }
}

const d = new Dog("Mitzie");
d.speak(); // Mitzie barks.
```

If there is a constructor present in the subclass, it needs to first call `super()` before using `this`. The [super](Web-JavaScript-Reference-Operators-super--6affcd72ae.md) keyword can also be used to call corresponding methods of super class.

```js
class Cat {
  constructor(name) {
    this.name = name;
  }

  speak() {
    console.log(`${this.name} makes a noise.`);
  }
}

class Lion extends Cat {
  speak() {
    super.speak();
    console.log(`${this.name} roars.`);
  }
}

const l = new Lion("Fuzzy");
l.speak();
// Fuzzy makes a noise.
// Fuzzy roars.
```

### Evaluation order

When a [`class` declaration](Web-JavaScript-Reference-Statements-class--d25325ef06.md) or [`class` expression](Web-JavaScript-Reference-Operators-class--61131ef869.md) is evaluated, its various components are evaluated in the following order:

1. The [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) clause, if present, is first evaluated. It must evaluate to a valid constructor function or `null`, or a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown.
2. The [constructor](Web-JavaScript-Reference-Classes-constructor--2d58f240b5.md) method is extracted, substituted with a default implementation if `constructor` is not present. However, because the `constructor` definition is only a method definition, this step is not observable.
3. The class elements' property keys are evaluated in the order of declaration. If the property key is computed, the computed expression is evaluated, with the `this` value set to the `this` value surrounding the class (not the class itself). None of the property values are evaluated yet.
4. Methods and accessors are installed in the order of declaration. Instance methods and accessors are installed on the `prototype` property of the current class, and static methods and accessors are installed on the class itself. Private instance methods and accessors are saved to be installed on the instance directly later. This step is not observable.
5. The class is now initialized with the prototype specified by `extends` and implementation specified by `constructor`. For all steps above, if an evaluated expression tries to access the name of the class, a [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError) is thrown because the class is not initialized yet.
6. The class elements' values are evaluated in the order of declaration:
   - For each [instance field](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md) (public or private), its initializer expression is saved. The initializer is evaluated during instance creation, at the start of the constructor (for base classes) or immediately before the `super()` call returns (for derived classes).
   - For each [static field](Web-JavaScript-Reference-Classes-static--0076ca4236.md) (public or private), its initializer is evaluated with `this` set to the class itself, and the property is created on the class.
   - [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) are evaluated with `this` set to the class itself.
7. The class is now fully initialized and can be used as a constructor function.

For how instances are created, see the [constructor](Web-JavaScript-Reference-Classes-constructor--2d58f240b5.md) reference.

## Examples

### Binding this with instance and static methods

When a static or instance method is called without a value for [this](Web-JavaScript-Reference-Operators-this--623ce96d45.md), such as by assigning the method to a variable and then calling it, the `this` value will be `undefined` inside the method. This behavior is the same even if the [`"use strict"`](Web-JavaScript-Reference-Strict_mode--99e968080d.md) directive isn't present, because code within the `class` body is always executed in strict mode.

```js
class Animal {
  speak() {
    return this;
  }
  static eat() {
    return this;
  }
}

const obj = new Animal();
obj.speak(); // the Animal object
const speak = obj.speak;
speak(); // undefined

Animal.eat(); // class Animal
const eat = Animal.eat;
eat(); // undefined
```

If we rewrite the above using traditional function-based syntax in non–strict mode, then `this` method calls are automatically bound to [globalThis](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md). In strict mode, the value of `this` remains as `undefined`.

```js
function Animal() {}

Animal.prototype.speak = function () {
  return this;
};

Animal.eat = function () {
  return this;
};

const obj = new Animal();
const speak = obj.speak;
speak(); // global object (in non–strict mode)

const eat = Animal.eat;
eat(); // global object (in non-strict mode)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes)

## See also

- [Using classes](Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md) guide
- [`class`](Web-JavaScript-Reference-Statements-class--d25325ef06.md)
- [`class` expression](Web-JavaScript-Reference-Operators-class--61131ef869.md)
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [ES6 In Depth: Classes](https://hacks.mozilla.org/2015/07/es6-in-depth-classes/) on hacks.mozilla.org (2015)
