---
title: 'MDN — Element: getElementsByClassName() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByClassName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34a5be00a1c83ac944ad5b3cdd48929c1d6e56864eea80dc8017e304b6003612
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 395
---

# MDN — Element: getElementsByClassName() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: getElementsByClassName() method](Web-API-Document-getElementsByClassName--cd9408fc37.md) · [Element](Web-API-Element--269bf6482f.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [Understanding quirks and standards modes](../web-html/Web-HTML-Guides-Quirks_mode_and_standards_mode--5144fe5e50.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByClassName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getelementsbyclassname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getelementsbyclassname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.getElementsByClassName`

## Reference text

The [Element](Web-API-Element--269bf6482f.md) method
**`getElementsByClassName()`** returns a live
[HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) which contains every descendant element which has the
specified class name or names.

The method [getElementsByClassName()](Web-API-Document-getElementsByClassName--cd9408fc37.md)
on the [Document](Web-API-Document--50ea3a2869.md) interface works essentially the same way, except it acts
on the entire document, starting at the document root.

## Syntax

```js-nolint
getElementsByClassName(names)
```

### Parameters

- `names`
  - : A string containing one or more class names to match on, separated
    by whitespace.

### Return value

An [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) providing a live-updating list of every element which
is a member of every class in `names`.

## Usage notes

As always, the returned collection is _live_, meaning that it always reflects
the current state of the DOM tree rooted at the element on which the function was
called. As new elements that match `names` are added to the subtree, they
immediately appear in the collection. Similarly, if an existing element that doesn't
match `names` has its set of classes adjusted so that it matches, it
immediately appears in the collection.

The opposite is also true; as elements no longer match the set of names, they are
immediately removed from the collection.

> [!NOTE]
> In [quirks mode](../web-html/Web-HTML-Guides-Quirks_mode_and_standards_mode--5144fe5e50.md), the
> class names are compared in a case-insensitive fashion. Otherwise, they're case
> sensitive.

## Examples

### Matching a single class

To look for elements that include among their classes a single specified class, we just
provide that class name when calling `getElementsByClassName()`:

```js
element.getElementsByClassName("test");
```

This example finds all elements that have a class of `test`, which are also
a descendant of the element that has the `id` of `main`:

```js
document.getElementById("main").getElementsByClassName("test");
```

### Matching multiple classes

To find elements whose class lists include both the `red` and
`test` classes:

```js
element.getElementsByClassName("red test");
```

### Examining the results

You can use either the [item()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection/item) method on the
returned `HTMLCollection` or standard array syntax to examine individual
elements in the collection. However, the following code will not
work as one might expect because `"matches"` will change as
soon as any `"color-box"` class is removed.

```js
const matches = element.getElementsByClassName("color-box");

for (let i = 0; i < matches.length; i++) {
  matches[i].classList.remove("color-box");
  matches.item(i).classList.add("hue-frame");
}
```

Instead, use another method, such as:

```js
const matches = element.getElementsByClassName("color-box");

while (matches.length > 0) {
  matches.item(0).classList.add("hue-frame");
  matches[0].classList.remove("color-box");
}
```

This code finds descendant elements with the `"color-box"` class, adds the
class `"hue-frame"`, by calling `item(0)`, then removes
`"color-box"` (using array notation). Another element (if any are left) will
then become `item(0)`.

### Filtering the results using array methods

We can also use [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) methods on any [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) by passing the [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) as the method's `this` value. Here we'll find all [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements that have a class of `test`:

```js
const testElements = document.getElementsByClassName("test");
const testDivs = Array.prototype.filter.call(
  testElements,
  (testElement) => testElement.nodeName === "DIV",
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByClassName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByClassName)
