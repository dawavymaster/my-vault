---
title: 'MDN — MutationRecord: type property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 055b08231b5628a653ba864138cbc6fc4557d25da2b3501b67919e556062f86f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — MutationRecord: type property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [MutationObserver: MutationObserver() constructor](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) · [MutationRecord](Web-API-MutationRecord--3267265c84.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MutationRecord.type`

## Reference text

The [MutationRecord](Web-API-MutationRecord--3267265c84.md) read-only property **`type`** is the type of the [MutationRecord](Web-API-MutationRecord--3267265c84.md) observed by a [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md).

## Value

The property is set to the type of the mutation as a string. The value can be one of the following:

- `attributes` if the mutation was an attribute mutation.

- `characterData` if it was a mutation to a [CharacterData](Web-API-CharacterData--b062658bac.md) node.

- `childList` if the mutation was a mutation to the tree of nodes.

## Examples

### Log the type of a mutation

The following example gives you two buttons to manipulate the DOM. The first button adds a new node to the example, and the second button changes the `color` attribute of all the added nodes. A [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) is created to observe it all, and the observer is set to log the `type` of the mutation record to `#log`.

You'll notice the when you add a node, the `type` is `childList`, and when you change the `color` attribute, the `type` is `attributes`.

#### HTML

```html
<button id="add-nodes">Add a node</button>
<button id="set-attribute">Change the color</button>

<button id="reset">Reset</button>

<pre id="log">Mutation type:</pre>
<div id="target"><p>Node #0</p></div>
```

```css hidden
#log {
  border: 1px dotted black;
  padding: 0.5rem;
}

.blue {
  color: blue;
}

.red {
  color: red;
}
```

#### JavaScript

```js
const addNodes = document.querySelector("#add-nodes");
const setAttribute = document.querySelector("#set-attribute");
const reset = document.querySelector("#reset");
const log = document.querySelector("#log");
const target = document.querySelector("#target");
let nodeNumber = 1;

addNodes.addEventListener("click", () => {
  const newPara = document.createElement("p");
  newPara.textContent = `Node #${nodeNumber}`;
  nodeNumber++;
  target.appendChild(newPara);
});

setAttribute.addEventListener("click", () => {
  if (target.getAttribute("class") === "red") {
    target.setAttribute("class", "blue");
  } else {
    target.setAttribute("class", "red");
  }
});

reset.addEventListener("click", () => self.location.reload());

function logMutationType(records) {
  for (const record of records) {
    log.textContent = `Mutation type: ${record.type}`;
  }
}

const observer = new MutationObserver(logMutationType);
observer.observe(target, { childList: true, attributes: true, subtree: true });
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/type)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/type)
