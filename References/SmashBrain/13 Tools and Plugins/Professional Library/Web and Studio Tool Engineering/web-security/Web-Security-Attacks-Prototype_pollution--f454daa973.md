---
title: MDN — JavaScript prototype pollution
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Prototype_pollution
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c383a1602585a30d47c8146755b4641bca18505704e1fdd6a60ae5ba2272a411
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2054
---

# MDN — JavaScript prototype pollution

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Polyfill](../glossary/Glossary-Polyfill--b2f4f8859d.md) · [Object prototypes](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--c428a368e6.md) · [HTMLIFrameElement: srcdoc property](../web-api/Web-API-HTMLIFrameElement-srcdoc--ee287cc05a.md) · [RequestInit](../web-api/Web-API-RequestInit--7425107633.md) · [SanitizerConfig](../web-api/Web-API-SanitizerConfig--81ae03d6b3.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Prototype_pollution) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/prototype_pollution/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/prototype_pollution/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**Prototype pollution** is a vulnerability where an attacker can add or modify properties on an object's prototype. This means malicious values can unexpectedly appear on objects in your application, often leading to logic errors or additional attacks like [cross-site scripting (XSS)](Web-Security-Attacks-XSS--a8a80c2560.md).

## Prototypes in JavaScript

JavaScript implements [inheritance](https://developer.mozilla.org/en-US/docs/Glossary/inheritance) using _prototypes_. Each object has a reference to a prototype, which is itself an object, and which itself has a prototype, and so on, until we get to the fundamental prototype, which is called `Object.prototype`, whose own prototype is `null`.

If you try to access a property or call a method on an object, and that property or method isn't defined on the object, then the JavaScript runtime looks in the object's prototype for the property or method, and then in the object's prototype's prototype, and so on, until it finds the method or property, or reaches an object whose prototype is `null`.

That's why you can do this:

```js
const mySet = new Set([1, 2, 3]);
// prototype chain:
// mySet -> Set.prototype -> Object.prototype -> null

mySet.size;
// 3
// size is defined on the prototype of `mySet`, which is `Set.prototype`

mySet.propertyIsEnumerable("size");
// false
// propertyIsEnumerable() is defined on the prototype
// of `Set.prototype`, which is `Object.prototype`
```

Unlike many other languages, JavaScript allows you to add inherited properties and methods at runtime by modifying an object's prototypes:

```js example-bad
const mySet = new Set([1, 2, 3]);

// modify the Object prototype at runtime
Object.prototype.extra = "new property from the Object prototype!";

// modify the Set prototype at runtime
Set.prototype.other = "new property from the Set prototype!";

mySet.extra;
// "new property from the Object prototype!"

mySet.other;
// "new property from the Set prototype!"
```

In a prototype pollution attack, the attacker changes a built-in prototype such as `Object.prototype`, causing all derived objects to have an extra property, including objects that the attacker doesn't have direct access to.

> [!NOTE]
> To learn much more about prototypes, see:
>
> - [Object prototypes](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--c428a368e6.md)
> - [Inheritance and the prototype chain](../web-javascript/Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md)
> - [Working with objects](../web-javascript/Web-JavaScript-Guide-Working_with_objects--5b1504f144.md)

## Anatomy of prototype pollution

Prototype pollution involves two phases:

1. **Pollution**: The attacker is able to add or modify properties on an object's prototype.
2. **Exploitation**: Original application code accesses the polluted properties, leading to unexpected behavior.

### Pollution sources

In order to pollute objects, the attacker needs a way to add arbitrary properties to prototype objects. This may happen as a consequence of [XSS](Web-Security-Attacks-XSS--a8a80c2560.md), in which the attacker gains direct access to the page's JavaScript execution environment. However, attackers with this level of access can do damage much more directly, so prototype pollution is usually discussed as a _data-only_ attack, where the attacker constructs a payload that is processed by the application code, leading to pollution.

A key attack vector is the [`__proto__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/proto) property, which allows accessing the prototype object of an arbitrary object. You can also reach the prototype via `yourObject.constructor.prototype`. The key code pattern that is a pollution source is dynamic property modification of the following kind:

```js
obj[key1][key2] = value;
```

In this case, if `obj` is an ordinary object, `key1` is `"__proto__"`, and `key2` is some property name such as `"test"`, then the code adds a property called `test` to `Object.prototype`, which is the prototype of all ordinary objects. Even if the [`"__proto__"` setter is disabled](#node.js_flag_--disable-proto), the `.constructor.prototype` access pattern can still be used to reach the prototype, which is also `Object.prototype` for ordinary objects:

```js
obj[key1][key2][key3] = value;
```

...where `key1` is `"constructor"`, `key2` is `"prototype"`, and `key3` is some property name such as `"test"`.

To put this line into more context, `key1`, `key2`, and `key3` may be attacker-controlled values. For example, imagine an API endpoint that takes a list of user names, and a list of fields to query for each user, and returns an object mapping each user name to their fields:

```js
function getUsers(request) {
  const result = {};
  const userNames = new URL(request.url).searchParams.getAll("names");
  const fields = new URL(request.url).searchParams.getAll("fields");
  for (const name of userNames) {
    const userInfo = database.lookup(name);
    result[name] ??= {};
    for (const field of fields) {
      // Pollution source
      result[name][field] = userInfo[field];
    }
  }
  return result;
}
```

Now, if the attacker calls this API with the URL `https://example.com/api?names=__proto__&fields=age`, the code will add a property called `age` to `Object.prototype`, with the value being whatever the `age` property of the `__proto__` user is. It may be `undefined`, but if the attacker can add a user called `__proto__` to the database (e.g., via a separate API call), they can control the value of the `age` property.

Many libraries that do [custom parsing of the URL query strings](https://github.com/BlackFan/client-side-prototype-pollution) are particularly vulnerable, because they allow specifying deep object structures via the query string, and then use dynamic property modification to build the object, such as `?__proto__[test]=test` or `?__proto__.test=test`. Libraries in general are more vulnerable than application code, because they cannot allowlist valid keys, and they often need to use dynamic property modification to be generic.

Note that in [JSON](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md), the `__proto__` property is just a normal property name, so parsing JSON payloads like `{"__proto__": {"test": "value"}}` just creates an object with a property called `__proto__`, and is not immediately problematic. However, if later in the code, the object is merged into another object via [Object.assign()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-assign--10222435b3.md), [`for...in` loops](../web-javascript/Web-JavaScript-Reference-Statements-for-in--2224c69633.md), etc., then the implicit property assignment operation will trigger the setter. Usually, this does not actually modify `Object.prototype` because there's only one level of dynamic property access, but it does change the prototype of the target object. Note that [spreading](../web-javascript/Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) is not susceptible to this type of attack, because spreading does not trigger setters.

```js
// Just an object with a property called `__proto__`
const options = JSON.parse('{"__proto__": {"test": "value"}}');
const withDefaults = Object.assign({ mode: "cors" }, options);
// In the process of merging `options`, we indirectly executed
// withDefaults.__proto__ = { test: "value" }, causing `withDefaults` to have
// a different prototype
console.log(withDefaults.test); // "value"
```

### Exploitation targets

To see the effect of prototype pollution, we can look at the how the following [fetch()](https://developer.mozilla.org/en-US/docs/Web/API/fetch) call can be changed completely. By default, it is a [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request with no content to send to the server, but because we polluted the `Object.prototype` object with two new default properties, the `fetch()` call is now transformed into a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request and the request body now contains instructions for the server, for example to transfer an arbitrary amount of money to an arbitrary address:

```js
// Attacker indirectly causes the following pollution
Object.prototype.body = "action=transfer&amount=1337&to=1337-1337-1337-1337";
Object.prototype.method = "POST";

fetch("https://example.com", {
  mode: "cors",
});
// Promise {status: "pending", body: "action=transfer&amount=1337&to=1337-1337-1337-1337", method: "POST"}

// Any new object initialization is now modified to contain additional default properties
console.log({}.method); // "POST"
console.log({}.body); // "action=transfer&amount=1337&to=1337-1337-1337-1337"
```

Another dangerous pollution attack target is the [HTMLIframeElement.srcdoc](../web-api/Web-API-HTMLIFrameElement-srcdoc--ee287cc05a.md) property which specifies the content of an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element. By overriding its value, it could potentially be possible to execute arbitrary code.

```js
Object.prototype.srcdoc = "<script>alert(1)<\/script>";
```

Configuration objects, like `fetch()`'s [RequestInit](../web-api/Web-API-RequestInit--7425107633.md) object in the code example above, or the instantiation of `<iframes>`, or configuration of sanitizers ([SanitizerConfig](../web-api/Web-API-SanitizerConfig--81ae03d6b3.md) objects), are some of the most sensitive objects and are often targets of prototype pollution attacks. Data objects can also be polluted:

```js
function accessDashboard(user) {
  if (!user.isAdmin) {
    return new Response("Access denied", { status: 403 });
  }
  // show admin page
}
```

If `Object.prototype.isAdmin` is set to `true`, and the `isAdmin` property is absent for non-admins instead of being set explicitly to `false`, then all users will be treated as admins, leading to a complete bypass of the access control.

## Defenses against prototype pollution

Defenses against prototype pollution go along two lines: avoiding code that may turn into prototype modifications, and avoiding accessing potentially polluted properties. This following section presents some strategies which you can use depending on your situation.

### Validate user input

Always validate user input with validators, such as [ajv](https://ajv.js.org) and [Zod](https://zod.dev/), to ensure that the input data structure contains the appropriate properties with the appropriate types. To mitigate the prototype pollution attack, reject unneeded properties by setting `additionalProperties` to `false` in the schema. Using a schema also allows setting default values for missing properties, which avoids prototype lookups.

You should avoid dynamic property modification (of the form `obj[key] = value`) unless you are able to validate the `key` values. If you are in this situation, you could rule out `__proto__`, `constructor`, `prototype` as keys in your validation.

### Node.js flag `--disable-proto`

If you are in a Node.js environment, you can disable `Object.prototype.__proto__` with the `--disable-proto=MODE` option where `MODE` is either `delete` (the property is removed entirely), or `throw` (accesses to the property throws an exception with the code `ERR_PROTO_ACCESS`). Use `delete Object.prototype.__proto__` in non-Node environments for the same effect.

This doesn't protect you from prototype pollution entirely (because `constructor.prototype` is still available), but it does remove one such entry point.

### Lock down built-in objects

High-sensitivity environments may implement a defense known as _realm lockdown_ which prevents any modifications to built-in objects. One example is the [SES](https://github.com/endojs/endo/tree/master/packages/ses#ses) shim for [Hardened JavaScript](https://hardenedjs.org). This is implemented based on the [Object.freeze()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-freeze--5b056f5db9.md) function, which prevents extensions and makes existing properties non-writable and non-configurable. Freezing an object is the highest integrity level that JavaScript provides. Alternatively, [Object.seal()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-seal--636e355095.md) allows existing properties changed, as long as they are writable, while [Object.preventExtensions()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-preventExtensions--c10b374b91.md) prevents new properties from being added to an object.

```js
Object.freeze(Object.prototype);
const obj = {};
const key1 = "__proto__";
const key2 = "a";
obj[key1][key2] = 1; // fails silently in non-strict mode
obj.a; // undefined
```

However, note that legitimate prototype modifications may happen, usually to provide a [Polyfill](../glossary/Glossary-Polyfill--b2f4f8859d.md) implementation. In [non-strict mode](../web-javascript/Web-JavaScript-Reference-Strict_mode--99e968080d.md), attempts to modify a frozen object fail silently, while in strict mode, they throw a `TypeError`. To allow polyfills, the polyfill code needs to run before the freeze.

Another caveat with [Object.freeze()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-freeze--5b056f5db9.md) is that it doesn't provide a deep freeze by default. If you want true immutability, you need to recursively freeze every property ([example](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-freeze--5b056f5db9.md)). A library like SES is preferable because it does a "walk" over all built-in objects, avoiding forgetting to freeze any object.

### Avoid lookups on the prototype

In code where you access the object's properties, make sure you know that the property exists on the object itself. You can perform an [Object.hasOwn()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md) check when you are accessing or traversing keys on objects.

Instead of:

```js example-bad
if (!user.isAdmin) {
  return new Response("Access denied", { status: 403 });
}
```

Consider:

```js
if (!Object.hasOwn(user, "isAdmin") || !user.isAdmin) {
  return new Response("Access denied", { status: 403 });
}
```

When iterating, the [`for...in`](../web-javascript/Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loop traverses the prototype. If possible, replace such loops with [`for...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) and [Object.keys()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md) to only visit own keys.

```js
// Looks up the prototype
for (const key in payload) {
  doSomething(payload[key]);
}

// Only visits own keys
for (const key of Object.keys(payload)) {
  doSomething(payload[key]);
}
```

In functions, explicitly set default parameters instead of leaving them undefined. This way, the default parameter values can be used instead of a potential lookup on the prototype chain. Instead of this:

```js example-bad
function doDangerousAction(options = {}) {
  if (!options.enableDangerousAction) {
    return;
  }
}
```

Consider this:

```js
function doDangerousAction(options = { enableDangerousAction: false }) {
  if (!options.enableDangerousAction) {
    return;
  }
}
```

### Create JavaScript objects with null prototype

[Null-prototype objects](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) simultaneously avoid prototype pollution (because the `__proto__` and `constructor` properties are not present on the object) and avoid lookups on the prototype. They are created either with the [Object.create(null)](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-create--a1ec9877f8.md) function, or with the `{ __proto__: null }` syntax in object initializers.

> [!NOTE]
> The `{ __proto__: null }` [prototype setter](../web-javascript/Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md) syntax in object initializers is fully secure, unlike the `obj.__proto__` accessor property.

If you need to pass an object as options (for example, because an API like `fetch()` requires you to use an object), create a null-prototype object. Note that creating objects without a prototype is not the default, so whenever instantiating an object, you need to remember to explicitly create a null-prototype object instead of the regular object initializer (`const myObj = {}`).

```js
Object.prototype.method = "POST";

// Still sends a GET request, because the object has no prototype
fetch("https://example.com", {
  __proto__: null,
  mode: "cors",
});
```

If you are creating an object that will be modified later (e.g., via `obj[key] = value`), create it as a null-prototype object:

```js
const result = { __proto__: null };
const key1 = "__proto__";
const key2 = "a";
result[key1] ??= {};
result[key1][key2] = 1; // modifies result, not Object.prototype
```

### Use `Map` and `Set` instead

When JavaScript objects are used as ad-hoc key-value pairs, consider using a [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) or [Set](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) object instead. They also avoid object prototype pollution by avoiding object property modification or lookup. See the `Map` documentation for a [comparison between Maps and Objects](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md). The [Map.prototype.get()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/get) method always only returns entries within the `Map`.

```js
// Assume Object got polluted somehow
Object.prototype.admin = true;

const config = new Map();
config.set("admin", false);

config.admin; // true
config.get("admin"); // false
```

## Defense summary checklist

When creating objects:

- Evaluate if an object is needed or if a [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) or [Set](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) would be the better choice.
- When passing objects to other functions, such as `FetchInit` or `SanitizerConfig`, either ensure that all keys are defined or use [null-prototype objects](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md).
- When creating objects that will be dynamically modified later (e.g., via `obj[key] = value`), also create them as null-prototype objects.

When accepting user input, either via URL query strings, JSON payloads, or function parameters:

- Always validate user input with a schema validator. Reject unrecognized properties and set default values for missing properties.
- Functions that receive objects as parameters should either make sure all expected keys are defined on the object itself (by setting default values), or first check if the key exists on the object itself (e.g., via [Object.hasOwn()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md)) before accessing it.
- Prefer [`for...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) and [Object.keys()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md) over [`for...in`](../web-javascript/Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loops.

For built-in and third party objects:

- Consider freezing built-in and third party objects, for example by using the [SES](https://github.com/endojs/endo/tree/master/packages/ses#ses) shim.

Runtime defenses:

- Use `--disable-proto` in Node.js to disable `Object.prototype.__proto__`.
- Use `delete Object.prototype.__proto__` in non-Node environments.

## See also

- [OWASP: Prototype pollution prevention cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html#other-resources)
- [Client-side prototype pollution](https://github.com/BlackFan/client-side-prototype-pollution)
- [Server-side prototype pollution](https://github.com/KTH-LangSec/server-side-prototype-pollution)
