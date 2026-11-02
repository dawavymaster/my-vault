---
title: MDN — `<textarea>` HTML textarea element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af7cf6640488f2ed6c9e116ee5dfb9b3a123fafb3f2f8d953124e5c7c41a81e9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1932
---

# MDN — `<textarea>` HTML textarea element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [Styling web forms](../learn_web_development/Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md) · [HTMLTextAreaElement](../web-api/Web-API-HTMLTextAreaElement--4cfc5eabc3.md) · [ARIA: textbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md) · [`resize` CSS property](../web-css/Web-CSS-Reference-Properties-resize--3ee7927915.md) · [`vertical-align` CSS property](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/textarea/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/textarea/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.textarea`

## Reference text

The **`<textarea>`** [HTML](Web-HTML--861c0fcac6.md) element represents a multi-line plain-text editing control, useful when you want to allow users to enter a sizeable amount of free-form text, for example a comment on a review or feedback form.

[MDN InteractiveExample — HTML Demo: &lt;textarea&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea)

```html interactive-example
<label for="story">Tell us your story:</label>

<textarea id="story" name="story" rows="5" cols="33">
It was a dark and stormy night...
</textarea>
```

```css interactive-example
label,
textarea {
  font-size: 0.8rem;
  letter-spacing: 1px;
}

textarea {
  padding: 10px;
  max-width: 100%;
  line-height: 1.5;
  border-radius: 5px;
  border: 1px solid #cccccc;
  box-shadow: 1px 1px 1px #999999;
}

label {
  display: block;
  margin-bottom: 10px;
}
```

The above example demonstrates a number of features of `<textarea>`:

- An `id` attribute to allow the `<textarea>` to be associated with a [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) element for accessibility purposes
- A `name` attribute to set the name of the associated data point submitted to the server when the form is submitted.
- `rows` and `cols` attributes to allow you to specify an exact size for the `<textarea>` to take. Setting these is a good idea for consistency, as browser defaults can differ.
- The `<textarea>` element specifies its content differently in HTML and JavaScript contexts:
  - In HTML, the initial content of a `<textarea>` is specified between its opening and closing tags, not as a `value` attribute.
  - In JavaScript, `<textarea>` elements have a [`value`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/value) property that can be used to get or set the current content, and [`defaultValue`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/defaultValue) to get and set its initial value (equivalent to accessing the HTML element's text content).

The `<textarea>` element also accepts several attributes common to form `<input>`s, such as `autocapitalize`, `autocomplete`, `autofocus`, `disabled`, `placeholder`, `readonly`, and `required`.

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- [`autocapitalize`](Web-HTML-Reference-Global_attributes-autocapitalize--e7be1c530e.md)
  - : Controls whether inputted text is automatically capitalized and, if so, in what manner.

- [`autocomplete`](Web-HTML-Reference-Attributes-autocomplete--34152da029.md)
  - : Controls whether entered text can be automatically completed by the browser. Possible values are:
    - `off`: The user must explicitly enter a value into this field for every use, or the document provides its own auto-completion method; the browser does not automatically complete the entry.
    - `on`: The browser can automatically complete the value based on values that the user has entered during previous uses.
    - [`<token-list>`](Web-HTML-Reference-Attributes-autocomplete--34152da029.md): An ordered set of space-separated autofill detail tokens, optionally preceded by a sectioning token, a billing or shipping grouping token, and/or a token identifying the type of recipient.

    `<textarea>` elements that don't specify the `autocomplete` attribute inherit the `autocomplete` `on` or `off` status set on the `<textarea>`'s form owner. The form owner is either the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element that this `<textarea>` element is a descendant of or the form element whose `id` is specified by the `form` attribute of the input element. For more information, see the [`autocomplete`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute in [form](Web-HTML-Reference-Elements-form--e617bd7006.md).

- [`autocorrect`](Web-HTML-Reference-Global_attributes-autocorrect--fae471d592.md)
  - : Controls whether automatic spelling correction and processing of text is enabled while the user is editing this `textarea`.
    Permitted values are:
    - `on`
      - : Enable automatic spelling correction and text substitutions.
    - `off`
      - : Disable automatic spelling correction and text substitutions.

- [`autofocus`](Web-HTML-Reference-Global_attributes-autofocus--f795b457e4.md)
  - : This Boolean attribute lets you specify that a form control should have input focus when the page loads. Only one form-associated element in a document can have this attribute specified.
- `cols`
  - : The visible width of the text control, in average character widths. If it is specified, it must be a positive integer. If it is not specified, the default value is `20`.
- [`dirname`](Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md)
  - : This attribute is used to indicate the text directionality of the element contents.
    For more information, see the [`dirname` attribute](Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md).
- [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md)
  - : This Boolean attribute indicates that the user cannot interact with the control. If this attribute is not specified, the control inherits its setting from the containing element, for example [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md); if there is no containing element when the `disabled` attribute is set, the control is enabled.
- [`form`](Web-HTML-Reference-Attributes-form--7852e01183.md)
  - : The form element that the `<textarea>` element is associated with (its "form owner"). The value of the attribute must be the `id` of a form element in the same document. If this attribute is not specified, the `<textarea>` element must be a descendant of a form element. This attribute enables you to place `<textarea>` elements anywhere within a document, not just as descendants of form elements.
- [`maxlength`](Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md)
  - : The maximum string length (measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md)) that the user can enter. If this value isn't specified, the user can enter an unlimited number of characters.
- [`minlength`](Web-HTML-Reference-Attributes-minlength--2526621378.md)
  - : The minimum string length (measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md)) required that the user should enter.
- `name`
  - : The name of the control.
- [`placeholder`](Web-HTML-Reference-Attributes-placeholder--bb64f5569b.md)
  - : A hint to the user of what can be entered in the control. Carriage returns or line-feeds within the placeholder text must be treated as line breaks when rendering the hint.

    > [!NOTE]
    > Placeholders should only be used to show an example of the type of data that should be entered into a form; they are _not_ a substitute for a proper [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) element tied to the input. See [`<input>` labels](Web-HTML-Reference-Elements-input--468e218f3a.md) for a full explanation.

- [`readonly`](Web-HTML-Reference-Attributes-readonly--0590d48c6e.md)
  - : This Boolean attribute indicates that the user cannot modify the value of the control. Unlike the `disabled` attribute, the `readonly` attribute does not prevent the user from clicking or selecting in the control. The value of a read-only control is still submitted with the form.
- [`required`](Web-HTML-Reference-Attributes-required--f011ed4fd1.md)
  - : This attribute specifies that the user must fill in a value before submitting a form.
- `rows`
  - : The number of visible text lines for the control. If it is specified, it must be a positive integer. If it is not specified, the default value is 2.
- [`spellcheck`](Web-HTML-Reference-Global_attributes-spellcheck--d42e0e4764.md)
  - : Specifies whether the `<textarea>` is subject to spell-checking by the underlying browser/OS. The value can be:
    - `true`: Indicates that the element needs to have its spelling and grammar checked.
    - `default` : Indicates that the element is to act according to a default behavior, possibly based on the parent element's own `spellcheck` value.
    - `false` : Indicates that the element should not be spell-checked.

- `wrap`
  - : Indicates how the control should wrap the value for form submission. Possible values are:
    - `hard`: The browser automatically inserts line breaks (CR+LF) so that each line is no longer than the width of the control; the [`cols`](#cols) attribute must be specified for this to take effect
    - `soft`: The browser ensures that all line breaks in the entered value are a `CR+LF` pair, but no additional line breaks are added to the value.
    - `off` [Upstream template: non-standard_inline]: Like `soft` but changes appearance to `white-space: pre` so line segments exceeding `cols` are not wrapped and the `<textarea>` becomes horizontally scrollable.

    If this attribute is not specified, `soft` is its default value.

## Styling with CSS

`<textarea>` is a [replaced element](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements) — it has intrinsic dimensions, like a raster image. By default, its [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value is `inline-block`. Compared to other form elements it is relatively easy to style, with its box model, fonts, color scheme, etc. being easily manipulable using regular CSS.

[Styling HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md) provides some useful tips on styling `<textarea>`s.

### Baseline inconsistency

The HTML specification doesn't define where the baseline of a `<textarea>` is, so different browsers set it to different positions. For Gecko, the `<textarea>` baseline is set on the baseline of the first line of the textarea, on another browser it may be set on the bottom of the `<textarea>` box. Don't use [vertical-align: baseline](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) on it; the behavior is unpredictable.

### Controlling whether a textarea is resizable

In most browsers, `<textarea>`s are resizable — you'll notice the drag handle in the right-hand corner, which can be used to alter the size of the element on the page. This is controlled by the [resize](../web-css/Web-CSS-Reference-Properties-resize--3ee7927915.md) CSS property — resizing is enabled by default, but you can explicitly disable it using a `resize` value of `none`:

```css
textarea {
  resize: none;
}
```

### Styling valid and invalid values

Valid and invalid values of a `<textarea>` element (e.g., those within, and outside the bounds set by `minlength`, `maxlength`, or `required`) can be highlighted using the [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-classes. For example, to give your textarea a different border depending on whether it is valid or invalid:

```css
textarea:invalid {
  border: 2px dashed red;
}

textarea:valid {
  border: 2px solid lime;
}
```

## Examples

### Basic example

The following example shows a textarea with a set number of rows and columns, some default content, and CSS styles that prevent users from resizing the element more than 500px wide and 130px high:

```html
<textarea name="textarea" rows="5" cols="15">Write something here</textarea>
```

```css
textarea {
  max-height: 130px;
  max-width: 500px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea)

### Example using "minlength" and "maxlength"

This example has a minimum and maximum number of characters — of 10 and 20 respectively. Try it and see.

```html
<textarea name="textarea" rows="5" cols="30" minlength="10" maxlength="20">
Write something here…
</textarea>
```

```css
textarea {
  max-height: 130px;
  max-width: 500px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea)

Note that `minlength` doesn't stop the user from removing characters so that the number entered goes past the minimum, but it does make the value entered into the `<textarea>` invalid. Also note that even if you have a `minlength` value set (3, for example), an empty `<textarea>` is still considered valid unless you also have the `required` attribute set.

### Example using "placeholder"

This example has a placeholder set. Notice how it disappears when you start typing into the box.

```html
<textarea
  name="textarea"
  rows="5"
  cols="30"
  placeholder="Comment text."></textarea>
```

```css
textarea {
  max-height: 130px;
  max-width: 500px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea)

> [!NOTE]
> Placeholders should only be used to show an example of the type of data that should be entered into a form; they are _not_ a substitute for a proper [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) element tied to the input. See [`<input>` labels](Web-HTML-Reference-Elements-input--468e218f3a.md) for a full explanation.

### Disabled and readonly text areas

This example shows two `<textarea>`s — one is [`readonly`](Web-HTML-Reference-Attributes-readonly--0590d48c6e.md) and one is [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md).
You cannot edit the contents of either element, but the `readonly` element is focusable and its value is submitted in forms.
The `disabled` element's value is not submitted and it's not focusable.

```html
<textarea name="textarea" rows="5" cols="30" readonly>
I am a read-only textarea.
</textarea>
<textarea name="textarea" rows="5" cols="30" disabled>
I am a disabled textarea.
</textarea>
```

```css
textarea {
  display: block;
  resize: horizontal;
  max-width: 500px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea)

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
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >resettable</a
        >, and
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >submittable</a
        >
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >form-associated</a
        >
        element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>Text</td>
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
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md"
            >textbox</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLTextAreaElement](../web-api/Web-API-HTMLTextAreaElement--4cfc5eabc3.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea)

## See also

- Other form-related elements:
  - [form](Web-HTML-Reference-Elements-form--e617bd7006.md)
  - [button](Web-HTML-Reference-Elements-button--7f37a65258.md)
  - [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md)
  - [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md)
  - [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md)
  - [select](Web-HTML-Reference-Elements-select--5496a62684.md)
  - [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md)
  - [option](Web-HTML-Reference-Elements-option--fc17878b99.md)
  - [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
  - [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)
  - [output](Web-HTML-Reference-Elements-output--98bf6df187.md)
  - [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md)
  - [meter](Web-HTML-Reference-Elements-meter--b17168a103.md)
