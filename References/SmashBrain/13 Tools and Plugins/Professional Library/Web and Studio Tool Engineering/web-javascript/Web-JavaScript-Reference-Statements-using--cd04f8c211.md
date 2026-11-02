---
title: MDN — using
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/using
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e2366f9bbb94d303bcb5a836708cedb507a4b3a90a116f95319c893b84d5624a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1278
---

# MDN — using

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Closures](Web-JavaScript-Guide-Closures--8690251b62.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md) · [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) · [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md) · [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/using) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/using/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/using/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.using`

## Reference text

The **`using`** declaration declares block-scoped local variables that are _synchronously disposed_. Like [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md), variables declared with `using` must be initialized and cannot be reassigned. The variable's value must be either `null`, `undefined`, or an object with a [`[Symbol.dispose]()`](Web-JavaScript-Reference-Global_Objects-Symbol-dispose--64650b04b0.md) method. When the variable goes out of scope, the `[Symbol.dispose]()` method of the object is called, to ensure that resources are freed.

## Syntax

```js-nolint
using name1 = value1;
using name1 = value1, name2 = value2;
using name1 = value1, name2 = value2, /* …, */ nameN = valueN;
```

- `nameN`
  - : The name of the variable to declare. Each must be a legal JavaScript [identifier](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) and _not_ a [destructuring binding pattern](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md).
- `valueN`
  - : Initial value of the variable. It can be any legal expression but its value must be either `null`, `undefined`, or an object with a `[Symbol.dispose]()` method.

## Description

This declaration can be used:

- Inside a [block](Web-JavaScript-Reference-Statements-block--f69bd40e47.md)
- Inside any [function body](Web-JavaScript-Reference-Statements-function--10e92f578e.md) or [class static initialization block](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md)
- At the top level of a [module](Web-JavaScript-Guide-Modules--92a75f8890.md)
- In the initializer of a [`for`](Web-JavaScript-Reference-Statements-for--16c4536db3.md), [`for...of`](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md), or [`for await...of`](Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md) loop

Most notably, it cannot be used:

- At the top level of a script, because script scopes are persistent.
- At the top level of a [`switch`](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md) statement.
- In the initializer of a [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loop. Because the loop variable can only be a string or symbol, this doesn't make sense.

A `using` declares a disposable resource that's tied to the lifetime of the variable's scope (block, function, module, etc.). When the scope exits, the resource is disposed of synchronously. The variable is allowed to have value `null` or `undefined`, so the resource can be optionally present.

When the variable is first declared and its value is non-nullish, a _disposer_ is retrieved from the object. If the `[Symbol.dispose]` property doesn't contain a function, a `TypeError` is thrown. This disposer is saved to the scope.

When the variable goes out of scope, the disposer is called. If the scope contains multiple `using` or [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md) declarations, all disposers are run in the reverse order of declaration, regardless of the type of declaration. All disposers are guaranteed to run (much like the `finally` block in [try...catch...finally](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch)). All errors thrown during disposal, including the initial error that caused the scope exit (if applicable), are all aggregated inside one [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md), with each earlier exception as the `suppressed` property and the later exception as the `error` property. This `SuppressedError` is thrown after disposal is complete.

`using` ties resource management to lexical scopes, which is both convenient and sometimes confusing. There are many ways to preserve the variable's value when the variable itself is out of scope, so you may hold a reference to an already-disposed resource. See below for some examples where it may not behave how you expect. If you want to hand-manage resource disposal, while maintaining the same error handling guarantees, you can use [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md) instead.

## Examples

In the following examples, we assume a simple `Resource` class that has a `getValue` method and a `[Symbol.dispose]()` method:

```js
class Resource {
  value = Math.random();
  #isDisposed = false;

  getValue() {
    if (this.#isDisposed) {
      throw new Error("Resource is disposed");
    }
    return this.value;
  }

  [Symbol.dispose]() {
    this.#isDisposed = true;
    console.log("Resource disposed");
  }
}
```

### `using` in a block

The resource declared with `using` is disposed when exiting the block.

```js
{
  using resource = new Resource();
  console.log(resource.getValue());
  // resource disposed here
}
```

### `using` in a function

You can use `using` in a function body. In this case, the resource is disposed when the function finishes executing, immediately before the function returns.

```js
function example() {
  using resource = new Resource();
  return resource.getValue();
}
```

Here, `resource[Symbol.dispose]()` will be called after `getValue()`, before the `return` statement executes.

The resource may outlive the declaration, in case it's captured by a [closure](Web-JavaScript-Guide-Closures--8690251b62.md):

```js
function example() {
  using resource = new Resource();
  return () => resource.getValue();
}
```

In this case, if you call `example()()`, you will always execute `getValue` on a resource that's already disposed, because the resource was disposed when `example` returns. In case you want to dispose the resource immediately after the callback has been called once, consider this pattern:

```js
function example() {
  const resource = new Resource();
  return () => {
    using resource2 = resource;
    return resource2.getValue();
  };
}
```

Here, we _alias_ a `const`-declared resource to a `using`-declared resource, so that the resource is only disposed after the callback is called; note that if it is never called then the resource will never be cleaned up.

### `using` in a module

You can use `using` at the top level of a module. In this case, the resource is disposed when the module finishes executing.

```js
using resource = new Resource();
export const value = resource.getValue();
// resource disposed here
```

`export using` is invalid syntax, but you can `export` a variable declared elsewhere using `using`:

```js
using resource = new Resource();
export { resource };
```

This is still discouraged, because the importer will always receive a disposed resource. Similar to the closure problem, this causes the value of resource to live longer than the variable.

### `using` with `for...of`

You can use `using` in the initializer of a `for...of` loop. In this case, the resource is disposed on every loop iteration.

```js
const resources = [new Resource(), new Resource(), new Resource()];
for (using resource of resources) {
  console.log(resource.getValue());
  // resource disposed here
}
```

### Multiple `using`

The following are two equivalent ways to declare multiple disposable resources:

```js
using resource1 = new Resource(),
  resource2 = new Resource();

// OR

using resource1 = new Resource();
using resource2 = new Resource();
```

In both cases, when the scope exits, `resource2` is disposed before `resource1`. This is because `resource2` may have a dependency on `resource1`, so it's disposed first to ensure that `resource1` is still available when `resource2` is disposed.

### Optional `using`

`using` allows the variable to have a value of `null` or `undefined`, so the resource can be optionally present. This means that, for example, if you are checking the availability of a resource of some kind:

```js
function acquireResource() {
  // Imagine some real-world relevant condition here,
  // such as whether there's space to allocate for this resource
  if (Math.random() < 0.5) {
    return null;
  }
  return new Resource();
}
```

You don't have to do this:

```js example-bad
const maybeResource = acquireResource();

if (maybeResource) {
  using resource = maybeResource;
  console.log(resource.getValue());
} else {
  console.log(undefined);
}
```

And can instead do this:

```js example-good
using resource = acquireResource();
console.log(resource?.getValue());
```

### `using` declaration without using the variable

You can achieve automatic resource disposing using `using`, without even using the variable. This is very useful for setting up a context within a block, such as creating a lock:

```js
{
  using _ = new Lock();
  // Perform concurrent operations here
  // Lock disposed (released) here
}
```

Note that `_` is a normal identifier, but it's a convention to use it as a "throwaway" variable. To create multiple unused variables, you need to use distinct names, for example by using a variable name prefixed with `_`.

### Initialization and temporal dead zones

`using` variables are subject to the same [temporal dead zone](Web-JavaScript-Reference-Statements-let--3f91581b25.md) restriction as `let` and `const` variables. This means that you can't access the variable before the initialization—the valid lifetime of the resource is strictly from its initialization to the end of its scope. This is enables [RAII](https://en.wikipedia.org/wiki/Resource_acquisition_is_initialization)-style resource management.

```js
let useResource;
{
  useResource = () => resource.getValue();
  useResource(); // Error: Cannot access 'resource' before initialization
  using resource = new Resource();
  useResource(); // Valid
}
useResource(); // Error: Resource is disposed
```

### Error handling

The `using` declaration is the most useful for managing resource disposal in the presence of errors. If you are not careful, some resources may leak because the error prevents code afterwards from executing.

```js
function handleResource(resource) {
  if (resource.getValue() > 0.5) {
    throw new Error("Resource value too high");
  }
}

try {
  using resource = new Resource();
  handleResource(resource);
} catch (e) {
  console.error(e);
}
```

This will successfully catch the error thrown by `handleResource` and log it, and no matter if `handleResource` throws an error or not, the resource is disposed before exiting the `try` block.

Here, if you don't use `using`, you may do something like:

```js example-bad
try {
  const resource = new Resource();
  handleResource(resource);
  resource[Symbol.dispose]();
} catch (e) {
  console.error(e);
}
```

But, if `handleResource()` throws an error, then control never reaches `resource[Symbol.dispose]()`, and the resource is leaked. Furthermore, if you have two resources, then errors thrown in earlier disposals may prevent later disposals from running, leading to more leaks.

Consider a more complicated case where the disposer itself throws an error:

```js
class CantDisposeMe {
  #name;
  constructor(name) {
    this.#name = name;
  }
  [Symbol.dispose]() {
    throw new Error(`Can't dispose ${this.#name}`);
  }
}

let error;

try {
  using resource1 = new CantDisposeMe("resource1");
  using resource2 = new CantDisposeMe("resource2");
  throw new Error("Error in main block");
} catch (e) {
  error = e;
}
```

You can inspect the error thrown in your browser's console. It has the following structure:

```plain
SuppressedError: An error was suppressed during disposal
  suppressed: SuppressedError: An error was suppressed during disposal
    suppressed: Error: Can't dispose resource1
    error: Error: Error in main block
  error: Error: Can't dispose resource2
```

As you can see, `error` contains all the errors that were thrown during disposal, as a [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md). Each additional error is added as the `error` property, and the original error is added as the `suppressed` property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/using)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/using)

## See also

- [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md)
- [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
- [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md)
- [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md)
- [Symbol.dispose](Web-JavaScript-Reference-Global_Objects-Symbol-dispose--64650b04b0.md)
- [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md)
