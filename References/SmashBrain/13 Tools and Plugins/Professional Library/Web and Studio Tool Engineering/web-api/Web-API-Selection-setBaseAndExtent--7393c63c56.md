---
title: 'MDN — Selection: setBaseAndExtent() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Selection/setBaseAndExtent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0d28ad1e3f199271837118a019241bc17644c0441382a62012c6718f5026803f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 530
---

# MDN — Selection: setBaseAndExtent() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Node: firstChild property](Web-API-Node-firstChild--937c463083.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md) · [Selection](Web-API-Selection--72c9e5cc5c.md) · [Text](Web-API-Text--2792566aeb.md) · [Handling whitespace](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Selection/setBaseAndExtent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection/setbaseandextent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection/setbaseandextent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Selection.setBaseAndExtent`

## Reference text

The **`setBaseAndExtent()`** method of the [Selection](Web-API-Selection--72c9e5cc5c.md) interface sets the selection to be a range including all or parts of two specified DOM nodes, and any content located between them.

The anchor and focus nodes can be located in a [shadow tree](https://developer.mozilla.org/en-US/docs/Glossary/shadow%20tree), if supported by the browser.

## Syntax

```js-nolint
setBaseAndExtent(anchorNode, anchorOffset, focusNode, focusOffset)
```

### Parameters

- `anchorNode`
  - : The node at the start of the selection.
- `anchorOffset`
  - : The number of child nodes from the start of the anchor node that should be excluded from the selection.
    So for example, if the value is 0 the whole node is included.
    If the value is 1, the whole node minus the first child node is included.
    And so on.

    If `anchorNode` is a [Text](Web-API-Text--2792566aeb.md) node, the offset refers to the number of characters from the start of the [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) that should be excluded from the selection.

- `focusNode`
  - : The node at the end of the selection.
- `focusOffset`
  - : The number of child nodes from the start of the focus node that should be included in the selection.
    So for example, if the value is 0 the whole node is excluded.
    If the value is 1, the first child node is included. And so on.

    If `focusNode` is a [Text](Web-API-Text--2792566aeb.md) node, the offset refers to the number of characters from the start of the [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) that should be included in the selection.

> [!NOTE]
> If the focus position appears before the anchor position in the document, the direction of the selection is reversed — the caret is placed at the beginning of the text rather the end, which matters for any keyboard command that might follow.
> For example, <kbd>Shift</kbd> + <kbd>➡︎</kbd> would cause the selection to narrow from the beginning rather than grow at the end.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `anchorOffset` is larger than the number of child nodes inside `anchorNode`, or if `focusOffset` is larger than the number of child nodes inside `focusNode`.

## Examples

In this example, we have two paragraphs containing spans, each one containing a single word.
The first one is set as the `anchorNode` and the second is set as the `focusNode`.
We also have an additional paragraph that sits in between the two nodes.

Next, we have two form inputs that allow you to set the `anchorOffset` and `focusOffset` — they both have a default value of 0.

We also have a button that when pressed invokes a function that runs the `setBaseAndExtent()` method with the specified offsets, and copies the selection into the output paragraph at the very bottom of the HTML.

```html-nolint
<h1>setBaseAndExtent example</h1>
<div>
  <p class="one"><span>Fish</span><span>Dog</span><span>Cat</span><span>Bird</span></p>
  <p>MIDDLE</p>
  <p class="two"><span>Car</span><span>Bike</span><span>Boat</span><span>Plane</span></p>
</div>

<div>
  <p>
    <label for="aOffset">Anchor offset</label>
    <input id="aOffset" name="aOffset" type="number" value="0" />
  </p>
  <p>
    <label for="fOffset">Focus offset</label>
    <input id="fOffset" name="fOffset" type="number" value="0" />
  </p>
  <p><button>Capture selection</button></p>
</div>

<p><strong>Output</strong>: <span class="output"></span></p>
```

> [!NOTE]
> There is intentionally no [whitespace](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md) between the `<p class="one">` and `<p class="two">` start tags and the `<span>` start tags which follow them — to avoid the presence of text nodes that would affect the number of child nodes expected. (Even though those text nodes would be whitespace-only, they would still be additional child nodes; find out more from the [`Node.firstChild` example](Web-API-Node-firstChild--937c463083.md)).

The JavaScript looks like so:

```js
const one = document.querySelector(".one");
const two = document.querySelector(".two");

const aOffset = document.getElementById("aOffset");
const fOffset = document.getElementById("fOffset");

const button = document.querySelector("button");

const output = document.querySelector(".output");

let selection;

button.onclick = () => {
  try {
    selection = document.getSelection();
    selection.setBaseAndExtent(one, aOffset.value, two, fOffset.value);
    const text = selection.toString();
    output.textContent = text;
  } catch (e) {
    output.textContent = e.message;
  }
};
```

Play with the live example below, setting different offset values to see how this affects the selection.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection/setBaseAndExtent)

> [!NOTE]
> You can find this [example on GitHub](https://github.com/chrisdavidmills/selection-api-examples/blob/master/setBaseAndExtent.html) ([see it live also](https://chrisdavidmills.github.io/selection-api-examples/setBaseAndExtent.html).)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection/setBaseAndExtent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection/setBaseAndExtent)

## See also

- [Selection](Web-API-Selection--72c9e5cc5c.md)
