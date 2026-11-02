---
title: MDN — CSS basic user interface
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Basic_user_interface
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a5298b6ef94efd8c2397394b1555052af455a834f7ded592a8e1751e03adfd8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 361
---

# MDN — CSS basic user interface

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [Advanced form styling](../learn_web_development/Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md) · [`accent-color` CSS property](Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md) · [`appearance` CSS property](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) · [`caret` CSS property](Web-CSS-Reference-Properties-caret--a7cf554199.md) · [`caret-animation` CSS property](Web-CSS-Reference-Properties-caret-animation--b81d86a42f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Basic_user_interface) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/basic_user_interface/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/basic_user_interface/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-ui-3/', 'https://drafts.csswg.org/css-ui/']`

## Reference text

The **CSS basic user interface** module allows you to define the rendering and functionality of features related to the user interface, including outline properties, visual feedback for pointing devices and keyboards, and modifying the default appearance of UI widgets.

Basic user interface properties can be used to improve user experience and accessibility by providing visual cues to elements that are being interacted with, including styling mouse cursors and keyboard directional focus navigation, and styling caret cursors when an editable element has focus. The module includes features for providing outlines to focused (or unfocused) elements without impacting an element's [box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) dimensions and styling. This UI module also enables the styling of user interface controls.

## Basic user interface in action

To view how basic user interface properties can alter the appearance of UI features, interact with the elements in this sample. Note that some features in this sample improve usability while others harm user experience.

```html hidden live-sample___basicUI
<div><span contenteditable>Edit this text </span></div>
<fieldset>
  <legend>Play with these fake form controls</legend>
  <input type="checkbox" id="check" />
  <input type="radio" name="a" />
  <input type="radio" name="a" />
  <input type="range" />
  <progress></progress>
</fieldset>
<fieldset>
  <legend>Be careful not to ruin usability: try resizing these.</legend>
  <textarea>
  cursor: wait;
  </textarea>
  <textarea>
  resize: none;
  </textarea>
  <textarea>
  pointer-events: none;
  </textarea>
</fieldset>
```

```css hidden live-sample___basicUI
body {
  font-family: sans-serif;
  font-size: 1.25rem;
}
[contenteditable] {
  cursor: copy;
  caret-color: magenta;
  border: 1px solid #cccccc;
}
:focus {
  outline: dashed magenta 3px;
  outline-offset: 10px;
}
* {
  accent-color: magenta;
}
div,
fieldset {
  margin: 20px;
}
textarea:nth-of-type(1) {
  cursor: wait;
}
textarea:nth-of-type(2) {
  resize: none;
}
textarea:nth-of-type(3) {
  pointer-events: none;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Basic_user_interface)

The CSS [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md) and [outline-offset](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-offset) properties were used to provide feedback to users on which element currently has focus. An [accent-color](Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md) provides a theme color to all the form controls. The caret that appears when the text is edited has the same color thanks to the [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md) property. These can all be considered UI improvements.

Some features harm usability. The [cursor](Web-CSS-Reference-Properties-cursor--b04630c553.md) property was used to change cursors from the browser default, which is confusing. The [resize](Web-CSS-Reference-Properties-resize--3ee7927915.md) property prevents the second [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) from being resizable while the [pointer-events](Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) property prevents the third `<textarea>` from receiving click events. It is still focusable using the keyboard.

Click "Play" in the example above to see or edit the code for the animation in the MDN Playground.

## Reference

### Properties

- [accent-color](Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md)
- [appearance](Web-CSS-Reference-Properties-appearance--57c927fd1b.md)
- [caret-animation](Web-CSS-Reference-Properties-caret-animation--b81d86a42f.md)
- [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md)
- [caret-shape](Web-CSS-Reference-Properties-caret-shape--6242b9972e.md)
- [cursor](Web-CSS-Reference-Properties-cursor--b04630c553.md)
- [interest-delay](Web-CSS-Reference-Properties-interest-delay--ba11187246.md), shorthand for:
  - [interest-delay-start](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md)
  - [interest-delay-end](Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md)
- [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md), shorthand for:
  - [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md)
  - [outline-style](Web-CSS-Reference-Properties-outline-style--90654d8de8.md)
  - [outline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-width)
- [outline-offset](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-offset)
- [pointer-events](Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md)
- [resize](Web-CSS-Reference-Properties-resize--3ee7927915.md)
- [user-select](Web-CSS-Reference-Properties-user-select--7bc5a7e0da.md)

The CSS basic user interface module also defines the [caret](Web-CSS-Reference-Properties-caret--a7cf554199.md), `nav-down`, `nav-left`, `nav-right`, and `nav-up` properties. Currently, no browsers support these features.

## Guides

- [Learn forms: advanced form styling](../learn_web_development/Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md)
  - : Explains how [appearance](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) can be used to style form controls.

## Related concepts

- CSS [cursor](Web-CSS-Reference-Properties-cursor--b04630c553.md) property
- SVG [`cursor`](../web-svg/Web-SVG-Reference-Attribute-cursor--e9313f1126.md) attribute
- CSS [:focus](Web-CSS-Reference-Selectors--focus--326e3930ee.md), [:focus-within](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-within), and [:focus-visible](Web-CSS-Reference-Selectors--focus-visible--37f8f78042.md) pseudoclasses
- [CaretPosition](https://developer.mozilla.org/en-US/docs/Web/API/CaretPosition) Interface

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Basic_user_interface)

## See also

- [Tips for Designing Useful and Usable Focus Indicators](https://www.deque.com/blog/give-site-focus-tips-designing-usable-focus-indicators/) (2016)
