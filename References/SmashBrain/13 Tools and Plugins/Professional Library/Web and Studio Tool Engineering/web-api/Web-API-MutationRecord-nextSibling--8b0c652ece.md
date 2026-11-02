---
title: 'MDN — MutationRecord: nextSibling property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/nextSibling
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9848e290f954f4d15b689b6df0461adf25c9725b667570cc687d18ae61e2eb8d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — MutationRecord: nextSibling property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MutationObserver: MutationObserver() constructor](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) · [MutationRecord](Web-API-MutationRecord--3267265c84.md) · [MutationRecord: target property](Web-API-MutationRecord-target--b34ad4b7ca.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: childNodes property](Web-API-Node-childNodes--569be46329.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/nextSibling) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/nextsibling/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/nextsibling/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MutationRecord.nextSibling`

## Reference text

The [MutationRecord](Web-API-MutationRecord--3267265c84.md) read-only property **`nextSibling`** is the next sibling of an added or removed child node of the [`target`](Web-API-MutationRecord-target--b34ad4b7ca.md) of a [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md).

## Value

If a node is added to or removed from the [`target`](Web-API-MutationRecord-target--b34ad4b7ca.md) of a [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md), the value is the [Node](Web-API-Node--b814dc1657.md) that is the next sibling of the added or removed node: that is, the node immediately following this one in the parent's [childNodes](Web-API-Node-childNodes--569be46329.md) list.

The value is `null` if there are no added or removed nodes, or if the node is the last child of its parent.

## Examples

### Log the next sibling of a mutation

This adds/removes a node every time you click the button, but it performs the update at the _start of the target_, not the end. Then the observer logs the `textContent` of the `nextSibling` of the updated node.

#### HTML

```html
<button id="add-nodes">Add a node</button>
<button id="remove-nodes">Remove a node</button>
<button id="reset">Reset</button>

<pre id="log" class="log">Next sibling of updated node:</pre>
<div id="target"><p>Node #0</p></div>
```

```css hidden
.log {
  border: 1px dotted black;
  padding: 0.5rem;
}
```

#### JavaScript

```js
const addNodes = document.querySelector("#add-nodes");
const removeNodes = document.querySelector("#remove-nodes");
const reset = document.querySelector("#reset");
const target = document.querySelector("#target");

addNodes.addEventListener("click", () => {
  const newPara = document.createElement("p");
  newPara.textContent = `Node #${target.childElementCount}`;
  target.insertBefore(newPara, target.firstChild);
});

removeNodes.addEventListener("click", () => {
  const oldPara = target.firstChild;
  if (oldPara) {
    target.removeChild(oldPara);
  }
});

reset.addEventListener("click", () => self.location.reload());

function logNextSibling(records) {
  for (const record of records) {
    if (record.type === "childList") {
      log.textContent = `Next sibling of updated node: ${record.nextSibling?.textContent ?? null}`;
    }
  }
}

const observer = new MutationObserver(logNextSibling);
observer.observe(target, { childList: true });
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/nextSibling)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/nextSibling)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/nextSibling)
