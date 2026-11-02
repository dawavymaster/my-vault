---
title: MDN — `<button>` HTML button element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 65a24f5ddaba6933975b89773d3d6ac8a958b5b84807f422c477fcb1834f173e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3553
---

# MDN — `<button>` HTML button element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md) · [What is accessibility?](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md) · [Dynamic scripting with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting--fd7e44438f.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/button/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/button/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.button`

## Reference text

The **`<button>`** [HTML](Web-HTML--861c0fcac6.md) element is an interactive element activated by a user with a mouse, keyboard, finger, voice command, or other assistive technology. Once activated, it then performs an action, such as submitting a [form](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) or opening a dialog.

By default, HTML buttons are presented in a style resembling the platform the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) runs on, but you can change buttons' appearance with [CSS](../web-css/Web-CSS--2f6ea8623d.md).

[MDN InteractiveExample — HTML Demo: &lt;button&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button)

```html interactive-example
<button class="favorite styled" type="button">Add to favorites</button>
```

```css interactive-example
.styled {
  border: 0;
  line-height: 2.5;
  padding: 0 20px;
  font-size: 1rem;
  text-align: center;
  color: white;
  text-shadow: 1px 1px 1px black;
  border-radius: 10px;
  background-color: tomato;
  background-image: linear-gradient(
    to top left,
    rgb(0 0 0 / 0.2),
    rgb(0 0 0 / 0.2) 30%,
    transparent
  );
  box-shadow:
    inset 2px 2px 3px rgb(255 255 255 / 0.6),
    inset -2px -2px 3px rgb(0 0 0 / 0.6);
}

.styled:hover {
  background-color: red;
}

.styled:active {
  box-shadow:
    inset -2px -2px 3px rgb(255 255 255 / 0.6),
    inset 2px 2px 3px rgb(0 0 0 / 0.6);
}
```

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `autofocus`
  - : This Boolean attribute specifies that the button should have input [focus](../web-api/Web-API-HTMLElement-focus--c4cbbd2780.md) when the page loads. **Only one element in a document can have this attribute.**

- `command`
  - : Specifies the action to be performed on an element being controlled by a control `<button>` specified via the `commandfor` attribute. The possible values are:
    - `"show-modal"`
      - : The button will show a [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) as modal. If the dialog is already modal, no action will be taken. This is a declarative equivalent of calling the [HTMLDialogElement.showModal()](../web-api/Web-API-HTMLDialogElement-showModal--120b4d756c.md) method on the `<dialog>` element.
    - `"close"`
      - : The button will close a [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element.
        If the dialog is already closed, no action will be taken.
        This is a declarative equivalent of calling the [HTMLDialogElement.close()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) method on the `<dialog>` element.
        When used with the `value` attribute, the button's value will be passed as the dialog's [returnValue](../web-api/Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) property.
    - `"request-close"`
      - : The button will trigger a [cancel](../web-api/Web-API-HTMLDialogElement-cancel_event--2e81d4d981.md) event on a [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element to request that the browser dismiss it, followed by a [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event) event.
        This differs from the `close` command in that authors can call [Event.preventDefault()](../web-api/Web-API-Event-preventDefault--09dc14c50e.md) on the `cancel` event to prevent the `<dialog>` from closing.
        If the dialog is already closed, no action will be taken.
        This is a declarative equivalent of calling the [HTMLDialogElement.requestClose()](../web-api/Web-API-HTMLDialogElement-requestClose--544ab169f2.md) method on the `<dialog>` element.
        When used with the button's `value` attribute, the value will be passed as the dialog's `returnValue` property.
    - `"show-popover"`
      - : The button will show a hidden popover. If you try to show an already showing popover, no action will be taken. See [Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API) for more details. This is equivalent to setting a value of `show` for the [`popovertargetaction`](#popovertargetaction) attribute, and also provides a declarative equivalent to calling the [HTMLElement.showPopover()](../web-api/Web-API-HTMLElement-showPopover--9377b18059.md) method on the popover element.
    - `"hide-popover"`
      - : The button will hide a showing popover. If you try to hide an already hidden popover, no action will be taken. See [Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API) for more details. This is equivalent to setting a value of `hide` for the [`popovertargetaction`](#popovertargetaction) attribute, and also provides a declarative equivalent to calling the [HTMLElement.hidePopover()](../web-api/Web-API-HTMLElement-hidePopover--735bc09ab5.md) method on the popover element.
    - `"toggle-popover"`
      - : The button will toggle a popover between showing and hidden. If the popover is hidden, it will be shown; if the popover is showing, it will be hidden. See [Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API) for more details. This is equivalent to setting a value of `toggle` for the [`popovertargetaction`](#popovertargetaction) attribute, and also provides a declarative equivalent to calling the [HTMLElement.togglePopover()](../web-api/Web-API-HTMLElement-togglePopover--636d3c3c92.md) method on the popover element.
    - Custom values
      - : This attribute can represent custom values that are prefixed with a two hyphen characters (`--`). Buttons with a custom value will dispatch the [CommandEvent](../web-api/Web-API-CommandEvent--6976465f81.md) on the controlled element.

- `commandfor`
  - : Turns a `<button>` element into a command button, controlling a given interactive element by issuing the command specified in the button's [`command`](#command) attribute. The `commandfor` attribute takes the ID of the element to control as its value. This is a more general version of [`popovertarget`](#popovertarget).
- [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md)
  - : This Boolean attribute prevents the user from interacting with the button: it cannot be pressed or focused.
- [`form`](Web-HTML-Reference-Attributes-form--7852e01183.md)
  - : The [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element to associate the button with (its _form owner_). The value of this attribute must be the `id` of a `<form>` in the same document. (If this attribute is not set, the `<button>` is associated with its ancestor `<form>` element, if any.)

    This attribute lets you associate `<button>` elements to `<form>`s anywhere in the document, not just inside a `<form>`. It can also override an ancestor `<form>` element.

- `formaction`
  - : The URL that processes the information submitted by the button. Overrides the [`action`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the button's form owner. Does nothing if there is no form owner.
- `formenctype`
  - : If the button is a submit button (it's inside/associated with a `<form>` and doesn't have `type="button"`), specifies how to encode the form data that is submitted. Possible values:
    - `application/x-www-form-urlencoded`: The default if the attribute is not used.
    - `multipart/form-data`: Used to submit [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements with their [`type`](Web-HTML-Reference-Elements-input--468e218f3a.md) attributes set to `file`.
    - `text/plain`: Specified as a debugging aid; shouldn't be used for real form submission.

    If this attribute is specified, it overrides the [`enctype`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the button's form owner.

- `formmethod`
  - : If the button is a submit button (it's inside/associated with a `<form>` and doesn't have `type="button"`), this attribute specifies the [HTTP method](../web-http/Web-HTTP-Reference-Methods--8deb07e25e.md) used to submit the form. Possible values:
    - `post`: The data from the form are included in the body of the HTTP request when sent to the server. Use when the form contains information that shouldn't be public, like login credentials.
    - `get`: The form data are appended to the form's `action` URL, with a `?` as a separator, and the resulting URL is sent to the server. Use this method when the form [has no side effects](../glossary/Glossary-Idempotent--1653046f47.md), like search forms.
    - `dialog`: This method is used to indicate that the button closes the [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) with which it is associated, and does not transmit the form data at all.

    If specified, this attribute overrides the [`method`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the button's form owner.

- `formnovalidate`
  - : If the button is a submit button, this Boolean attribute specifies that the form is not to be [validated](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) when it is submitted. If this attribute is specified, it overrides the [`novalidate`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the button's form owner.

    This attribute is also available on [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) and [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) elements.

- `formtarget`
  - : If the button is a submit button, this attribute is an author-defined name or standardized, underscore-prefixed keyword indicating where to display the response from submitting the form. This is the `name` of, or keyword for, a _browsing context_ (a tab, window, or [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)). If this attribute is specified, it overrides the [`target`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the button's form owner. The following keywords have special meanings:
    - `_self`: Load the response into the same browsing context as the current one. This is the default if the attribute is not specified.
    - `_blank`: Load the response into a new unnamed browsing context — usually a new tab or window, depending on the user's browser settings.
    - `_parent`: Load the response into the parent browsing context of the current one. If there is no parent, this option behaves the same way as `_self`.
    - `_top`: Load the response into the top-level browsing context (that is, the browsing context that is an ancestor of the current one, and has no parent). If there is no parent, this option behaves the same way as `_self`.

- `interestfor` *[experimental]* [Upstream template: non-standard_inline]
  - : Defines the `<button>` element as an **interest invoker**. Its value is the `id` of a target element, which will be affected in some way (normally shown or hidden) when interest is shown or lost on the invoker element (for example, by hovering/unhovering or focusing/blurring it). See [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) for more details and examples.

- `name`
  - : The name of the button, submitted as a pair with the button's `value` as part of the form data, when that button is used to submit the form.

- `popovertarget`
  - : Turns a `<button>` element into a popover control button; takes the ID of the popover element to control as its value. Establishing a relationship between a popover and its invoker button using the `popovertarget` attribute has two additional useful effects:
    - The browser creates an implicit [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) and [`aria-expanded`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) relationship between popover and invoker, and places the popover in a logical position in the keyboard focus navigation order when shown. This makes the popover more accessible to keyboard and assistive technology (AT) users (see also [Popover accessibility features](../web-api/Web-API-Popover_API-Using--289f850fee.md)).
    - The browser creates an implicit anchor reference between the two, making it very convenient to position popovers relative to their controls using [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md). See [Popover anchor positioning](../web-api/Web-API-Popover_API-Using--289f850fee.md) for more details.

- `popovertargetaction`
  - : Specifies the action to be performed on a popover element being controlled by a control `<button>`. Possible values are:
    - `"hide"`
      - : The button will hide a shown popover. If you try to hide an already hidden popover, no action will be taken.
    - `"show"`
      - : The button will show a hidden popover. If you try to show an already showing popover, no action will be taken.
    - `"toggle"`
      - : The button will toggle a popover between showing and hidden. If the popover is hidden, it will be shown; if the popover is showing, it will be hidden. If `popovertargetaction` is omitted, `"toggle"` is the default action that will be performed by the control button.

- `type`
  - : The default behavior of the button. Possible values are:
    - `submit`: The button submits the form data to the server. This is the default if the attribute is not specified for buttons associated with a `<form>`, or if the attribute is an empty or invalid value.
    - `reset`: The button resets all the controls to their initial values, like [\<input type="reset">](Web-HTML-Reference-Elements-input-reset--ab9a7ebcf3.md). (This behavior tends to annoy users.)
    - `button`: The button has no default behavior, and does nothing when pressed by default. It can have client-side scripts listen to the element's events, which are triggered when the events occur.

- `value`
  - : Defines the value associated with the button's `name` when it's submitted with the form data.
    This value is passed to the server in params when the form is submitted using this button.
    When used with the `close` or `request-close` commands, the `value` attribute sets the [returnValue](../web-api/Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) of the [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element being controlled.

## Notes

A submit button with the attribute `formaction` set, but without an associated form does nothing. You have to set a form owner, either by wrapping it in a `<form>` or set the attribute `form` to the id of the form.

`<button>` elements are much easier to style than [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements. You can add inner HTML content (think `<i>`, `<br>`, or even `<img>`), and use [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md) and [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-elements for complex rendering.

If your buttons are not for submitting form data to a server, be sure to set their `type` attribute to `button`. Otherwise, they will try to submit form data and to load the (nonexistent) response, possibly destroying the current state of the document.

While `<button type="button">` has no default behavior, event handlers can be scripted to trigger behaviors. An activated button can perform programmable actions using [JavaScript](../learn_web_development/Learn_web_development-Core-Scripting--fd7e44438f.md), such as removing an item from a list.

By default, user agents style buttons as `display: flow-root`, which establishes a new [block formatting context](../web-css/Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) and centers the button's children both horizontally and vertically as long as they do not overflow. If the button is defined as a flex or grid container, the children will behave as flex or grid items. A button set to `display: inline` will be styled as if the value were set to `display: inline-block`.

## Accessibility

### Icon buttons

Buttons that only display an icon do not have an _[accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name)_. Accessible names provide information for assistive technology, such as screen readers, to access when they parse the document and generate [an accessibility tree](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md). Assistive technology then uses the accessibility tree to navigate and manipulate page content.

To give an icon button an accessible name, put text in the `<button>` element that concisely describes the button's functionality.

#### Examples

```html
<button name="favorite">
  <svg fill="black" viewBox="0 0 42 42">
    <path
      d="M21,1c1.081,0,5.141,12.315,6.201,13.126s13.461,1.053,13.791,2.137 c0.34,1.087-9.561,8.938-9.961,10.252c-0.409,1.307,
      3.202,13.769,2.331,14.442c-0.879,0.673-11.05-6.79-12.361-6.79 c-1.311,0-11.481,7.463-12.36,6.79c-0.871-0.674,2.739-13.136,
      2.329-14.442c-0.399-1.313-10.3-9.165-9.96-10.252 c0.33-1.084,12.731-1.326,13.791-2.137S19.91,1,21,1z"></path>
  </svg>
  Add to favorites
</button>
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button)

If you want to visually hide the button's text, an accessible way to do so is to use [a combination of CSS properties](https://www.a11yproject.com/posts/how-to-hide-content/) to remove it visually from the screen, but keep it parsable by assistive technology.

However, it is worth noting that leaving the button text visible can help people who may not be familiar with the icon's meaning or understand the button's purpose. This is especially important for people who are not technologically sophisticated or who may have different cultural interpretations of the icon the button uses.

- [What is an accessible name? | Vispero](https://vispero.com/resources/what-is-an-accessible-name/)
- [MDN Understanding WCAG, Guideline 4.1 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Robust--1f72ff5088.md)
- [Understanding Success Criterion 4.1.2 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/ensure-compat-rsv.html)

### Size and Proximity

#### Size

Interactive elements such as buttons should have an area large enough to be easy to activate. This helps a variety of people, including people with motor control issues and people using non-precise forms of input such as a stylus or fingers. A minimum interactive size of 44×44 [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS_pixel) is recommended.

- [Understanding Success Criterion 2.5.5: Target Size | W3C Understanding WCAG 2.1](https://www.w3.org/WAI/WCAG21/Understanding/target-size.html)
- [Target Size and 2.5.5 | Adrian Roselli](https://adrianroselli.com/2019/06/target-size-and-2-5-5.html)
- [Quick test: Large touch targets - The A11Y Project](https://www.a11yproject.com/posts/large-touch-targets/)

#### Proximity

Large amounts of interactive content — including buttons — placed in close visual proximity to each other should have space separating them. This spacing is beneficial for people who are experiencing motor control issues, who may accidentally activate the wrong interactive content.

Spacing may be created using CSS properties such as [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md).

- [Hand tremors and the giant-button-problem - Axess Lab](https://axesslab.com/hand-tremors/)

### ARIA state information

To describe the state of a button the correct ARIA attribute to use is [`aria-pressed`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md) and not [`aria-checked`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) or [`aria-selected`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md). To find out more read the information about the [ARIA button role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md).

### Button styles

It is best not to override the default focus ring for elements that have focus. If the button styles are overridden, it is important to **ensure that the focus state has enough contrast** so that people experiencing low vision conditions can perceive it and people with cognitive differences will understand it.

The [:focus-visible](../web-css/Web-CSS-Reference-Selectors--focus-visible--37f8f78042.md) pseudo-class can be used to apply styles to an element that has [:focus](../web-css/Web-CSS-Reference-Selectors--focus--326e3930ee.md) only when the user agent's heuristics determine that the focus should be highlighted, such as when a `<button>` receives keyboard focus. See [:focus vs :focus-visible](../web-css/Web-CSS-Reference-Selectors--focus-visible--37f8f78042.md) for more information.

Color contrast ratio is determined by comparing the luminosity of the button text and background color values to the background the button is placed on. To meet current [Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/standards-guidelines/wcag/), a ratio of 4.5:1 is required for text content and 3:1 for large text. (Large text is defined as 18.66px and [bold](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) or larger, or 24px or larger.)

- [WebAIM: Color Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [MDN Understanding WCAG, Guideline 1.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.3 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-contrast.html)

### Clicking and focus

Whether clicking on a `<button>` or [input](Web-HTML-Reference-Elements-input--468e218f3a.md) button types causes it to (by default) become focused varies by browser and OS. Most browsers do give focus to a button being clicked, but [Safari does not, by design](https://webkit.org/b/22261#c68).

## Examples

### Creating a basic button

This example creates a clickable button.
The `type="button"` attribute ensures the button has no default behavior.
You can make this button interactive using JavaScript or attributes such as `command` and `commandfor`.

```html
<button type="button" name="button">I'm a button</button>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button)

### Using the `request-close` value for the `command` attribute

The dialog in this example has two radio buttons that control whether or not the dialog can be closed.
Select **Yes** or **No**, and then click **Request to Close** to try to close the dialog.
If **Yes** is selected, the dialog closes; if **No** is selected, the dialog stays open and shows a message instead.

```html
<button type="button" commandfor="mydialog" command="show-modal">
  Open Dialog
</button>
<dialog id="mydialog">
  <div class="wrapper">
    <form>
      <fieldset>
        <legend>Allow this dialog to close when requested?</legend>
        <div>
          <input type="radio" id="no" name="close" value="no" checked />
          <label for="no">No</label>
        </div>
        <div>
          <input type="radio" id="yes" name="close" value="yes" />
          <label for="yes">Yes</label>
        </div>
      </fieldset>
    </form>
    <button commandfor="mydialog" command="request-close">
      Request to Close
    </button>
    <p class="warning" hidden>You must choose "Yes" to close this dialog.</p>
  </div>
</dialog>
```

```css hidden
.warning {
  color: tomato;
}
```

```js
const dialog = document.querySelector("dialog");
const radio = document.querySelector("form").elements["close"];
const warning = document.querySelector(".warning");

dialog.addEventListener("cancel", (e) => {
  if (!e.cancelable) return;
  if (radio.value === "no") {
    warning.hidden = false;
    e.preventDefault();
  } else {
    warning.hidden = true;
  }
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button)

The **Open Dialog** button opens the `<dialog>` element using `command="show-modal"`.

The **Request to Close** button has `command="request-close"`, which targets the `<dialog>` element using the `commandfor="mydialog"` attribute. When it's clicked, it asks the `<dialog>` if it can be closed (unlike the `command="close"` attribute, which would close the `<dialog>` immediately).
This checks if the `<dialog>` is [`cancelable`](../web-api/Web-API-Event-cancelable--d4f5d465e5.md) using a `cancel` event.

When the event is `cancelable`, the value of the radio buttons is checked:

- If set to `yes`, the dialog is closed.
- If set to `no`, the `hidden` attribute is turned off on the warning and the [`preventDefault()`](../web-api/Web-API-Event-preventDefault--09dc14c50e.md) method is called, which prevents the default `<dialog>` closing behavior.

### Using the `value` attribute with dialog `close` command

This example demonstrates how to use the button `value` attribute with `close` command to populate the value of a dialog's [returnValue](../web-api/Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) property.

When either the **Cancel** or **Delete** button is clicked, the dialog closes and sets its `returnValue` to the button's `value` attribute.
The `close` event listener checks `dialog.returnValue` to determine which action the user chose and logs the result to the screen.

#### HTML

The HTML first defines a **Delete Record** button that uses the `commandfor` attribute to specify the dialog to be opened.

Within the dialog **Cancel** and **Delete** buttons use the `commandfor` attribute to indicate that they apply to the current dialog.
They also set the `command` attribute to "close" and set the `value` attribute to "cancel" and "delete" respectively — the value of the selected button is automatically copied to the dialog `returnValue` when the button is clicked.

```html
<button commandfor="confirm-dialog" command="show-modal">Delete Record</button>
<dialog id="confirm-dialog">
  <header>
    <h1>Delete Record?</h1>
  </header>
  <p>Are you sure? This action cannot be undone</p>
  <footer>
    <button commandfor="confirm-dialog" command="close" value="cancel">
      Cancel
    </button>
    <button commandfor="confirm-dialog" command="close" value="delete">
      Delete
    </button>
  </footer>
</dialog>
```

```html
<pre id="log"></pre>
```

```css hidden
#log {
  height: 20px;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = text;
}
```

#### JavaScript

The code uses a `close` event listener to log the dialog's `returnValue`.

```js
const dialog = document.getElementById("confirm-dialog");

dialog.addEventListener("close", () => {
  switch (dialog.returnValue) {
    case "cancel":
      log("Cancel was clicked");
      break;
    case "delete":
      log("Delete was clicked");
      break;
    default:
      log("Closed with value:", dialog.returnValue);
  }
});
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >,
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Interactive content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >listed</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >labelable</a
        >, and
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >submittable</a
        >
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >form-associated</a
        >
        element, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Phrasing content</a
        >
        but there must be no
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Interactive content</a
        >. If the <code>&lt;button&gt;</code> is the first child of a <a href="../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md">customizable select element</a>, then it may also
   contain zero or one [selectedcontent](Web-HTML-Reference-Elements-selectedcontent--a2fcf6420d.md) element.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md"
            >button</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md"><code>checkbox</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md"><code>link</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md"><code>menuitem</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md"><code>menuitemcheckbox</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md"><code>menuitemradio</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md"><code>option</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md"><code>radio</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md"><code>switch</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md"><code>tab</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLButtonElement](../web-api/Web-API-HTMLButtonElement--784a9da456.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button)
