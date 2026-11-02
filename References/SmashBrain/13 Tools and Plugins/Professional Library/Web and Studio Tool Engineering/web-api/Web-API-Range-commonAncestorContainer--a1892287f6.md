---
title: 'MDN — Range: commonAncestorContainer property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Range/commonAncestorContainer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b0a8ce9d10cb1f4b6affc02a088cc787c1e7412f9d71823bbc9b4277c1732fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — Range: commonAncestorContainer property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Node](Web-API-Node--b814dc1657.md) · [Range](Web-API-Range--ab92e795b9.md) · [Range: setEnd() method](Web-API-Range-setEnd--5b34d2af9f.md) · [Range: setStart() method](Web-API-Range-setStart--e0c9ad29a6.md) · [`@keyframes` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Range/commonAncestorContainer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/commonancestorcontainer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/commonancestorcontainer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Range.commonAncestorContainer`

## Reference text

The **`Range.commonAncestorContainer`** read-only property
returns the deepest — or furthest down the document tree — [Node](Web-API-Node--b814dc1657.md) that
contains both [boundary points](https://dom.spec.whatwg.org/#introduction-to-dom-ranges) of the [Range](Web-API-Range--ab92e795b9.md). This means that if
[startContainer](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/startContainer) and [endContainer](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/endContainer) both refer to
the same node, this node is the **common ancestor container**.

Since a `Range` need not be continuous, and may also partially select nodes,
this is a convenient way to find a `Node` which encloses a
`Range`.

This property is read-only. To change the ancestor container of a `Node`,
consider using the various methods available to set the start and end positions of the
`Range`, such as [Range.setStart()](Web-API-Range-setStart--e0c9ad29a6.md) and
[Range.setEnd()](Web-API-Range-setEnd--5b34d2af9f.md).

## Value

A [Node](Web-API-Node--b814dc1657.md) object.

## Examples

In this example, we create an event listener to handle [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event) events on
a list. The listener gets the common ancestors of each piece of selected text and
triggers an animation to highlight them.

### HTML

```html
<ul>
  <li>
    Strings
    <ul>
      <li>Cello</li>
      <li>
        Violin
        <ul>
          <li>First Chair</li>
          <li>Second Chair</li>
        </ul>
      </li>
    </ul>
  </li>
  <li>
    Woodwinds
    <ul>
      <li>Clarinet</li>
      <li>Oboe</li>
    </ul>
  </li>
</ul>
```

### CSS

The `.highlight` class created below uses a set of CSS
[@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) to animate a fading outline.

```css
.highlight {
  animation: highlight linear 1s;
}

@keyframes highlight {
  from {
    outline: 1px solid red;
  }
  to {
    outline: 1px solid transparent;
  }
}
```

```css hidden
body {
  padding: 1px;
}
```

### JavaScript

```js
document.addEventListener("pointerup", (e) => {
  const selection = window.getSelection();

  if (selection.type === "Range") {
    for (let i = 0; i < selection.rangeCount; i++) {
      const range = selection.getRangeAt(i);
      playAnimation(range.commonAncestorContainer);
    }
  }
});

function playAnimation(el) {
  if (el.nodeType === Node.TEXT_NODE) {
    el = el.parentNode;
  }

  el.classList.remove("highlight");
  setTimeout(() => {
    el.classList.add("highlight");
  }, 0);
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/commonAncestorContainer)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/commonAncestorContainer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/commonAncestorContainer)

## See also

- [The DOM interfaces index](Web-API-Document_Object_Model--aeb1a18583.md)
