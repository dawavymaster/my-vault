---
title: MDN — Deep equality
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Deep_equality
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 28362dbef219a0495f8eff2693a1ccbefc4f5a31e882cb37f74063e07495d6b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 349
---

# MDN — Deep equality

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Equality comparisons and sameness](../web-javascript/Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Deep_equality) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/deep_equality/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/deep_equality/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Deep equality** is a comparison of compound values, such as objects or arrays, that compares their contents recursively. Two separate objects can be deeply equal even though they are not the same object. In contrast, an identity comparison asks whether two references refer to one object.

Deep equality implementations usually compare two objects recursively like so:

1. The two objects have the same type. The prototype objects may or may not be compared deeply (and usually they are not), but for example an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) should never be deeply equal to a plain object.
2. For each own property of one object, a property with the same key exists on the other object, with deeply equal values. If the values are primitives, they are equal by value.
3. Any data that's not exposed as properties, such as [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), is deeply compared, provided that the implementation recognizes the object type and knows how to retrieve the data.
4. Usually there's some support for circular references.

Note that because JavaScript has no built-in mechanism that performs a deep equality, library implementations often diverge on technical details, such as:

- Whether the comparison is property-order-sensitive
- Which primitive equality rule they use, including how they handle `NaN` and signed zero
- Whether non-enumerable or symbol properties are compared
- Whether property descriptors are compared
- If accessor properties are compared as accessors, or they trigger getters and compare the return values
- Whether prototype chains are compared by identity
- What data structures support retrieving non-property data

For example, Node.js provides [`assert.deepEqual()`](https://nodejs.org/api/assert.html#assertdeepequalactual-expected-message) and [`assert.deepStrictEqual()`](https://nodejs.org/api/assert.html#assertdeepstrictequalactual-expected-message), whose comparison rules differ. Check a utility's documented rules before relying on it for your data.

A [deep copy](https://developer.mozilla.org/en-US/docs/Glossary/deep%20copy) aims to reproduce an object's data without sharing mutable nested objects; whether a copy compares equal depends on the copying and comparison rules.

Comparing the results of [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) is not a reliable deep equality check. Serialization can omit properties or transform values, property order affects the resulting string, and circular references cause an error.

## See also

- Related glossary terms:
  - [Deep copy](https://developer.mozilla.org/en-US/docs/Glossary/Deep%20copy)
- [Equality comparisons and sameness](../web-javascript/Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md)
