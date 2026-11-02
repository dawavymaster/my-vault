---
title: 'MDN — MutationObserver: MutationObserver() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/MutationObserver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98d02dbf6ac7e3963634a87ce295dd6a9555a59992d98813af79dce1057359a5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 258
---

# MDN — MutationObserver: MutationObserver() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MutationObserver: observe() method](Web-API-MutationObserver-observe--22cc252366.md) · [MutationRecord](Web-API-MutationRecord--3267265c84.md) · [`<li>` HTML list item element](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/MutationObserver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationobserver/mutationobserver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationobserver/mutationobserver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.MutationObserver.MutationObserver`

## Reference text

The DOM **`MutationObserver()`**
constructor — part of the [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) interface — creates and
returns a new observer which invokes a specified callback when DOM events
occur.

DOM observation does not begin immediately; the
[observe()](Web-API-MutationObserver-observe--22cc252366.md) method must be called first to
establish which portion of the DOM to watch and what kinds of changes to watch for.

## Syntax

```js-nolint
new MutationObserver(callback)
```

### Parameters

- `callback`
  - : A function which will be called on each DOM change that qualifies given the
    observed node or subtree and options.

    The `callback` function takes as input two parameters:
    1. An array of [MutationRecord](Web-API-MutationRecord--3267265c84.md) objects, describing each change that
       occurred.
    2. The [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) which invoked the
       `callback`. This is most often used to disconnect the observer using [MutationObserver.disconnect()](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/disconnect).

    See the [examples](#examples) below for more details.

### Return value

A new [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) object, configured to call the specified
`callback` when DOM mutations occur.

## Examples

### Observing child elements

This example has buttons to add an [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) element to a list, and to remove the first `<li>` element from the list.

We use a `MutationObserver` to be notified about changes to the list. In the callback, we log additions and removals, and as soon as the list is empty, we disconnect the observer.

The "Reset example" button resets the example to its original state.

#### HTML

```html
<button id="add">Add child</button>
<button id="remove">Remove child</button>
<button id="reset">Reset example</button>

<ul id="container"></ul>

<pre id="log"></pre>
```

#### CSS

```css
#container,
#log {
  height: 150px;
  overflow: scroll;
}

#container li {
  background-color: paleturquoise;
  margin: 0.5rem;
}
```

#### JavaScript

```js
const add = document.querySelector("#add");
const remove = document.querySelector("#remove");
const reset = document.querySelector("#reset");
const container = document.querySelector("#container");
const log = document.querySelector("#log");

let namePrefix = 0;

add.addEventListener("click", () => {
  const newItem = document.createElement("li");
  newItem.textContent = `item ${namePrefix}`;
  container.appendChild(newItem);
  namePrefix++;
});

remove.addEventListener("click", () => {
  const itemToRemove = document.querySelector("li");
  if (itemToRemove) {
    itemToRemove.parentNode.removeChild(itemToRemove);
  }
});

reset.addEventListener("click", () => {
  document.location.reload();
});

function logChanges(records, observer) {
  for (const record of records) {
    for (const addedNode of record.addedNodes) {
      log.textContent = `Added: ${addedNode.textContent}\n${log.textContent}`;
    }
    for (const removedNode of record.removedNodes) {
      log.textContent = `Removed: ${removedNode.textContent}\n${log.textContent}`;
    }
    if (record.target.childNodes.length === 0) {
      log.textContent = `Disconnected\n${log.textContent}`;
      observer.disconnect();
    }
    console.log(record.target.childNodes.length);
  }
}

const observerOptions = {
  childList: true,
  subtree: true,
};

const observer = new MutationObserver(logChanges);
observer.observe(container, observerOptions);
```

#### Result

Try clicking "Add child" to add list items, and "Remove child" to remove them. The observer callback logs additions and removals. As soon as the list is empty, the observer logs a "Disconnected" message and disconnects the observer.

The "Reset example" button reloads the example so you can try it again.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/MutationObserver)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/MutationObserver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver/MutationObserver)
