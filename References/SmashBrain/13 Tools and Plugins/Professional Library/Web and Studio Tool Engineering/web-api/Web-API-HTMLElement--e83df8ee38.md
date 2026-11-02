---
title: MDN — HTMLElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0bc6865e410e2e3ba659f874d33083daae1c4bd2bacd03c884676e8912d5703b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1262
---

# MDN — HTMLElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [EditContext](Web-API-EditContext--f8c8ebdf32.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLElement`

## Reference text

The **`HTMLElement`** interface represents any [HTML](../web-html/Web-HTML--861c0fcac6.md) element. Some elements directly implement this interface, while others implement it via an interface that inherits it.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement)

## Instance properties

_Also inherits properties from its parent, [Element](Web-API-Element--269bf6482f.md)._

- [HTMLElement.accessKey](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/accessKey)
  - : A string representing the access key assigned to the element.
- [HTMLElement.accessKeyLabel](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/accessKeyLabel) *[read-only]*
  - : Returns a string containing the element's assigned access key.
- [HTMLElement.anchorElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/anchorElement) *[read-only]*&nbsp;[Upstream template: non-standard_inline] *[experimental]*
  - : Returns a reference to the element's anchor element, or `null` if it doesn't have one.
- [HTMLElement.attributeStyleMap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/attributeStyleMap) *[read-only]*
  - : A [StylePropertyMap](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap) representing the declarations of the element's [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) attribute.
- [HTMLElement.autocapitalize](Web-API-HTMLElement-autocapitalize--1d1ca26c00.md)
  - : A string that represents the element's capitalization behavior for user input. Valid values are: `none`, `off`, `on`, `characters`, `words`, `sentences`.
- [HTMLElement.autofocus](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/autofocus)
  - : A boolean value reflecting the [`autofocus`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) HTML global attribute, which indicates whether the control should be focused when the page loads, or when dialog or popover become shown if specified in an element inside [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) elements or elements whose popover attribute is set.
- [HTMLElement.autocorrect](Web-API-HTMLElement-autocorrect--c5daa24575.md)
  - : A boolean that represents whether or not text input by a user should be automatically corrected.
    This reflects the [`autocorrect`](../web-html/Web-HTML-Reference-Global_attributes-autocorrect--fae471d592.md) HTML global attribute.
- [HTMLElement.contentEditable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/contentEditable)
  - : A string, where a value of `true` means the element is editable and a value of `false` means it isn't.
- [HTMLElement.dataset](Web-API-HTMLElement-dataset--6e32cb62fe.md) *[read-only]*
  - : Returns a [DOMStringMap](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringMap) with which script can read and write the element's [custom data attributes](../web-html/Web-HTML-How_to-Use_data_attributes--03342fb2f0.md) (`data-*`).
- [HTMLElement.dir](Web-API-HTMLElement-dir--8a3ede7584.md)
  - : A string, reflecting the `dir` global attribute, representing the directionality of the element. Possible values are `"ltr"`, `"rtl"`, and `"auto"`.
- [HTMLElement.draggable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/draggable)
  - : A boolean value indicating if the element can be dragged.
- [HTMLElement.editContext](Web-API-HTMLElement-editContext--78576f21e4.md) *[experimental]*
  - : Returns the [EditContext](Web-API-EditContext--f8c8ebdf32.md) associated with the element, or `null` if there isn't one.
- [HTMLElement.enterKeyHint](Web-API-HTMLElement-enterKeyHint--776b87a99c.md)
  - : A string defining what action label (or icon) to present for the enter key on virtual keyboards.
- [HTMLElement.hidden](Web-API-HTMLElement-hidden--e05d93454f.md)
  - : A string or boolean value reflecting the value of the element's [`hidden`](../web-html/Web-HTML-Reference-Global_attributes-hidden--c03c0dd4bf.md) attribute.
- [HTMLElement.inert](Web-API-HTMLElement-inert--3a4ac21d18.md)
  - : A boolean value indicating whether the user agent must act as though the given node is absent for the purposes of user interaction events, in-page text searches ("find in page"), and text selection.
- [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md)
  - : Represents the rendered text content of a node and its descendants.
    As a getter, it approximates the text the user would get if they highlighted the contents of the element with the cursor and then copied it to the clipboard.
    As a setter, it replaces the content inside the selected element, converting any line breaks into [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md) elements.
- [HTMLElement.inputMode](Web-API-HTMLElement-inputMode--631135c65b.md)
  - : A string value reflecting the value of the element's [`inputmode`](../web-html/Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md) attribute.
- [HTMLElement.isContentEditable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/isContentEditable) *[read-only]*
  - : Returns a boolean value indicating whether or not the content of the element can be edited.
- [HTMLElement.lang](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/lang)
  - : A string representing the language of an element's attributes, text, and element contents.
- [HTMLElement.nonce](Web-API-HTMLElement-nonce--2eac389153.md)
  - : Returns the cryptographic number used once that is used by Content Security Policy to determine whether a given fetch will be allowed to proceed.
- [HTMLElement.offsetHeight](Web-API-HTMLElement-offsetHeight--703207bce1.md) *[read-only]*
  - : Returns a `double` containing the height of an element, relative to the layout.
- [HTMLElement.offsetLeft](Web-API-HTMLElement-offsetLeft--6d7c924a98.md) *[read-only]*
  - : Returns a `double`, the distance from this element's left border to its `offsetParent`'s left border.
- [HTMLElement.offsetParent](Web-API-HTMLElement-offsetParent--16aa972a6b.md) *[read-only]*
  - : An [Element](Web-API-Element--269bf6482f.md) that is the element from which all offset calculations are currently computed.
- [HTMLElement.offsetTop](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetTop) *[read-only]*
  - : Returns a `double`, the distance from this element's top border to its `offsetParent`'s top border.
- [HTMLElement.offsetWidth](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetWidth) *[read-only]*
  - : Returns a `double` containing the width of an element, relative to the layout.
- [HTMLElement.outerText](Web-API-HTMLElement-outerText--84baa70075.md)
  - : Represents the rendered text content of a node and its descendants.
    As a getter, it is the same as [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md) (it represents the rendered text content of an element and its descendants).
    As a setter, it replaces the selected node and its contents with the given value, converting any line breaks into [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md) elements.
- [HTMLElement.popover](Web-API-HTMLElement-popover--52e6c6a3d6.md)
  - : Gets and sets an element's popover state via JavaScript (`"auto"`, `"hint"`, or `"manual"`), and can be used for feature detection. Reflects the value of the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) global HTML attribute.
- [HTMLElement.spellcheck](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/spellcheck)
  - : A boolean value that controls the [spell-checking](../web-html/Web-HTML-Reference-Global_attributes-spellcheck--d42e0e4764.md) hint. It is available on all HTML elements, though it doesn't affect all of them.
- [HTMLElement.style](Web-API-HTMLElement-style--e3fa4f3b49.md)
  - : A [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) representing the declarations of the element's [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) attribute.
- [HTMLElement.tabIndex](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/tabIndex)
  - : A `long` representing the position of the element in the tabbing order.
- [HTMLElement.title](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/title)
  - : A string containing the text that appears in a popup box when mouse is over the element.
- [HTMLElement.translate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/translate)
  - : A boolean value representing the translation.
- [HTMLElement.virtualKeyboardPolicy](Web-API-HTMLElement-virtualKeyboardPolicy--f2053d719c.md) *[experimental]*
  - : A string indicating the on-screen virtual keyboard behavior on devices such as tablets, mobile phones, or other devices where a hardware keyboard may not be available, if the element's content is editable (for example, it is an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element, or an element with the [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute set).
- [HTMLElement.writingSuggestions](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/writingSuggestions)
  - : A string indicating if browser-provided writing suggestions should be enabled under the scope of the element or not.

## Instance methods

_Also inherits methods from its parent, [Element](Web-API-Element--269bf6482f.md)._

- [HTMLElement.attachInternals()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/attachInternals)
  - : Returns an [ElementInternals](Web-API-ElementInternals--16e3c71127.md) object, and enables a custom element to participate in HTML forms.
- [HTMLElement.blur()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/blur)
  - : Removes keyboard focus from the currently focused element.
- [HTMLElement.click()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/click)
  - : Sends a mouse click event to the element.
- [HTMLElement.focus()](Web-API-HTMLElement-focus--c4cbbd2780.md)
  - : Makes the element the current keyboard focus.
- [HTMLElement.hidePopover()](Web-API-HTMLElement-hidePopover--735bc09ab5.md)
  - : Hides a popover element by removing it from the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer) and styling it with `display: none`.
- [HTMLElement.showPopover()](Web-API-HTMLElement-showPopover--9377b18059.md)
  - : Shows a popover element by adding it to the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer) and removing `display: none;` from its styles.
- [HTMLElement.togglePopover()](Web-API-HTMLElement-togglePopover--636d3c3c92.md)
  - : Toggles a popover element between the hidden and showing states.

## Events

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

_Also, inherits events from its parent, [Element](Web-API-Element--269bf6482f.md)._

- [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md)
  - : Fired when the `value` of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element has been changed and committed by the user. Unlike the [input](Web-API-Element-input_event--250b05ab6d.md) event, the `change` event is not necessarily fired for each alteration to an element's `value`.
- [command](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/command_event)
  - : Fires on an element that is controlled via a [button](Web-API-HTMLButtonElement--784a9da456.md) with valid [commandForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/commandForElement) and [command](Web-API-HTMLButtonElement-command--f92a6592cc.md) values, whenever the button is interacted with (e.g., it is clicked).
- [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event)
  - : Fired when a resource failed to load, or can't be used.
- [load](Web-API-HTMLElement-load_event--984fb0bc41.md)
  - : Fires for elements containing a resource when the resource has successfully loaded.

### Drag & drop events

- [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md)
  - : This event is fired repeatedly when an element or text selection is being dragged. The firing frequency depends on the browser, operating system, and pointer movement; do not rely on a fixed interval.
- [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event)
  - : This event is fired when a drag operation is being ended (by releasing a mouse button or hitting the escape key).
- [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md)
  - : This event is fired when a dragged element or text selection enters a valid drop target.
- [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md)
  - : This event is fired when a dragged element or text selection leaves a valid drop target.
- [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md)
  - : This event is fired repeatedly while an element or text selection is being dragged over a potential drop target. The firing frequency depends on the browser, operating system, and pointer movement; do not rely on a fixed interval.
- [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event)
  - : This event is fired when the user starts dragging an element or text selection.
- [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md)
  - : This event is fired when an element or text selection is dropped on a valid drop target.

### Interest invoker events

- [interest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/interest_event) *[experimental]* [Upstream template: non-standard_inline]
  - : Fired on the target element of an [interest invoker](Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) when interest is shown, allowing code to be run in response.
- [loseinterest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/loseinterest_event) *[experimental]* [Upstream template: non-standard_inline]
  - : Fired on the target element of an interest invoker when interest is lost, allowing code to be run in response.

### Toggle events

- [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md)
  - : Fired when the element is a [popover](Web-API-Popover_API--416c138a35.md) or [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md), before it is hidden or shown.
- [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md)
  - : Fired when the element is a [popover](Web-API-Popover_API--416c138a35.md), [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md), or [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) element, just after it is hidden or shown.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement)

## See also

- [Element](Web-API-Element--269bf6482f.md)
