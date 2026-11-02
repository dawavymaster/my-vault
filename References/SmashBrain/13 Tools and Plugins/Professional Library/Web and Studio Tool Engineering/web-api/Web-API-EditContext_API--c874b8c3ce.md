---
title: MDN — EditContext API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EditContext_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3c327e0e041b7c0610c1252a43866e673eb2849b26c8ded626dd425ae6f01807
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1051
upstream_status:
- experimental
---

# MDN — EditContext API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EditContext](Web-API-EditContext--f8c8ebdf32.md) · [Using the EditContext API](Web-API-EditContext_API-Guide--28b4ed3696.md) · [Event](Web-API-Event--dafe6b375e.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: editContext property](Web-API-HTMLElement-editContext--78576f21e4.md) · [TextFormat](Web-API-TextFormat--575a6fe0d7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EditContext_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.EditContext`

## Reference text

[MDN DefaultAPISidebar — EditContext API](https://developer.mozilla.org/en-US/docs/Web/API/EditContext_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/EditContext_API)

The **EditContext API** can be used to build rich text editors on the web that support advanced text input experiences, such as [Input Method Editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20Method%20Editor) (IME) composition, emoji picker, or any other platform-specific editing-related UI surfaces.

With the EditContext API, you get the flexibility to render your own editable text region using any technology you want.

## Concept

Multiple actors are involved when entering text in an editable region of an application:

- **User**
  - : The user provides the text by means of an input method: a keyboard, mouse, voice, or other input method.
- **Input method software**
  - : The input method software converts the user's input into text. For example, this could be an [Input Method Editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20Method%20Editor) (IME) that converts keystrokes from a standard keyboard into Japanese, Chinese, or Korean characters.
- **OS text input service**
  - : The text input service of the operating system acts as a link between the input method software and the application.
- **Application text edit context**
  - : The application text edit context provides a state of the text being edited. The state contains information such as the text itself, the current selection, the location of the text in the app's UI.
- **Application editable region**
  - : The application editable region is the UI element of the application that displays the text.

While the three first actors are provided by the operating system, the application is responsible for providing the editable region and the text edit context.

On the web, editable regions are often [`<textarea>`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements, [`<input>`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements, or elements with the [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute set to `true`. For these elements, the browser automatically provides the text edit context, and web authors are not required to write any code to support text input.

### Creating custom editable regions

Web authors can also create custom editable regions using the EditContext API. For example, a web author could create a rich text editor using a [`<canvas>`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element to render the text. In this case, the web author needs to write code to support text input.

### Author's responsibilities

If you decide to implement your own editable region, whether it draws text into a `<canvas>` or renders it into a series of DOM elements, you are responsible for providing the things that the browser would normally provide for you if you were using a `<textarea>` instead. This includes:

- Rendering the text.
- Rendering the selection (if you build your editable region with DOM elements instead of a `<canvas>`, the browser does render the selection for you).
- Letting the OS text input service know when the selection changes.
- Letting the OS text input service know where the text is located in the UI, so the input method software can display the IME composition window in the correct location.
- Applying certain text formats when the user is composing text within the IME composition window.

In return, the EditContext API makes the DOM element you choose editable and part of the document's focus order. In addition, the EditContext API also provides information about the state of the text being edited, which allows you to render it in a custom way. The information provided to you includes:

- The current text content.
- The current selection.
- Whether IME composition is in progress, and whether text formats need to be applied.

### Accessibility

If you use the EditContext API with a `<canvas>` element, make sure to also make the text accessible to assistive technology. Screen readers can't read the text in a `<canvas>` element. For example, you could maintain a separate view of the text in an offscreen DOM element that's presented to screen readers.

### Basic usage

To use the EditContext API, you need to create an instance of the [EditContext](Web-API-EditContext--f8c8ebdf32.md) interface, and then attach it to the DOM element you want to make editable by using the [editContext](Web-API-HTMLElement-editContext--78576f21e4.md) property. The DOM element can be any element, including a `<div>` or a `<canvas>` element.

```html
<canvas id="editor-canvas"></canvas>
```

```js-nolint
const canvas = document.getElementById("editor-canvas");
const editContext = new EditContext();
canvas.editContext = editContext;
```

An `EditContext` instance can only be attached to one DOM element at a time.

Attaching an `EditContext` instance to a DOM element makes the element focusable, as part of the document's focus order. The user can enter text into the element using the input method of their choice, and you can use event fired by the `EditContext` instance to render the text and selection.

### Model and view architecture

When using the EditContext API, it helps to build your editing experience as a model and view architecture.

The `EditContext` instance represents the model of your editable region. Its internal state gets updated when text input is received, and when the selection changes.

You can then render the text and selection in the view, using the information provided by the `EditContext` instance, however your view doesn't need to match the model exactly. You're free to render the text in any way you want.

## Interfaces

- [EditContext](Web-API-EditContext--f8c8ebdf32.md) *[experimental]*
  - : The `EditContext` interface is a JavaScript reflection of the text edit context that's normally provided transparently by the browser when using standard editable regions such as `textarea`. `EditContext` provides the state of the text being edited, with information such as the text itself, the current selection, or the location of the text in the app's UI.
- [TextFormat](Web-API-TextFormat--575a6fe0d7.md) *[experimental]*
  - : The `TextFormat` interface is used to represent certain formats that should be applied to text ranges when the user is composing text within the IME composition window.
- [TextUpdateEvent](Web-API-TextUpdateEvent--422b2d3e86.md) *[experimental]*
  - : The `TextUpdateEvent` interface is a [DOM event](Web-API-Event--dafe6b375e.md) that represents a text or selection update in an editable text region that's attached to an [EditContext](Web-API-EditContext--f8c8ebdf32.md) instance.
- [TextFormatUpdateEvent](https://developer.mozilla.org/en-US/docs/Web/API/TextFormatUpdateEvent) *[experimental]*
  - : The `TextFormatUpdateEvent` interface is a [DOM event](Web-API-Event--dafe6b375e.md) that represents a list of text formats that an [Input Method Editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20Method%20Editor) (IME) window wants to apply to the text being composed in an editable region that's attached to an [EditContext](Web-API-EditContext--f8c8ebdf32.md) instance.
- [CharacterBoundsUpdateEvent](https://developer.mozilla.org/en-US/docs/Web/API/CharacterBoundsUpdateEvent) *[experimental]*
  - : The `CharacterBoundsUpdateEvent` interface is a [DOM event](Web-API-Event--dafe6b375e.md) that represents a request from the operating system to know the bounds of certain characters within an editable region that's attached to an [EditContext](Web-API-EditContext--f8c8ebdf32.md) instance.

## Extensions to other interfaces

- [HTMLElement.editContext](Web-API-HTMLElement-editContext--78576f21e4.md) *[experimental]*
  - : The `editContext` property of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface gets and sets an element's associated [EditContext](Web-API-EditContext--f8c8ebdf32.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext_API)

## See also

- [Using the EditContext API](Web-API-EditContext_API-Guide--28b4ed3696.md)
