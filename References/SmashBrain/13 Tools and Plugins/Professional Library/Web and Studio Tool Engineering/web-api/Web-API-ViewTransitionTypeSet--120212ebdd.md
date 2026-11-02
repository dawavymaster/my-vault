---
title: MDN — ViewTransitionTypeSet
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ViewTransitionTypeSet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f0bf032f0084eb50bd320382aed306cff777e7f1a51c75cad9b5c5afc8fcecc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
---

# MDN — ViewTransitionTypeSet

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ViewTransition: types property](Web-API-ViewTransition-types--d1a6bc4513.md) · [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md) · [Using view transition types](Web-API-View_Transition_API-Using_types--9234027e49.md) · [Set](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) · [Set.prototypeSymbol.iterator()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set-Symbol-iterator--e31eb06c25.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransitionTypeSet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtransitiontypeset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtransitiontypeset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ViewTransitionTypeSet`

## Reference text

The **`ViewTransitionTypeSet`** interface of the [View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View%20Transition%20API) is a [set-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) representing the types of an active view transition. This enables the types to be queried or modified on-the-fly during a transition.

The `ViewTransitionTypeSet` object can be accessed via the [ViewTransition.types](Web-API-ViewTransition-types--d1a6bc4513.md) property.

The property and method links below link to the JavaScript [Set](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) object documentation.

## Instance properties

- [Set.prototype.size](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/size)
  - : Returns the number of values in the set.

## Instance methods

- [Set.prototype.add](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/add)
  - : Inserts the specified value into this set, if it is not already present.
- [Set.prototype.clear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/clear)
  - : Removes all values form the set.
- [Set.prototype.delete()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/delete)
  - : Removes the specified value from this set, if it is in the set.
- [Set.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/entries)
  - : Returns a new iterator object that contains **an array of `[value, value]`** for each element in the set, in insertion order.
- [Set.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/forEach)
  - : Calls a callback function once for each value present in the set, in insertion order.
- [Set.prototype.has()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/has)
  - : Returns a boolean indicating whether the specified value exists in the set.
- [Set.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/keys)
  - : An alias for [Set.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/values).
- [Set.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/values)
  - : Returns a new iterator object that yields the **values** for each element in the set, in insertion order.
- [`Set.prototype[Symbol.iterator]()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set-Symbol-iterator--e31eb06c25.md)
  - : Returns a new iterator object that yields the **values** for each element in the set, in insertion order.

## Examples

```js
// Start a view transition
const vt = document.startViewTransition({
  update: updateTheDOMSomehow,
  types: ["slideLeft", "fadeOut", "flipVertical"],
});

// Add another type
vt.types.add("flipHorizontal");

// Delete a type
vt.types.delete("flipVertical");

// Return the number of types in the set
console.log(vt.types.size);

// Log each type to the console
vt.types.forEach((type) => console.log(type));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransitionTypeSet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransitionTypeSet)

## See also

- [ViewTransition.types](Web-API-ViewTransition-types--d1a6bc4513.md)
- [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)
- [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md)
- [Using view transition types](Web-API-View_Transition_API-Using_types--9234027e49.md)
- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
