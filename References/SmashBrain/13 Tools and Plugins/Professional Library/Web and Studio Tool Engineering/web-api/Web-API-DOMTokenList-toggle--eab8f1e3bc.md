---
title: 'MDN — DOMTokenList: toggle() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/toggle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 584d183b22e45391fd7fc6c849ee058019593dca5042de18c4be4ed1b3469d26
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 201
---

# MDN — DOMTokenList: toggle() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md) · [`<span>` HTML content span element](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/toggle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domtokenlist/toggle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domtokenlist/toggle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMTokenList.toggle`

## Reference text

The **`toggle()`** method of the [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) interface
removes an existing token from the list and returns `false`.
If the token doesn't exist it's added and the function returns `true`.

## Syntax

```js-nolint
toggle(token)
toggle(token, force)
```

### Parameters

- `token`
  - : A string representing the token you want to toggle.
- `force` *[optional]*
  - : If included, turns the toggle into a one way-only operation.
    If set to `false`, then `token` will _only_ be removed, but not added.
    If set to `true`, then `token` will _only_ be added, but not removed.

### Return value

A boolean value, `true` or `false`, indicating whether `token` is in the
list after the call or not.

## Examples

### Toggling a class on click

In the following example we retrieve the list of classes set on a
[span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element as a `DOMTokenList` using
[Element.classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList). We then replace a token in the list, and write the
list into the `<span>`'s [Node.textContent](Web-API-Node-textContent--bc984df7ef.md).

First, the HTML:

```html
<span class="a b">classList is 'a b'</span>
```

Now the JavaScript:

```js
const span = document.querySelector("span");
const classes = span.classList;

span.addEventListener("click", () => {
  const result = classes.toggle("c");
  span.textContent = `'c' ${
    result ? "added" : "removed"
  }; classList is now "${classes}".`;
});
```

The output looks like this and it will change each time you click on the text:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/toggle)

### Setting the force parameter

The second parameter can be used to determine whether the class is included or not. This example would include the 'c' class only if the browser window is over 1000 pixels wide:

```js
span.classList.toggle("c", window.innerWidth > 1000);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/toggle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/toggle)
