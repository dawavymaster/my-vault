---
title: MDN — Enumerability and ownership of properties
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Enumerability_and_ownership_of_properties
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2fd7a7cd843ec9c625cc30d6543d5fceb54895682935f455894fbef42deeb926
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 669
---

# MDN — Enumerability and ownership of properties

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Object.assign()](Web-JavaScript-Reference-Global_Objects-Object-assign--10222435b3.md) · [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) · [Object.entries()](Web-JavaScript-Reference-Global_Objects-Object-entries--971fed7cd9.md) · [Object.getOwnPropertyDescriptors()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--0cb95bf89e.md) · [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md) · [Object.hasOwn()](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Enumerability_and_ownership_of_properties) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/enumerability_and_ownership_of_properties/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/enumerability_and_ownership_of_properties/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Every property in JavaScript objects can be classified by three factors:

- Enumerable or non-enumerable;
- String or [symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md);
- Own property or inherited property from the prototype chain.

_Enumerable properties_ are those properties whose internal enumerable flag is set to true, which is the default for properties created via simple assignment or via a property initializer. Properties defined via [`Object.defineProperty`](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) and such are not enumerable by default. Most iteration means (such as [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loops and [`Object.keys`](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)) only visit enumerable keys.

Ownership of properties is determined by whether the property belongs to the object directly and not to its prototype chain.

All properties, enumerable or not, string or symbol, own or inherited, can be accessed with [dot notation or bracket notation](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md). In this section, we will focus on the means provided by JavaScript to visit a group of object properties one-by-one.

## Querying object properties

There are four built-in ways to query a property of an object. They all support both string and symbol keys. The following table summarizes when each method returns `true`.

|                                                                                                             | Enumerable, own | Enumerable, inherited | Non-enumerable, own | Non-enumerable, inherited |
| ----------------------------------------------------------------------------------------------------------- | --------------- | --------------------- | ------------------- | ------------------------- |
| [`propertyIsEnumerable()`](Web-JavaScript-Reference-Global_Objects-Object-propertyIsEnumerab--475793abca.md) | `true ✅`       | `false ❌`            | `false ❌`          | `false ❌`                |
| [`hasOwnProperty()`](Web-JavaScript-Reference-Global_Objects-Object-hasOwnProperty--9e74bb0afe.md)             | `true ✅`       | `false ❌`            | `true ✅`           | `false ❌`                |
| [`Object.hasOwn()`](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md)                      | `true ✅`       | `false ❌`            | `true ✅`           | `false ❌`                |
| [`in`](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md)                                                   | `true ✅`       | `true ✅`             | `true ✅`           | `true ✅`                 |

## Traversing object properties

There are many methods in JavaScript that traverse a group of properties of an object. Sometimes, these properties are returned as an array; sometimes, they are iterated one-by-one in a loop; sometimes, they are used for constructing or mutating another object. The following table summarizes when a property may be visited.

Methods that only visit string properties or only symbol properties will have an extra note. ✅ means a property of this type will be visited; ❌ means it will not.

|                                                                                                                                                                                                                                                                        | Enumerable, own   | Enumerable, inherited | Non-enumerable, own | Non-enumerable, inherited |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- | --------------------- | ------------------- | ------------------------- |
| [`Object.keys`](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)<br />[`Object.values`](Web-JavaScript-Reference-Global_Objects-Object-values--14d5c0b886.md)<br />[`Object.entries`](Web-JavaScript-Reference-Global_Objects-Object-entries--971fed7cd9.md) | ✅<br />(strings) | ❌                    | ❌                  | ❌                        |
| [`Object.getOwnPropertyNames`](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md)                                                                                                                                                         | ✅<br />(strings) | ❌                    | ✅<br />(strings)   | ❌                        |
| [`Object.getOwnPropertySymbols`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getOwnPropertySymbols)                                                                                                                                                     | ✅<br />(symbols) | ❌                    | ✅<br />(symbols)   | ❌                        |
| [`Object.getOwnPropertyDescriptors`](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--0cb95bf89e.md)                                                                                                                                             | ✅                | ❌                    | ✅                  | ❌                        |
| [`Reflect.ownKeys`](Web-JavaScript-Reference-Global_Objects-Reflect-ownKeys--bb665632a9.md)                                                                                                                                                                               | ✅                | ❌                    | ✅                  | ❌                        |
| [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md)                                                                                                                                                                                                 | ✅<br />(strings) | ✅<br />(strings)     | ❌                  | ❌                        |
| [`Object.assign`](Web-JavaScript-Reference-Global_Objects-Object-assign--10222435b3.md)<br />(After the first parameter)                                                                                                                                                  | ✅                | ❌                    | ❌                  | ❌                        |
| [Object spread](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md)                                                                                                                                                                                          | ✅                | ❌                    | ❌                  | ❌                        |

## Obtaining properties by enumerability/ownership

Note that this is not the most efficient algorithm for all cases, but useful for a quick demonstration.

- Detection can occur by `SimplePropertyRetriever.theGetMethodYouWant(obj).includes(prop)`
- Iteration can occur by `SimplePropertyRetriever.theGetMethodYouWant(obj).forEach((value, prop) => {});` (or use `filter()`, `map()`, etc.)

```js
const SimplePropertyRetriever = {
  getOwnEnumProps(obj) {
    return this._getPropertyNames(obj, true, false, this._enumerable);
    // Or could use for...in filtered with Object.hasOwn or just this: return Object.keys(obj);
  },
  getOwnNonEnumProps(obj) {
    return this._getPropertyNames(obj, true, false, this._notEnumerable);
  },
  getOwnProps(obj) {
    return this._getPropertyNames(
      obj,
      true,
      false,
      this._enumerableAndNotEnumerable,
    );
    // Or just use: return Object.getOwnPropertyNames(obj);
  },
  getPrototypeEnumProps(obj) {
    return this._getPropertyNames(obj, false, true, this._enumerable);
  },
  getPrototypeNonEnumProps(obj) {
    return this._getPropertyNames(obj, false, true, this._notEnumerable);
  },
  getPrototypeProps(obj) {
    return this._getPropertyNames(
      obj,
      false,
      true,
      this._enumerableAndNotEnumerable,
    );
  },
  getOwnAndPrototypeEnumProps(obj) {
    return this._getPropertyNames(obj, true, true, this._enumerable);
    // Or could use unfiltered for...in
  },
  getOwnAndPrototypeNonEnumProps(obj) {
    return this._getPropertyNames(obj, true, true, this._notEnumerable);
  },
  getOwnAndPrototypeEnumAndNonEnumProps(obj) {
    return this._getPropertyNames(
      obj,
      true,
      true,
      this._enumerableAndNotEnumerable,
    );
  },
  // Private static property checker callbacks
  _enumerable(obj, prop) {
    return Object.prototype.propertyIsEnumerable.call(obj, prop);
  },
  _notEnumerable(obj, prop) {
    return !Object.prototype.propertyIsEnumerable.call(obj, prop);
  },
  _enumerableAndNotEnumerable(obj, prop) {
    return true;
  },
  // Inspired by http://stackoverflow.com/a/8024294/271577
  _getPropertyNames(obj, iterateSelf, iteratePrototype, shouldInclude) {
    const props = [];
    do {
      if (iterateSelf) {
        Object.getOwnPropertyNames(obj).forEach((prop) => {
          if (props.indexOf(prop) === -1 && shouldInclude(obj, prop)) {
            props.push(prop);
          }
        });
      }
      if (!iteratePrototype) {
        break;
      }
      iterateSelf = true;
      obj = Object.getPrototypeOf(obj);
    } while (obj);
    return props;
  },
};
```

## See also

- [`in`](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md)
- [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md)
- [`Object.prototype.hasOwnProperty()`](Web-JavaScript-Reference-Global_Objects-Object-hasOwnProperty--9e74bb0afe.md)
- [`Object.prototype.propertyIsEnumerable()`](Web-JavaScript-Reference-Global_Objects-Object-propertyIsEnumerab--475793abca.md)
- [`Object.getOwnPropertyNames()`](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md)
- [`Object.getOwnPropertySymbols()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getOwnPropertySymbols)
- [`Object.keys()`](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)
- [`Object.getOwnPropertyDescriptors()`](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--0cb95bf89e.md)
- [`Object.hasOwn()`](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md)
- [`Reflect.ownKeys()`](Web-JavaScript-Reference-Global_Objects-Reflect-ownKeys--bb665632a9.md)
