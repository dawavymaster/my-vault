---
title: MDN — DOMTokenList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a8c22562ec432c9dc57479cf0c70bc3cbd405aee7be993b64fcdf9c6ba98ae19
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
---

# MDN — DOMTokenList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList: item() method](Web-API-DOMTokenList-item--de1ef943cc.md) · [DOMTokenList: toggle() method](Web-API-DOMTokenList-toggle--eab8f1e3bc.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Iteration protocols](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domtokenlist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domtokenlist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DOMTokenList`

## Reference text

The **`DOMTokenList`** interface represents a set of space-separated tokens. Such a set is returned by [Element.classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList) or [HTMLLinkElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/relList), and many others.

A `DOMTokenList` is indexed beginning with `0` as with JavaScript [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) objects. `DOMTokenList` is always case-sensitive.

## Instance properties

- [DOMTokenList.length](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/length) *[read-only]*
  - : An `integer` representing the number of objects stored in the object.
- [DOMTokenList.value](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/value)
  - : A [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) property that returns the value of the list as a string.

## Instance methods

- [DOMTokenList.item()](Web-API-DOMTokenList-item--de1ef943cc.md)
  - : Returns the item in the list by its index, or `null` if the index is greater than or equal to the list's `length`.
- [DOMTokenList.contains()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/contains)
  - : Returns `true` if the list contains the given token, otherwise `false`.
- [DOMTokenList.add()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/add)
  - : Adds the specified tokens to the list.
- [DOMTokenList.remove()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/remove)
  - : Removes the specified tokens from the list.
- [DOMTokenList.replace()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/replace)
  - : Replaces the token with another one.
- [DOMTokenList.supports()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/supports)
  - : Returns `true` if the given token is in the associated attribute's supported tokens.
- [DOMTokenList.toggle()](Web-API-DOMTokenList-toggle--eab8f1e3bc.md)
  - : Removes the token from the list if it exists, or adds it to the list if it doesn't. Returns a boolean indicating whether the token is in the list after the operation.
- [DOMTokenList.entries()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/entries)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), allowing you to go through all key/value pairs contained in this object.
- [DOMTokenList.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/forEach)
  - : Executes a provided callback function once for each `DOMTokenList` element.
- [DOMTokenList.keys()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/keys)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), allowing you to go through all keys of the key/value pairs contained in this object.
- [DOMTokenList.toString()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/toString)
  - : Returns the [DOMTokenList.value](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/value), the space-separated values of the list as a string.
- [DOMTokenList.values()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/values)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), allowing you to go through all values of the key/value pairs contained in this object.

## Examples

In the following simple example, we retrieve the list of classes set on a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element as a `DOMTokenList` using [Element.classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList), add a class using [DOMTokenList.add()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/add), and then update the [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) of the `<p>` to equal the `DOMTokenList`.

First, the HTML:

```html
<p class="a b c"></p>
```

Now the JavaScript:

```js
let para = document.querySelector("p");
let classes = para.classList;
para.classList.add("d");
para.textContent = `paragraph classList is "${classes}"`;
```

The output looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList)

## Trimming of whitespace and removal of duplicates

Methods that modify the `DOMTokenList` (such as [DOMTokenList.add()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/add)) automatically trim any excess [Whitespace](https://developer.mozilla.org/en-US/docs/Glossary/Whitespace) and remove duplicate values from the list. For example:

```html
<span class="    d   d e f"></span>
```

```js
let span = document.querySelector("span");
let classes = span.classList;
span.classList.add("x");
span.textContent = `span classList is "${classes}"`;
```

The output looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList)
