---
title: MDN — Global attributes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c263885811e37d24864d04df90ab2d0cf361da7bd7366fe5ed30b27b4e25a6fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3201
---

# MDN — Global attributes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Document: getElementsByClassName() method](../web-api/Web-API-Document-getElementsByClassName--cd9408fc37.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: animationcancel event](../web-api/Web-API-Element-animationcancel_event--0fea83ee35.md) · [Element: auxclick event](../web-api/Web-API-Element-auxclick_event--7020df6a04.md) · [Element: beforeinput event](../web-api/Web-API-Element-beforeinput_event--12027d4ebf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- browser-compat: `html.global_attributes`

## Reference text

**Global attributes** are attributes common to all HTML elements; they can be used on all elements, though they may have no effect on some elements.

Global attributes may be specified on all [HTML elements](Web-HTML-Reference-Elements--6f3a470c29.md), _even those not specified in the standard_. That means that any non-standard elements must still permit these attributes, even though using those elements means that the document is no longer HTML5-compliant. For example, HTML5-compliant browsers hide content marked as `<foo hidden>…</foo>`, even though `<foo>` is not a valid HTML element.

In addition to the basic HTML global attributes, the following global attributes also exist:

- `xml:lang` and `xml:base` — these are inherited from the XHTML specifications and deprecated, but kept for compatibility purposes.
- The ARIA [`role`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) attribute and the multiple [`aria-*`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md) states and properties, used for ensuring accessibility.
- The [event handler attributes](#list_of_global_event_handler_attributes) listed below.

## List of global attributes

- [`accesskey`](Web-HTML-Reference-Global_attributes-accesskey--d52e2e4dca.md)
  - : Provides a hint for generating a keyboard shortcut for the current element. This attribute consists of a space-separated list of characters. The browser should use the first one that exists on the computer keyboard layout.
- [`anchor`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/anchor) [Upstream template: non-standard_inline]
  - : Associates a positioned element with an anchor element. The attribute's value is the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) value of the element you want to anchor the positioned element to. The element can then be positioned [using CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md).
- [`autocapitalize`](Web-HTML-Reference-Global_attributes-autocapitalize--e7be1c530e.md)
  - : Controls whether inputted text is automatically capitalized and, if so, in what manner.
- [`autocorrect`](Web-HTML-Reference-Global_attributes-autocorrect--fae471d592.md)
  - : Controls whether input text is automatically corrected for spelling errors.
    This can be applied to elements that have editable text except for [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements with the attribute: [`type="password"`](Web-HTML-Reference-Elements-input-password--27217395f4.md), [`type="email"`](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md), or [`type="url"`](Web-HTML-Reference-Elements-input-url--05e02f204a.md).
- [`autofocus`](Web-HTML-Reference-Global_attributes-autofocus--f795b457e4.md)
  - : Indicates that an element is to be focused on page load, or as soon as the [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) it is part of is displayed. This attribute is a boolean, initially false.
- [`class`](Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md)
  - : A space-separated list of the classes of the element. Classes allow CSS and JavaScript to select and access specific elements via the [class selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors) or functions like the method [Document.getElementsByClassName()](../web-api/Web-API-Document-getElementsByClassName--cd9408fc37.md).
- [`contenteditable`](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md)
  - : An [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute indicating if the element should be editable by the user. If so, the browser modifies its widget to allow editing. The attribute must take one of the following values:
    - `true` or the _empty string_, which indicates that the element must be editable;
    - `false`, which indicates that the element must not be editable.
    - `plaintext-only`, which indicates the element's raw text is editable, but rich text formatting is disabled.

- [`data-*`](Web-HTML-Reference-Global_attributes-data--7e27deb45f.md)
  - : Forms a class of attributes, called custom data attributes, that allow proprietary information to be exchanged between the [HTML](Web-HTML--861c0fcac6.md) and its [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) representation that may be used by scripts. All such custom data are available via the [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) interface of the element the attribute is set on. The [HTMLElement.dataset](../web-api/Web-API-HTMLElement-dataset--6e32cb62fe.md) property gives access to them.
- [`dir`](Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md)
  - : An enumerated attribute indicating the directionality of the element's text. It can have the following values:
    - `ltr`, which means _left to right_ and is to be used for languages that are written from the left to the right (like English);
    - `rtl`, which means _right to left_ and is to be used for languages that are written from the right to the left (like Arabic);
    - `auto`, which lets the user agent decide. It uses a basic algorithm as it parses the characters inside the element until it finds a character with a strong directionality, then it applies that directionality to the whole element.

- [`draggable`](Web-HTML-Reference-Global_attributes-draggable--3a9c3fe2f7.md)
  - : An enumerated attribute indicating whether the element can be dragged, using the [Drag and Drop API](../web-api/Web-API-HTML_Drag_and_Drop_API--71be6696d2.md). It can have the following values:
    - `true`, which indicates that the element may be dragged
    - `false`, which indicates that the element may not be dragged.

- [`enterkeyhint`](Web-HTML-Reference-Global_attributes-enterkeyhint--b574e90f7a.md)
  - : Hints what action label (or icon) to present for the enter key on virtual keyboards.
- [`exportparts`](Web-HTML-Reference-Global_attributes-exportparts--2d868fc194.md)
  - : Used to transitively export shadow parts from a nested shadow tree into a containing light tree.
- [`headingoffset`](Web-HTML-Reference-Global_attributes-headingoffset--b7ffbd2ada.md) *[experimental]*
  - : Increases the computed heading level of the [heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) inside the element, without changing the elements used to write them.
- [`headingreset`](Web-HTML-Reference-Global_attributes-headingreset--d0b526e43d.md) *[experimental]*
  - : A boolean attribute that stops the `headingoffset` values of ancestor elements from applying to the headings inside the element.
- [`hidden`](Web-HTML-Reference-Global_attributes-hidden--c03c0dd4bf.md)
  - : An enumerated attribute indicating that the element is not yet, or is no longer, _relevant_. For example, it can be used to hide elements of the page that can't be used until the login process has been completed. The browser won't render such elements. This attribute must not be used to hide content that could legitimately be shown.
- [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md)
  - : Defines a unique identifier (ID) which must be unique in the whole document. Its purpose is to identify the element when linking (using a fragment identifier), scripting, or styling (with CSS).
- [`inert`](Web-HTML-Reference-Global_attributes-inert--6c86944128.md)
  - : A boolean value that makes the browser disregard user input events for the element. Useful when click events are present.
- [`inputmode`](Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md)
  - : Provides a hint to browsers about the type of virtual keyboard configuration to use when editing this element or its contents. Used primarily on [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements, but is usable on any element while in [`contenteditable`](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) mode.
- [`is`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/is)
  - : Allows you to specify that a standard HTML element should behave like a registered customized built-in element (see [Using custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md) for more details).

> [!NOTE]
> The `item*` attributes are part of the [WHATWG HTML Microdata feature](https://html.spec.whatwg.org/multipage/microdata.html#microdata).

- [`itemid`](Web-HTML-Reference-Global_attributes-itemid--4afab28e78.md)
  - : The unique, global identifier of an item.
- [`itemprop`](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md)
  - : Used to add properties to an item. Every HTML element may have an `itemprop` attribute specified, where an `itemprop` consists of a name and value pair.
- [`itemref`](Web-HTML-Reference-Global_attributes-itemref--b78238d109.md)
  - : Properties that are not descendants of an element with the `itemscope` attribute can be associated with the item using an `itemref`. It provides a list of element ids (not `itemid`s) with additional properties elsewhere in the document.
- [`itemscope`](Web-HTML-Reference-Global_attributes-itemscope--03ae6e986c.md)
  - : `itemscope` (usually) works along with [`itemtype`](Web-HTML-Reference-Global_attributes-itemtype--07e82adc67.md) to specify that the HTML contained in a block is about a particular item. `itemscope` creates the Item and defines the scope of the `itemtype` associated with it. `itemtype` is a valid URL of a vocabulary (such as [schema.org](https://schema.org/)) that describes the item and its properties context.
- [`itemtype`](Web-HTML-Reference-Global_attributes-itemtype--07e82adc67.md)
  - : Specifies the URL of the vocabulary that will be used to define `itemprop`s (item properties) in the data structure. [`itemscope`](Web-HTML-Reference-Global_attributes-itemscope--03ae6e986c.md) is used to set the scope of where in the data structure the vocabulary set by `itemtype` will be active.
- [`lang`](Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md)
  - : Helps define the language of an element: the language that non-editable elements are in, or the language that editable elements should be written in by the user. The attribute should contain a valid [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag). `xml:lang` has priority over it.
- [`nonce`](Web-HTML-Reference-Global_attributes-nonce--63488450aa.md)
  - : A cryptographic [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) ("number used once") which can be used by [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) to determine whether or not a given fetch will be allowed to proceed.
- [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part)
  - : A space-separated list of the part names of the element. Part names allows CSS to select and style specific elements in a shadow tree via the [::part](../web-css/Web-CSS-Reference-Selectors--part--625ff4ec86.md) pseudo-element.
- [`popover`](Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md)
  - : Used to designate an element as a popover element (see [Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API)). Popover elements are hidden via `display: none` until opened via an invoking/control element (i.e., a `<button>` or `<input type="button">` with a [`popovertarget`](Web-HTML-Reference-Elements-button--7f37a65258.md) attribute) or a [HTMLElement.showPopover()](../web-api/Web-API-HTMLElement-showPopover--9377b18059.md) call.
- [`role`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)
  - : Roles define the semantic meaning of content, allowing screen readers and other tools to present and support interaction with an object in a way that is consistent with user expectations of that type of object. `roles` are added to HTML elements using `role="role_type"`, where `role_type` is the name of a role in the ARIA specification.
- [`slot`](Web-HTML-Reference-Global_attributes-slot--957543d162.md)
  - : Assigns a slot in a [shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) shadow tree to an element: An element with a `slot` attribute is assigned to the slot created by the [slot](Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element whose [`name`](Web-HTML-Reference-Elements-slot--1bd9bf8307.md) attribute's value matches that `slot` attribute's value.
- [`spellcheck`](Web-HTML-Reference-Global_attributes-spellcheck--d42e0e4764.md)
  - : An enumerated attribute defines whether the element may be checked for spelling errors. It may have the following values:
    - empty string or `true`, which indicates that the element should be, if possible, checked for spelling errors;
    - `false`, which indicates that the element should not be checked for spelling errors.

- [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style)
  - : Contains [CSS](../web-css/Web-CSS--2f6ea8623d.md) styling declarations to be applied to the element. Note that it is recommended for styles to be defined in a separate file or files. This attribute and the [style](Web-HTML-Reference-Elements-style--95c6887f65.md) element have mainly the purpose of allowing for quick styling, for example for testing purposes.
- [`tabindex`](Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md)
  - : An integer attribute indicating if the element can take input focus (is _focusable_), if it should participate to sequential keyboard navigation, and if so, at what position. It can take several values:
    - a _negative value_ means that the element should be focusable, but should not be reachable via sequential keyboard navigation;
    - `0` means that the element should be focusable and reachable via sequential keyboard navigation, but its relative order is defined by the platform convention;
    - a _positive value_ means that the element should be focusable and reachable via sequential keyboard navigation; the order in which the elements are focused is the increasing value of the [`tabindex`](Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md). If several elements share the same tabindex, their relative order follows their relative positions in the document.

- [`title`](Web-HTML-Reference-Global_attributes-title--47469b3d06.md)
  - : Contains a text representing advisory information related to the element it belongs to. Such information can typically, but not necessarily, be presented to the user as a tooltip.
- [`translate`](Web-HTML-Reference-Global_attributes-translate--0da16d885a.md)
  - : An enumerated attribute that is used to specify whether an element's attribute values and the values of its [Text](../web-api/Web-API-Text--2792566aeb.md) node children are to be translated when the page is localized, or whether to leave them unchanged. It can have the following values:
    - empty string or `yes`, which indicates that the element will be translated.
    - `no`, which indicates that the element will not be translated.

- [`virtualkeyboardpolicy`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/virtualkeyboardpolicy) *[experimental]*
  - : An [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute used to control the on-screen virtual keyboard behavior on devices such as tablets, mobile phones, or other devices where a hardware keyboard may not be available for elements that its content is editable (for example, it is an [input](Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element, or an element with the [`contenteditable`](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute set).
    - `auto` or an _empty string_, which automatically shows the virtual keyboard when the element is focused or tapped.
    - `manual`, which decouples focus and tap on the element from the virtual keyboard's state.

- [`writingsuggestions`](Web-HTML-Reference-Global_attributes-writingsuggestions--edb0ff96e5.md)
  - : An [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute indicating if browser-provided writing suggestions should be enabled under the scope of the element or not.
    - `false`, which disables the browser's writing suggestions.
    - `true` or an _empty string_, which enables writing suggestions.

## List of global event handler attributes

HTML event handler attributes are discouraged; see [HTML attribute reference](Web-HTML-Reference-Attributes--abac20c47e.md) for how they work.

While the attributes listed below apply to all elements, they are not useful on all elements. For example, `onvolumechange` HTML attribute is accepted by all elements and attaches an event listener for `volumechange`, but only media elements will ever receive a `volumechange` event fired by the browser. For other elements, you can only use [EventTarget.dispatchEvent()](../web-api/Web-API-EventTarget-dispatchEvent--82a8fc5a77.md) to manually dispatch one. [Some attributes](Web-HTML-Reference-Elements-body--4ad1ad4015.md) can be specified on [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), but they would instead listen to events on `window`.

- [`onabort`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/abort_event)
- [`onanimationcancel`](../web-api/Web-API-Element-animationcancel_event--0fea83ee35.md)
- [`onanimationend`](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationend_event)
- [`onanimationiteration`](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationiteration_event)
- [`onanimationstart`](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationstart_event)
- [`onauxclick`](../web-api/Web-API-Element-auxclick_event--7020df6a04.md)
- [`onbeforeinput`](../web-api/Web-API-Element-beforeinput_event--12027d4ebf.md)
- [`onbeforematch`](../web-api/Web-API-Element-beforematch_event--46add40223.md)
- [`onbeforetoggle`](../web-api/Web-API-HTMLElement-beforetoggle_event--4c603a107e.md)
- [`onblur`](../web-api/Web-API-Element-blur_event--6ff9d8d26b.md)
- [`oncancel`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/cancel_event)
- [`oncanplay`](../web-api/Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md)
- [`oncanplaythrough`](../web-api/Web-API-HTMLMediaElement-canplaythrough_event--534907153e.md)
- [`onchange`](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md)
- [`onclick`](../web-api/Web-API-Element-click_event--d744aafd10.md)
- [`onclose`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event)
- [`oncommand`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/command_event)
- [`oncontentvisibilityautostatechange`](../web-api/Web-API-Element-contentvisibilityautostatechange_event--f092dccbe4.md)
- [`oncontextlost`](../web-api/Web-API-HTMLCanvasElement-contextlost_event--9ee1931aca.md)
- [`oncontextmenu`](../web-api/Web-API-Element-contextmenu_event--ab532fbd05.md)
- [`oncontextrestored`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextrestored_event)
- [`oncopy`](../web-api/Web-API-Element-copy_event--b579bdcbbe.md)
- [`oncuechange`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTrackElement/cuechange_event)
- [`oncut`](../web-api/Web-API-Element-cut_event--3d7cac706c.md)
- [`ondblclick`](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
- [`ondrag`](../web-api/Web-API-HTMLElement-drag_event--8f8d16b85d.md)
- [`ondragend`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event)
- [`ondragenter`](../web-api/Web-API-HTMLElement-dragenter_event--1a0f1e906d.md)
- [`ondragleave`](../web-api/Web-API-HTMLElement-dragleave_event--9ccc71110b.md)
- [`ondragover`](../web-api/Web-API-HTMLElement-dragover_event--51bb05bbd2.md)
- [`ondragstart`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event)
- [`ondrop`](../web-api/Web-API-HTMLElement-drop_event--1f422d5a9a.md)
- [`ondurationchange`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/durationchange_event)
- [`onemptied`](../web-api/Web-API-HTMLMediaElement-emptied_event--cf3901fa21.md)
- [`onended`](../web-api/Web-API-HTMLMediaElement-ended_event--ad97f45207.md)
- [`onerror`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event)
- [`onfocus`](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event)
- [`onfocusin`](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusin_event)
- [`onfocusout`](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusout_event)
- [`onformdata`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/formdata_event)
- [`onfullscreenchange`](../web-api/Web-API-Element-fullscreenchange_event--126e930cea.md)
- [`onfullscreenerror`](https://developer.mozilla.org/en-US/docs/Web/API/Element/fullscreenerror_event)
- [`ongesturechange`](https://developer.mozilla.org/en-US/docs/Web/API/Element/gesturechange_event) [Upstream template: non-standard_inline]
- [`ongestureend`](https://developer.mozilla.org/en-US/docs/Web/API/Element/gestureend_event) [Upstream template: non-standard_inline]
- [`ongesturestart`](https://developer.mozilla.org/en-US/docs/Web/API/Element/gesturestart_event) [Upstream template: non-standard_inline]
- [`ongotpointercapture`](https://developer.mozilla.org/en-US/docs/Web/API/Element/gotpointercapture_event)
- [`oninput`](../web-api/Web-API-Element-input_event--250b05ab6d.md)
- [`oninvalid`](../web-api/Web-API-HTMLInputElement-invalid_event--fb00159f38.md)
- [`onkeydown`](../web-api/Web-API-Element-keydown_event--7523c4fd47.md)
- [`onkeypress`](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event) *[deprecated]*
- [`onkeyup`](../web-api/Web-API-Element-keyup_event--239c5a6572.md)
- [`onload`](../web-api/Web-API-HTMLElement-load_event--984fb0bc41.md)
- [`onloadeddata`](../web-api/Web-API-HTMLMediaElement-loadeddata_event--a66056d103.md)
- [`onloadedmetadata`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event)
- [`onloadstart`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadstart_event)
- [`onlostpointercapture`](https://developer.mozilla.org/en-US/docs/Web/API/Element/lostpointercapture_event)
- [`onmousedown`](../web-api/Web-API-Element-mousedown_event--83f9e3e2e2.md)
- [`onmouseenter`](../web-api/Web-API-Element-mouseenter_event--810d951d8f.md)
- [`onmouseleave`](../web-api/Web-API-Element-mouseleave_event--1ecb9a2bd3.md)
- [`onmousemove`](../web-api/Web-API-Element-mousemove_event--91b7a9afc4.md)
- [`onmouseout`](../web-api/Web-API-Element-mouseout_event--32527dfa98.md)
- [`onmouseover`](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)
- [`onmouseup`](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
- [`onmousewheel`](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousewheel_event) *[deprecated]* [Upstream template: non-standard_inline]
- [`onpaste`](../web-api/Web-API-Element-paste_event--3cf3d98454.md)
- [`onpause`](../web-api/Web-API-HTMLMediaElement-pause_event--860dcc798f.md)
- [`onplay`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play_event)
- [`onplaying`](../web-api/Web-API-HTMLMediaElement-playing_event--35065d55ac.md)
- [`onpointercancel`](../web-api/Web-API-Element-pointercancel_event--a6a629fcce.md)
- [`onpointerdown`](../web-api/Web-API-Element-pointerdown_event--c56a6068bc.md)
- [`onpointerenter`](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerenter_event)
- [`onpointerleave`](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerleave_event)
- [`onpointermove`](../web-api/Web-API-Element-pointermove_event--ffd02d57ee.md)
- [`onpointerout`](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerout_event)
- [`onpointerover`](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerover_event)
- [`onpointerrawupdate`](../web-api/Web-API-Element-pointerrawupdate_event--8e84f868f8.md)
- [`onpointerup`](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event)
- [`onprogress`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/progress_event)
- [`onratechange`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/ratechange_event)
- [`onreset`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset_event)
- [`onresize`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/resize_event)
- [`onscroll`](../web-api/Web-API-Element-scroll_event--e0fdf572f6.md)
- [`onscrollend`](../web-api/Web-API-Element-scrollend_event--69da7c7414.md)
- [`onscrollsnapchange`](../web-api/Web-API-Element-scrollsnapchange_event--fe58395eb1.md) *[experimental]*
- [`onscrollsnapchanging`](../web-api/Web-API-Element-scrollsnapchanging_event--817be072fd.md) *[experimental]*
- [`onsecuritypolicyviolation`](../web-api/Web-API-Element-securitypolicyviolation_event--03997ae713.md)
- [`onseeked`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeked_event)
- [`onseeking`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeking_event)
- [`onselect`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select_event)
- [`onselectionchange`](../web-api/Web-API-HTMLInputElement-selectionchange_event--d32c1e811e.md)
- [`onselectstart`](https://developer.mozilla.org/en-US/docs/Web/API/Node/selectstart_event)
- [`onslotchange`](../web-api/Web-API-HTMLSlotElement-slotchange_event--2bd37bf471.md)
- [`onstalled`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/stalled_event)
- [`onsubmit`](../web-api/Web-API-HTMLFormElement-submit_event--1aa3eeed06.md)
- [`onsuspend`](../web-api/Web-API-HTMLMediaElement-suspend_event--cb78db597b.md)
- [`ontimeupdate`](../web-api/Web-API-HTMLMediaElement-timeupdate_event--f8a9417a17.md)
- [`ontoggle`](../web-api/Web-API-HTMLElement-toggle_event--dcf21abbcc.md)
- [`ontouchcancel`](../web-api/Web-API-Element-touchcancel_event--bff648eaa3.md)
- [`ontouchend`](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchend_event)
- [`ontouchmove`](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchmove_event)
- [`ontouchstart`](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event)
- [`ontransitioncancel`](../web-api/Web-API-Element-transitioncancel_event--34eb82872c.md)
- [`ontransitionend`](../web-api/Web-API-Element-transitionend_event--0c6ee4534b.md)
- [`ontransitionrun`](../web-api/Web-API-Element-transitionrun_event--222124034d.md)
- [`ontransitionstart`](../web-api/Web-API-Element-transitionstart_event--f1940a427d.md)
- [`onvolumechange`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volumechange_event)
- [`onwaiting`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waiting_event)
- [`onwebkitmouseforcechanged`](https://developer.mozilla.org/en-US/docs/Web/API/Element/webkitmouseforcechanged_event) [Upstream template: non-standard_inline]
- [`onwebkitmouseforcedown`](https://developer.mozilla.org/en-US/docs/Web/API/Element/webkitmouseforcedown_event) [Upstream template: non-standard_inline]
- [`onwebkitmouseforceup`](https://developer.mozilla.org/en-US/docs/Web/API/Element/webkitmouseforceup_event) [Upstream template: non-standard_inline]
- [`onwebkitmouseforcewillbegin`](https://developer.mozilla.org/en-US/docs/Web/API/Element/webkitmouseforcewillbegin_event) [Upstream template: non-standard_inline]
- [`onwheel`](../web-api/Web-API-Element-wheel_event--4e1097ed75.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes)

## See also

- [Element](../web-api/Web-API-Element--269bf6482f.md) interface that allows querying most global attributes.
