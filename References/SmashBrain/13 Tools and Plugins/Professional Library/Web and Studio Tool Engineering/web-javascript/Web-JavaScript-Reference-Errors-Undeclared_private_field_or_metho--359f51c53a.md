---
title: 'MDN — SyntaxError: reference to undeclared private field or method #x'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Undeclared_private_field_or_method
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1bd8af4bd4b60fe77f167875abe6f3b2c1cc726098c0351e8e2ad91d9c7b191e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 219
---

# MDN — SyntaxError: reference to undeclared private field or method #x

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [TypeError: can't access/set private field or method: object is not the right class](Web-JavaScript-Reference-Errors-Get_set_missing_private--6e45183251.md) · [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Undeclared_private_field_or_method) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/undeclared_private_field_or_method/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/undeclared_private_field_or_method/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "reference to undeclared private field or method #x" occurs when a [private name](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) is used, but this private name is not declared in the class scope.

## Message

```plain
SyntaxError: Private field '#x' must be declared in an enclosing class (V8-based)
SyntaxError: reference to undeclared private field or method #x (Firefox)
SyntaxError: Cannot reference undeclared private names: "#x" (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

Unlike normal string or symbol properties, which return `undefined` if the property does not exist, private names are very strict and can only be legally accessed if they actually exist. Accessing an undeclared private name will result in a syntax error, while accessing a private name that is declared but doesn't exist on the object will result in a [type error](Web-JavaScript-Reference-Errors-Get_set_missing_private--6e45183251.md).

## Examples

### Undeclared private field

You cannot access a private field that is not declared in the class scope.

```js example-bad
class MyClass {
  doSomething() {
    console.log(this.#x);
  }
}
```

The same error occurs if you use the [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) operator to perform a check on an undeclared private field.

```js example-bad
class MyClass {
  doSomething() {
    console.log(#x in this);
  }
}
```

These code are probably mistakes because it's impossible for `#x` to exist on `this` if it's not declared in the class scope. Note that you cannot dynamically _add_ private elements to unrelated objects. You should either remove this code or declare the private field in the class scope.

```js example-good
class MyClass {
  #x = 0;
  doSomething() {
    console.log(this.#x);
  }
}
```

## See also

- [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md)
- [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md)
