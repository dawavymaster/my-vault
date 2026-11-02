---
title: 'MDN — MutationRecord: removedNodes property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/removedNodes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4594e85cbbefe2fbb8dae912581bf6aad5bdc3e8702bb6712fdd15a5348d6189
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — MutationRecord: removedNodes property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MutationObserver: MutationObserver() constructor](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) · [MutationRecord](Web-API-MutationRecord--3267265c84.md) · [NodeList](Web-API-NodeList--2c2c092e66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/removedNodes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/removednodes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/removednodes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MutationRecord.removedNodes`

## Reference text

The [MutationRecord](Web-API-MutationRecord--3267265c84.md) read-only property **`removedNodes`** is a [NodeList](Web-API-NodeList--2c2c092e66.md) of nodes removed from a target node by a mutation observed with a [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md).

## Value

A [NodeList](Web-API-NodeList--2c2c092e66.md) containing the nodes removed from the target of the mutation observed by the [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md).

## Examples

### Observing removed nodes

In the following example, there are two buttons: one to add new nodes to a target node, and one to remove them. A [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) is used to observe the target node for changes; when a change is detected, the observer calls a function, `logRemovedNodes()`.

The `logRemovedNodes()` function checks that the MutationRecord's `type` is `childList`, which means that the target node's children have changed. If the type is `childList` the function updates the total number of nodes that have been removed. However, note that clicking the "Add a node" button will not increment the total number of removed nodes, because in this case `record.removedNodes` will have a length of `0`.

#### HTML

```html
<button id="add-nodes">Add a node</button>
<button id="remove-nodes">Remove a node</button>
<button id="reset">Reset</button>

<pre id="counter">Total removed nodes: 0</pre>
<div id="target"></div>
```

```css hidden
#counter {
  border: 1px dotted black;
  padding: 0.5rem;
}
```

#### JavaScript

```js
const addNodes = document.querySelector("#add-nodes");
const removeNodes = document.querySelector("#remove-nodes");
const reset = document.querySelector("#reset");
const counter = document.querySelector("#counter");
const target = document.querySelector("#target");
let totalRemovedNodes = 0;

addNodes.addEventListener("click", () => {
  const newPara = document.createElement("p");
  newPara.textContent = `Current time: ${Date.now()}`;
  target.appendChild(newPara);
});

removeNodes.addEventListener("click", () => {
  const lastChild = target.lastChild;
  if (lastChild) {
    target.removeChild(lastChild);
  }
});

reset.addEventListener("click", () => self.location.reload());

function logRemovedNodes(records) {
  for (const record of records) {
    // Check if the childList of the target node has been mutated
    if (record.type === "childList") {
      totalRemovedNodes += record.removedNodes.length;
      // Log the number of nodes removed
      counter.textContent = `Total removed nodes: ${totalRemovedNodes}`;
    }
  }
}

const observer = new MutationObserver(logRemovedNodes);
observer.observe(target, { childList: true });
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/removedNodes)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/removedNodes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/removedNodes)
