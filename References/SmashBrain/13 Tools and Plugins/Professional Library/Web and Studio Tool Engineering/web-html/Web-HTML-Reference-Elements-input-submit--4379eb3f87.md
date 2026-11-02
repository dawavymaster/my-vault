---
title: MDN — `<input type="submit">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/submit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9398591da8df33c50396280614c55c473af6ecc2635cc0e51474779c9c7b8378
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1665
---

# MDN — `<input type="submit">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Basic native form controls](../learn_web_development/Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md) · [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) · [Element: click event](../web-api/Web-API-Element-click_event--d744aafd10.md) · [FormData](../web-api/Web-API-FormData--8065b9d797.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/submit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/submit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/submit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.input.type_submit`

## Reference text

[input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of type **`submit`** are rendered as buttons. When the [click](../web-api/Web-API-Element-click_event--d744aafd10.md) event occurs (typically because the user clicked the button), the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) attempts to submit the form to the server.

## Value

An `<input type="submit">` element's [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute contains a string which is displayed as the button's label. Buttons do not have a true value otherwise. The `value` provides the [accessible description](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20description) for the button.

### Setting the value attribute

```html
<input type="submit" value="Send Request" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/submit)

### Omitting the value attribute

If you don't specify a `value`, the button will have a default label, chosen by the user agent. This label is likely to be something along the lines of "Submit" or "Submit Query." Here's an example of a submit button with a default label in your browser:

```html
<input type="submit" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/submit)

## Additional attributes

In addition to the attributes shared by all [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements, `submit` button inputs support the following attributes.

### formaction

A string indicating the URL to which to submit the data. This takes precedence over the [`action`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute on the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element that owns the [input](Web-HTML-Reference-Elements-input--468e218f3a.md).

This attribute is also available on [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

### formenctype

A string that identifies the encoding method to use when submitting the form data to the server. There are three permitted values:

- `application/x-www-form-urlencoded`
  - : This, the default value, sends the form data as a string after [percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) the text using an algorithm such as [encodeURI()](../web-javascript/Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md).
- `multipart/form-data`
  - : Uses the [FormData](../web-api/Web-API-FormData--8065b9d797.md) API to manage the data, allowing for files to be submitted to the server. You _must_ use this encoding type if your form includes any [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of [`type`](Web-HTML-Reference-Elements-input--468e218f3a.md) `file` ([`<input type="file">`](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md)).
- `text/plain`
  - : Plain text; mostly useful only for debugging, so you can easily see the data that's to be submitted.

If specified, the value of the `formenctype` attribute overrides the owning form's [`enctype`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute.

This attribute is also available on [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

### formmethod

A string indicating the HTTP method to use when submitting the form's data; this value overrides any [`method`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute given on the owning form. Permitted values are:

- `get`
  - : A URL is constructed by starting with the URL given by the `formaction` or [`action`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute, appending a question mark ("?") character, then appending the form's data, encoded as described by `formenctype` or the form's [`enctype`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute. This URL is then sent to the server using an HTTP [get](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request. This method works well for forms that contain only [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters and have no side effects. This is the default value.
- `post`
  - : The form's data is included in the body of the request that is sent to the URL given by the `formaction` or [`action`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute using an HTTP [post](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) method. This method supports complex data and file attachments.
- `dialog`
  - : This method is used to indicate that the button closes the dialog with which the input is associated, and does not transmit the form data at all.

This attribute is also available on [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

### formnovalidate

A Boolean attribute which, if present, specifies that the form should not be validated before submission to the server. This overrides the value of the [`novalidate`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute on the element's owning form.

This attribute is also available on [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

### formtarget

A string which specifies a name or keyword that indicates where to display the response received after submitting the form. The string must be the name of a **browsing context** (that is, a tab, window, or [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)). A value specified here overrides any target given by the [`target`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute on the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) that owns this input.

In addition to the actual names of tabs, windows, or inline frames, there are a few special keywords that can be used:

- `_self`
  - : Loads the response into the same browsing context as the one that contains the form. This will replace the current document with the received data. This is the default value used if none is specified.
- `_blank`
  - : Loads the response into a new, unnamed, browsing context. This is typically a new tab in the same window as the current document, but may differ depending on the configuration of the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent).
- `_parent`
  - : Loads the response into the parent browsing context of the current one. If there is no parent context, this behaves the same as `_self`.
- `_top`
  - : Loads the response into the top-level browsing context; this is the browsing context that is the topmost ancestor of the current context. If the current context is the topmost context, this behaves the same as `_self`.

This attribute is also available on [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

## Using submit buttons

`<input type="submit">` buttons are used to submit forms. If you want to create a custom button and then customize the behavior using JavaScript, you need to use [`<input type="button">`](Web-HTML-Reference-Elements-input-button--2ecae0da2a.md), or better still, a [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element.

If you choose to use `<button>` elements to create the buttons in your form, keep this in mind: If the `<button>` is inside a [form](Web-HTML-Reference-Elements-form--e617bd7006.md), that button will be treated as the "submit" button. So you should be in the habit of expressly specifying which button is the submit button.

### A basic submit button

We'll begin by creating a form with a basic submit button:

```html
<form>
  <div>
    <label for="example">Let's submit some text</label>
    <input id="example" type="text" name="text" />
  </div>
  <div>
    <input type="submit" value="Send" />
  </div>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

This renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/submit)

Try entering some text into the text field, and then submitting the form.

Upon submitting, the data name/value pair gets sent to the server. In this instance, the string will be `text=user-text`, where "user-text" is the text entered by the user, encoded to preserve special characters. Where and how the data is submitted depends on the configuration of the `<form>`; see [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) for more details.

### Adding a keyboard shortcut to a submit button

Keyboard shortcuts, also known as access keys and keyboard equivalents, let the user trigger a button using a key or combination of keys on the keyboard. To add a keyboard shortcut to a submit button — just as you would with any [input](Web-HTML-Reference-Elements-input--468e218f3a.md) for which it makes sense — you use the [`accesskey`](Web-HTML-Reference-Global_attributes-accesskey--d52e2e4dca.md) global attribute.

In this example, <kbd>s</kbd> is specified as the access key (you'll need to press <kbd>s</kbd> plus the particular modifier keys for your browser/OS combination). In order to avoid conflicts with the user agent's own keyboard shortcuts, different modifier keys are used for access keys than for other shortcuts on the host computer. See [`accesskey`](Web-HTML-Reference-Global_attributes-accesskey--d52e2e4dca.md) for further details.

Here's the previous example with the <kbd>s</kbd> access key added:

```html
<form>
  <div>
    <label for="example">Let's submit some text</label>
    <input id="example" type="text" name="text" />
  </div>
  <div>
    <input type="submit" value="Send" accesskey="s" />
  </div>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

For example, in Firefox for Mac, pressing <kbd>Control</kbd>-<kbd>Option</kbd>-<kbd>S</kbd> triggers the Send button, while Chrome on Windows uses <kbd>Alt</kbd>+<kbd>S</kbd>.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/submit)

The problem with the above example is that the user will not know what the access key is! This is especially true since the modifiers are typically non-standard to avoid conflicts. When building a site, be sure to provide this information in a way that doesn't interfere with the site design (for example by providing an easily accessible link that points to information on what the site access keys are). Adding a tooltip to the button (using the [`title`](Web-HTML-Reference-Global_attributes-title--47469b3d06.md) attribute) can also help, although it's not a complete solution for accessibility purposes.

### Disabling and enabling a submit button

To disable a submit button, specify the [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md) attribute on it, like so:

```html
<input type="submit" value="Send" disabled />
```

You can enable and disable buttons at run time by setting `disabled` to `true` or `false`; in JavaScript this looks like `btn.disabled = true` or `btn.disabled = false`.

> [!NOTE]
> See the [`<input type="button">`](Web-HTML-Reference-Elements-input-button--2ecae0da2a.md) page for more ideas about enabling and disabling buttons.

## Validation

Submit buttons don't participate in constraint validation; they have no real value to be constrained.

## Examples

We've included basic examples above. There isn't really anything more to say about submit buttons. There's a reason this kind of control is sometimes called a "simple button."

## Technical Summary

<table class="properties">
  <tbody>
    <tr>
      <td><strong><a href="#value">Value</a></strong></td>
      <td>A string used as the button's label</td>
    </tr>
    <tr>
      <td><strong>Events</strong></td>
      <td>[click](../web-api/Web-API-Element-click_event--d744aafd10.md)</td>
    </tr>
    <tr>
      <td><strong>Supported common attributes</strong></td>
      <td>
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>type</code></a> and
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>value</code></a>
      </td>
    </tr>
    <tr>
      <td><strong>IDL attributes</strong></td>
      <td><code>value</code></td>
    </tr>
    <tr>
      <td><strong>DOM interface</strong></td>
      <td><p>[HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md)</p></td>
    </tr>
    <tr>
      <td><strong>Implicit ARIA Role</strong></td>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md"><code>button</code></a></td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/submit)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/submit)

## See also

- [input](Web-HTML-Reference-Elements-input--468e218f3a.md) and the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) interface which implements it.
- [Forms and buttons](../learn_web_development/Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md)
- [HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
- The [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element
