---
title: MDN — static
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 831455fb46d06337930f7a7867595f785c6c4f3516035e50aef4a67c4910a6a6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 770
---

# MDN — static

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using classes](Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md) · [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [Public class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md) · [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) · [Method definitions](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/classes/static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/classes/static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.classes.static`

## Reference text

The **`static`** keyword defines a [static method or field](Web-JavaScript-Reference-Classes--c65d330ac0.md) for a class, or a [static initialization block](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) (see the link for more information about this usage). Static properties cannot be directly accessed on instances of the class. Instead, they're accessed on the class itself.

Static methods are often utility functions, such as functions to create or clone objects, whereas static properties are useful for caches, fixed-configuration, or any other data you don't need to be replicated across instances.

> [!NOTE]
> In the context of classes, MDN Web Docs content uses the terms properties and [fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md) interchangeably.

[MDN InteractiveExample — JavaScript Demo: Class static](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/static)

```js interactive-example
class ClassWithStaticMethod {
  static staticProperty = "someValue";
  static staticMethod() {
    return "static method has been called.";
  }
  static {
    console.log("Class static initialization block called");
  }
}

console.log(ClassWithStaticMethod.staticProperty);
// Expected output: "someValue"
console.log(ClassWithStaticMethod.staticMethod());
// Expected output: "static method has been called."
```

## Syntax

```js-nolint
class ClassWithStatic {
  static staticField;
  static staticFieldWithInitializer = value;
  static staticMethod() {
    // …
  }
}
```

There are some additional syntax restrictions:

- The name of a static property (field or method) cannot be `prototype`.
- The name of a class field (static or instance) cannot be `constructor`.

## Description

This page introduces public static properties of classes, which include static methods, static accessors, and static fields.

- For private static features, see [private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md).
- For instance features, see [methods definitions](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md), [getter](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md), [setter](Web-JavaScript-Reference-Functions-set--6ec7912b06.md), and [public class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md).

Public static features are declared using the `static` keyword. They are added to the class constructor at the time of [class evaluation](Web-JavaScript-Reference-Classes--c65d330ac0.md) using the [`[[DefineOwnProperty]]`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-definePropert--c967505f01.md) semantic (which is essentially [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md)). They are accessed again from the class constructor.

Static methods are often utility functions, such as functions to create or clone instances. Public static fields are useful when you want a field to exist only once per class, not on every class instance you create. This is useful for caches, fixed-configuration, or any other data you don't need to be replicated across instances.

Static field names can be [computed](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md). The `this` value in the computed expression is the `this` surrounding the class definition, and referring to the class's name is a [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError) because the class is not initialized yet. [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md) and [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md) work as expected in this expression.

Static fields can have an initializer. Static fields without initializers are initialized to `undefined`. Public static fields are not reinitialized on subclasses, but can be accessed via the prototype chain.

```js
class ClassWithStaticField {
  static staticField;
  static staticFieldWithInitializer = "static field";
}

class SubclassWithStaticField extends ClassWithStaticField {
  static subStaticField = "subclass field";
}

console.log(Object.hasOwn(ClassWithStaticField, "staticField")); // true
console.log(ClassWithStaticField.staticField); // undefined
console.log(ClassWithStaticField.staticFieldWithInitializer); // "static field"
console.log(SubclassWithStaticField.staticFieldWithInitializer); // "static field"
console.log(SubclassWithStaticField.subStaticField); // "subclass field"
```

In the field initializer, [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md) refers to the current class (which you can also access through its name), and [`super`](Web-JavaScript-Reference-Operators-super--6affcd72ae.md) refers to the base class constructor.

```js
class ClassWithStaticField {
  static baseStaticField = "base static field";
  static anotherBaseStaticField = this.baseStaticField;

  static baseStaticMethod() {
    return "base static method output";
  }
}

class SubClassWithStaticField extends ClassWithStaticField {
  static subStaticField = super.baseStaticMethod();
}

console.log(ClassWithStaticField.anotherBaseStaticField); // "base static field"
console.log(SubClassWithStaticField.subStaticField); // "base static method output"
```

The expression is evaluated synchronously. You cannot use [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md) or [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md) in the initializer expression. (Think of the initializer expression as being implicitly wrapped in a function.)

Static field initializers and [static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) are evaluated one-by-one. Field initializers can refer to field values above it, but not below it. All static methods are added beforehand and can be accessed, although calling them may not behave as expected if they refer to fields below the one being initialized.

> [!NOTE]
> This is more important with [private static fields](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md), because accessing a non-initialized private field throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), even if the private field is declared below. (If the private field is not declared, it would be an early [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError).)

## Examples

### Using static members in classes

The following example demonstrates several things:

1. How a static member (method or property) is defined on a class.
2. That a class with a static member can be sub-classed.
3. How a static member can and cannot be called.

```js
class Triple {
  static customName = "Tripler";
  static description = "I triple any number you provide";
  static calculate(n = 1) {
    return n * 3;
  }
}

class SquaredTriple extends Triple {
  static longDescription;
  static description = "I square the triple of any number you provide";
  static calculate(n) {
    return super.calculate(n) * super.calculate(n);
  }
}

console.log(Triple.description); // 'I triple any number you provide'
console.log(Triple.calculate()); // 3
console.log(Triple.calculate(6)); // 18

const tp = new Triple();

console.log(SquaredTriple.calculate(3)); // 81 (not affected by parent's instantiation)
console.log(SquaredTriple.description); // 'I square the triple of any number you provide'
console.log(SquaredTriple.longDescription); // undefined
console.log(SquaredTriple.customName); // 'Tripler'

// This throws because calculate() is a static member, not an instance member.
console.log(tp.calculate()); // 'tp.calculate is not a function'
```

### Calling static members from another static method

In order to call a static method or property within another static method of the same class, you can use the [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md) keyword.

```js
class StaticMethodCall {
  static staticProperty = "static property";
  static staticMethod() {
    return `Static method and ${this.staticProperty} has been called`;
  }
  static anotherStaticMethod() {
    return `${this.staticMethod()} from another static method`;
  }
}
StaticMethodCall.staticMethod();
// 'Static method and static property has been called'

StaticMethodCall.anotherStaticMethod();
// 'Static method and static property has been called from another static method'
```

### Calling static members from a class constructor and other methods

Static members are not directly accessible using the [this](Web-JavaScript-Reference-Operators-this--623ce96d45.md) keyword from
non-static methods. You need to call them using the class name:
`CLASSNAME.STATIC_METHOD_NAME()` /
`CLASSNAME.STATIC_PROPERTY_NAME` or by calling the method as a property of
the `constructor`: `this.constructor.STATIC_METHOD_NAME()` /
`this.constructor.STATIC_PROPERTY_NAME`

```js
class StaticMethodCall {
  constructor() {
    console.log(StaticMethodCall.staticProperty); // 'static property'
    console.log(this.constructor.staticProperty); // 'static property'
    console.log(StaticMethodCall.staticMethod()); // 'static method has been called.'
    console.log(this.constructor.staticMethod()); // 'static method has been called.'
  }

  static staticProperty = "static property";
  static staticMethod() {
    return "static method has been called.";
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/static)

## See also

- [Using classes](Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md) guide
- [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md)
- [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md)
- [class](Web-JavaScript-Reference-Statements-class--d25325ef06.md)
