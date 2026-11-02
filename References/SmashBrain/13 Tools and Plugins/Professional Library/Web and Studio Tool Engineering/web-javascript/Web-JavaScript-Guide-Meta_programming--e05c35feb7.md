---
title: MDN — Meta programming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Meta_programming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 589572e9316907625d262733899ddf3fbf2c618a6f2184f260cc8cd2dac471a3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 700
---

# MDN — Meta programming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Invariant](../glossary/Glossary-Invariant--2ce3b73a04.md) · [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) · [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) · [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md) · [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md) · [Object.keys()](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Meta_programming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/meta_programming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/meta_programming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) and [Reflect](Web-JavaScript-Reference-Global_Objects-Reflect--33e42c25f6.md) objects allow you to intercept and define custom behavior for fundamental language operations (e.g., property lookup, assignment, enumeration, function invocation, etc.). With the help of these two objects you are able to program at the meta level of JavaScript.

## Proxies

[Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) objects allow you to intercept certain operations and to implement custom behaviors.

For example, getting a property on an object:

```js
const handler = {
  get(target, name) {
    return name in target ? target[name] : 42;
  },
};

const p = new Proxy({}, handler);
p.a = 1;
console.log(p.a, p.b); // 1, 42
```

The `Proxy` object defines a `target` (an empty object here) and a `handler` object, in which a `get` _trap_ is implemented. Here, an object that is proxied will not return `undefined` when getting undefined properties, but will instead return the number `42`.

Additional examples are available on the [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) reference page.

### Terminology

The following terms are used when talking about the functionality of proxies.

- [handler](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md)
  - : Placeholder object which contains traps.
- traps
  - : The methods that provide property access. (This is analogous to the concept of _traps_ in operating systems.)
- target
  - : Object which the proxy virtualizes. It is often used as storage backend for the proxy. Invariants (semantics that remain unchanged) regarding object non-extensibility or non-configurable properties are verified against the target.
- [invariants](../glossary/Glossary-Invariant--2ce3b73a04.md)
  - : Semantics that remain unchanged when implementing custom operations are called _invariants_. If you violate the invariants of a handler, a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) will be thrown.

## Handlers and traps

The following table summarizes the available traps available to `Proxy` objects. See the [reference pages](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) for detailed explanations and examples.

<table class="standard-table">
  <thead>
    <tr>
      <th>Handler / trap</th>
      <th>Interceptions</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        [handler.getPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-getPrototypeO--3e0d1f5ff0.md)
      </td>
      <td>
        [Object.getPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf)<br />[Reflect.getPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-getPrototypeOf--0617667422.md)<br />[__proto__](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/proto)<br />[Object.prototype.isPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/isPrototypeOf)<br />[instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)
      </td>
    </tr>
    <tr>
      <td>
        [handler.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-setPrototypeO--7be0450444.md)
      </td>
      <td>
        [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md)<br />[Reflect.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-setPrototypeOf--cd16579884.md)
      </td>
    </tr>
    <tr>
      <td>
        [handler.isExtensible()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-isExtensible--843406fb38.md)
      </td>
      <td>
        [Object.isExtensible()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isExtensible)<br />[Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md)
      </td>
    </tr>
    <tr>
      <td>
        [handler.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-preventExtens--22616b4df1.md)
      </td>
      <td>
        [Object.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Object-preventExtensions--c10b374b91.md)<br />[Reflect.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Reflect-preventExtensions--4cced3fcee.md)
      </td>
    </tr>
    <tr>
      <td>
        [handler.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-getOwnPropert--b78783c2eb.md)
      </td>
      <td>
        [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md)<br />[Reflect.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Reflect-getOwnPropertyDes--b8be3ae4ec.md)
      </td>
    </tr>
    <tr>
      <td>
        [handler.defineProperty()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-definePropert--c967505f01.md)
      </td>
      <td>
        [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md)<br />[Reflect.defineProperty()](Web-JavaScript-Reference-Global_Objects-Reflect-defineProperty--9172fc39b9.md)
      </td>
    </tr>
    <tr>
      <td>
        [handler.has()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-has--252da38d2c.md)
      </td>
      <td>
        <dl>
          <dt>Property query</dt>
          <dd><code>foo in proxy</code></dd>
          <dt>Inherited property query</dt>
          <dd>
            <code>foo in Object.create(<var>proxy</var>)</code
            ><br />[Reflect.has()](Web-JavaScript-Reference-Global_Objects-Reflect-has--bd77de817c.md)
          </dd>
        </dl>
      </td>
    </tr>
    <tr>
      <td>
        [handler.get()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-get--73ff0f3182.md)
      </td>
      <td>
        <dl>
          <dt>Property access</dt>
          <dd>
            <code><var>proxy</var>[foo]</code><br /><code
              ><var>proxy</var>.bar</code
            >
          </dd>
          <dt>Inherited property access</dt>
          <dd>
            <!-- markdownlint-disable MD011 -->
            <code>Object.create(<var>proxy</var>)[foo]</code
            ><br />[Reflect.get()](Web-JavaScript-Reference-Global_Objects-Reflect-get--ab01aea126.md)
          </dd>
        </dl>
      </td>
    </tr>
    <tr>
      <td>
        [handler.set()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-set--56d7ce9712.md)
      </td>
      <td>
        <dl>
          <dt>Property assignment</dt>
          <dd>
            <code><var>proxy</var>[foo] = bar</code><br /><code
              ><var>proxy</var>.foo = bar</code
            >
          </dd>
          <dt>Inherited property assignment</dt>
          <dd>
            <code>Object.create(<var>proxy</var>)[foo] = bar</code
            ><br />[Reflect.set()](Web-JavaScript-Reference-Global_Objects-Reflect-set--3951e1bf42.md)
          </dd>
            <!-- markdownlint-enable MD011 -->
        </dl>
      </td>
    </tr>
    <tr>
      <td>
        [handler.deleteProperty()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-deletePropert--b3ef955fee.md)
      </td>
      <td>
        <dl>
          <dt>Property deletion</dt>
          <dd>
            <code>delete <var>proxy</var>[foo]</code><br /><code
              >delete <var>proxy</var>.foo</code
            ><br />[Reflect.deleteProperty()](Web-JavaScript-Reference-Global_Objects-Reflect-deleteProperty--5783646fb5.md)
          </dd>
        </dl>
      </td>
    </tr>
    <tr>
      <td>
        [handler.ownKeys()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-ownKeys--2a1e7d783d.md)
      </td>
      <td>
        [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md)<br />[Object.getOwnPropertySymbols()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getOwnPropertySymbols)<br />[Object.keys()](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)<br />[Reflect.ownKeys()](Web-JavaScript-Reference-Global_Objects-Reflect-ownKeys--bb665632a9.md)
      </td>
    </tr>
    <tr>
      <td>
        [handler.apply()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-apply--b5b9f184f8.md)
      </td>
      <td>
        <code>proxy(..args)</code
        ><br />[Function.prototype.apply()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/apply) and
        [Function.prototype.call()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/call)<br />[Reflect.apply()](Web-JavaScript-Reference-Global_Objects-Reflect-apply--33145f3a9f.md)
      </td>
    </tr>
    <tr>
      <td>
        [handler.construct()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-construct--9a16ba5f7d.md)
      </td>
      <td>
        <code>new proxy(...args)</code
        ><br />[Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md)
      </td>
    </tr>
  </tbody>
</table>

## Revocable `Proxy`

The [Proxy.revocable()](Web-JavaScript-Reference-Global_Objects-Proxy-revocable--03b45340a5.md) method is used to create a revocable `Proxy` object. This means that the proxy can be revoked via the function `revoke` and switches the proxy off.

Afterwards, any operation on the proxy leads to a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

```js
const revocable = Proxy.revocable(
  {},
  {
    get(target, name) {
      return `[[${name}]]`;
    },
  },
);
const proxy = revocable.proxy;
console.log(proxy.foo); // "[[foo]]"

revocable.revoke();

console.log(proxy.foo); // TypeError: Cannot perform 'get' on a proxy that has been revoked
proxy.foo = 1; // TypeError: Cannot perform 'set' on a proxy that has been revoked
delete proxy.foo; // TypeError: Cannot perform 'deleteProperty' on a proxy that has been revoked
console.log(typeof proxy); // "object", typeof doesn't trigger any trap
```

## Reflection

[Reflect](Web-JavaScript-Reference-Global_Objects-Reflect--33e42c25f6.md) is a built-in object that provides methods for interceptable JavaScript operations. The methods are the same as those of the [proxy handler's](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md).

`Reflect` is not a function object.

`Reflect` helps with forwarding default operations from the handler to the `target`.

With [Reflect.has()](Web-JavaScript-Reference-Global_Objects-Reflect-has--bd77de817c.md) for example, you get the [`in` operator](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) as a function:

```js
Reflect.has(Object, "assign"); // true
```

### A better apply() function

Before `Reflect`, you typically use the [Function.prototype.apply()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/apply) method to call a function with a given `this` value and `arguments` provided as an array (or an [array-like object](Web-JavaScript-Guide-Indexed_collections--2895461269.md)).

```js
Function.prototype.apply.call(Math.floor, undefined, [1.75]);
```

With [Reflect.apply](Web-JavaScript-Reference-Global_Objects-Reflect-apply--33145f3a9f.md) this becomes less verbose and easier to understand:

```js
Reflect.apply(Math.floor, undefined, [1.75]);
// 1

Reflect.apply(String.fromCharCode, undefined, [104, 101, 108, 108, 111]);
// "hello"

Reflect.apply(RegExp.prototype.exec, /ab/, ["confabulation"]).index;
// 4

Reflect.apply("".charAt, "ponies", [3]);
// "i"
```

### Checking if property definition has been successful

With [Object.defineProperty](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md), which returns an object if successful, or throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) otherwise, you would use a [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch) block to catch any error that occurred while defining a property. Because [Reflect.defineProperty()](Web-JavaScript-Reference-Global_Objects-Reflect-defineProperty--9172fc39b9.md) returns a Boolean success status, you can just use an [if...else](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/if///else) block here:

```js
if (Reflect.defineProperty(target, property, attributes)) {
  // success
} else {
  // failure
}
```
