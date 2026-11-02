---
title: MDN — Selection
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Selection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 603375f999a6cb65075951ddb68358e1674e9e694f9af5cc6471e8565b98c413
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1116
---

# MDN — Selection

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: activeElement property](Web-API-Document-activeElement--321982e57d.md) · [Document: getSelection() method](Web-API-Document-getSelection--7825ddf773.md) · [Document: selectionchange event](Web-API-Document-selectionchange_event--6971dcaf48.md) · [HTMLElement: focus() method](Web-API-HTMLElement-focus--c4cbbd2780.md) · [HTMLInputElement: setSelectionRange() method](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Selection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/selection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Selection`

## Reference text

A **`Selection`** object represents the range of text selected by the user or the current position of the caret. Each [document](Web-API-Document--50ea3a2869.md) is associated with a unique selection object, which can be retrieved by [document.getSelection()](Web-API-Document-getSelection--7825ddf773.md) or [window.getSelection()](Web-API-Window-getSelection--952de4a51e.md) and then be examined and modified.

A user may make a selection from left to right (in document order) or right to left (reverse of document order). The **_anchor_** is where the user began the selection and the **_focus_** is where the user ends the selection. If you make a selection with a desktop mouse, the anchor is placed where you pressed the mouse button, and the focus is placed where you released the mouse button.

> [!NOTE]
> _Anchor_ and _focus_ should not be confused with the _start_ and _end_ positions of a selection. The anchor can be placed before the focus or vice versa, depending on the direction you made your selection.

## Instance properties

- [Selection.anchorNode](https://developer.mozilla.org/en-US/docs/Web/API/Selection/anchorNode) *[read-only]*
  - : Returns the [Node](Web-API-Node--b814dc1657.md) in which the selection begins. Can return `null` if selection never existed in the document (e.g., an iframe that was never clicked on).
- [Selection.anchorOffset](https://developer.mozilla.org/en-US/docs/Web/API/Selection/anchorOffset) *[read-only]*
  - : Returns a number representing the offset of the selection's anchor within the `anchorNode`. If `anchorNode` is a text node, this is the number of characters within anchorNode preceding the anchor. If `anchorNode` is an element, this is the number of child nodes of the `anchorNode` preceding the anchor.
- [Selection.direction](Web-API-Selection-direction--b78c6acc6c.md) *[read-only]*
  - : A string describing the direction of the current selection.
- [Selection.focusNode](https://developer.mozilla.org/en-US/docs/Web/API/Selection/focusNode) *[read-only]*
  - : Returns the [Node](Web-API-Node--b814dc1657.md) in which the selection ends. Can return `null` if selection never existed in the document (e.g., an iframe that was never clicked on).
- [Selection.focusOffset](https://developer.mozilla.org/en-US/docs/Web/API/Selection/focusOffset) *[read-only]*
  - : Returns a number representing the offset of the selection's focus within the `focusNode`. If `focusNode` is a text node, this is the number of characters within `focusNode` preceding the focus. If `focusNode` is an element, this is the number of child nodes of the `focusNode` preceding the focus.
- [Selection.isCollapsed](https://developer.mozilla.org/en-US/docs/Web/API/Selection/isCollapsed) *[read-only]*
  - : Returns a Boolean indicating whether the selection's start and end points are at the same position.
- [Selection.rangeCount](Web-API-Selection-rangeCount--1e6cb29682.md) *[read-only]*
  - : Returns the number of ranges in the selection.
- [Selection.type](https://developer.mozilla.org/en-US/docs/Web/API/Selection/type) *[read-only]*
  - : Returns a string describing the type of the current selection.

## Instance methods

- [Selection.addRange()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/addRange)
  - : A [Range](Web-API-Range--ab92e795b9.md) object that will be added to the selection.
- [Selection.collapse()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/collapse)
  - : Collapses the current selection to a single point.
- [Selection.collapseToEnd()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/collapseToEnd)
  - : Collapses the selection to the end of the last range in the selection.
- [Selection.collapseToStart()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/collapseToStart)
  - : Collapses the selection to the start of the first range in the selection.
- [Selection.containsNode()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/containsNode)
  - : Indicates if a certain node is part of the selection.
- [Selection.deleteFromDocument()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/deleteFromDocument)
  - : Deletes the selection's content from the document.
- [Selection.empty()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/empty)
  - : Removes all ranges from the selection, leaving the [anchorNode](https://developer.mozilla.org/en-US/docs/Web/API/Selection/anchorNode) and [focusNode](https://developer.mozilla.org/en-US/docs/Web/API/Selection/focusNode) properties equal to `null` and nothing selected.
- [Selection.extend()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/extend)
  - : Moves the focus of the selection to a specified point.
- [Selection.getComposedRanges()](Web-API-Selection-getComposedRanges--7ed8875720.md)
  - : Returns an array of [StaticRange](Web-API-StaticRange--bf584c6670.md) objects, each that represents a selection that might cross shadow DOM boundaries.
- [Selection.getRangeAt()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/getRangeAt)
  - : Returns a [Range](Web-API-Range--ab92e795b9.md) object representing one of the ranges currently selected.
- [Selection.modify()](Web-API-Selection-modify--99d9058887.md)
  - : Changes the current selection.
- [Selection.removeRange()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/removeRange)
  - : Removes a range from the selection.
- [Selection.removeAllRanges()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/removeAllRanges)
  - : Removes all ranges from the selection.
- [Selection.selectAllChildren()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/selectAllChildren)
  - : Adds all the children of the specified node to the selection.
- [Selection.setBaseAndExtent()](Web-API-Selection-setBaseAndExtent--7393c63c56.md)
  - : Sets the selection to be a range including all or parts of two specified DOM nodes, and any content located between them.
- [Selection.setPosition()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/setPosition)
  - : Collapses the current selection to a single point.
- [Selection.toString()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/toString)
  - : Returns a string currently being represented by the selection object, i.e., the currently selected text.

## Notes

### String representation of a selection

Calling the [Selection.toString()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/toString) method returns the text contained within the selection, e.g.:

```js
const selObj = window.getSelection();
window.alert(selObj);
```

Note that using a selection object as the argument to `window.alert` will call the object's `toString` method.

### Multiple ranges in a selection

A selection object represents the [Range](Web-API-Range--ab92e795b9.md)s that the user has selected. Typically, it holds only one range, accessed as follows:

```js
const selObj = window.getSelection();
const range = selObj.getRangeAt(0);
```

- `selObj` is a Selection object
- `range` is a [Range](Web-API-Range--ab92e795b9.md) object

As the [Selection API specification notes](https://w3c.github.io/selection-api/#h-note-13), the Selection API was initially created by Netscape and allowed multiple ranges (for instance, to allow the user to select a column from a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)). However, browsers other than Gecko did not implement multiple ranges, and the specification also requires the selection to always have a single range.

### Selection and input focus

Selection and input focus (indicated by [Document.activeElement](Web-API-Document-activeElement--321982e57d.md)) have a complex relationship that varies by browser. In cross-browser compatible code, it's better to handle them separately.

Safari and Chrome (unlike Firefox) currently focus the element containing selection when modifying the selection programmatically; it's possible that this may change in the future (see [W3C bug 14383](https://www.w3.org/Bugs/Public/show_bug.cgi?id=14383) and [WebKit bug 38696](https://webkit.org/b/38696)).

### Behavior of Selection API in terms of editing host focus changes

The Selection API has a common behavior (i.e., shared between browsers) that governs how focus behavior changes for _editing hosts_ after certain methods are called.

The behavior is as follows:

1. An editing host gains focus if the previous selection was outside of it.
2. A Selection API method is called, causing a new selection to be made with the selection range inside the editing host.
3. Focus then moves to the editing host.

> [!NOTE]
> The Selection API methods may only move focus to an editing host, not to other focusable elements (e.g., [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)).

The above behavior applies to selections made using the following methods:

- [Selection.collapse()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/collapse)
- [Selection.collapseToStart()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/collapseToStart)
- [Selection.collapseToEnd()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/collapseToEnd)
- [Selection.extend()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/extend)
- [Selection.selectAllChildren()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/selectAllChildren)
- [Selection.addRange()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/addRange)
- [Selection.setBaseAndExtent()](Web-API-Selection-setBaseAndExtent--7393c63c56.md)

And when the [Range](Web-API-Range--ab92e795b9.md) is modified using the following methods:

- [Range.setStart()](Web-API-Range-setStart--e0c9ad29a6.md)
- [Range.setEnd()](Web-API-Range-setEnd--5b34d2af9f.md)
- [Range.setStartBefore()](https://developer.mozilla.org/en-US/docs/Web/API/Range/setStartBefore)
- [Range.setStartAfter()](https://developer.mozilla.org/en-US/docs/Web/API/Range/setStartAfter)
- [Range.setEndBefore()](https://developer.mozilla.org/en-US/docs/Web/API/Range/setEndBefore)
- [Range.setEndAfter()](https://developer.mozilla.org/en-US/docs/Web/API/Range/setEndAfter)
- [Range.collapse()](https://developer.mozilla.org/en-US/docs/Web/API/Range/collapse)
- [Range.selectNode()](https://developer.mozilla.org/en-US/docs/Web/API/Range/selectNode)
- [Range.selectNodeContents()](https://developer.mozilla.org/en-US/docs/Web/API/Range/selectNodeContents)

### Glossary

Other key terms used in this section.

- anchor
  - : The anchor of a selection is the beginning point of the selection. When making a selection with a mouse, the anchor is where in the document the mouse button is initially pressed. As the user changes the selection using the mouse or the keyboard, the anchor does not move.
- editing host
  - : An editable element (e.g., an HTML element with [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) set, or the HTML child of a document that has [designMode](https://developer.mozilla.org/en-US/docs/Web/API/Document/designMode) enabled).
- focus of a selection
  - : The _focus_ of a selection is the end point of the selection. When making a selection with a mouse, the focus is where in the document the mouse button is released. As the user changes the selection using the mouse or the keyboard, the focus is the end of the selection that moves.

    > [!NOTE]
    > This is not the same as the focused _element_ of the document, as returned by [document.activeElement](Web-API-Document-activeElement--321982e57d.md).

- range
  - : A _range_ is a contiguous part of a document. A range can contain entire nodes as well as portions of nodes (such as a portion of a text node). A user will normally only select a single range at a time, but it's possible for a user to select multiple ranges (e.g., by using the <kbd>Control</kbd> key). A range can be retrieved from a selection as a [range](Web-API-Range--ab92e795b9.md) object. Range objects can also be created via the DOM and programmatically added or removed from a selection.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Selection)

## See also

- [Window.getSelection](Web-API-Window-getSelection--952de4a51e.md), [Document.getSelection](Web-API-Document-getSelection--7825ddf773.md), [Range](Web-API-Range--ab92e795b9.md)
- Selection-related events: [selectionchange](Web-API-Document-selectionchange_event--6971dcaf48.md) and [selectstart](https://developer.mozilla.org/en-US/docs/Web/API/Node/selectstart_event)
- HTML inputs provide simpler helper APIs for working with selection (see [HTMLInputElement.setSelectionRange()](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md))
- [Document.activeElement](Web-API-Document-activeElement--321982e57d.md), [HTMLElement.focus](Web-API-HTMLElement-focus--c4cbbd2780.md), and [HTMLElement.blur](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/blur)
