---
title: MDN — `<label>` HTML label element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9e07528de7cc66773fd3215c3385449c1cc3a525a49a2b6e16343c9afeffd924
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1093
---

# MDN — `<label>` HTML label element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLLabelElement: htmlFor property](../web-api/Web-API-HTMLLabelElement-htmlFor--f18241abab.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<h1>–<h6>` HTML section heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<a>` HTML anchor element](Web-HTML-Reference-Elements-a--07936cb586.md) · [`<button>` HTML button element](Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/label/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/label/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.label`

## Reference text

The **`<label>`** [HTML](Web-HTML--861c0fcac6.md) element represents a caption for an item in a user interface.

[MDN InteractiveExample — HTML Demo: &lt;label&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label)

```html interactive-example
<div class="preference">
  <label for="cheese">I like cheese.</label>
  <input type="checkbox" name="cheese" id="cheese" />
</div>

<div class="preference">
  <label for="peas">I like peas.</label>
  <input type="checkbox" name="peas" id="peas" />
</div>
```

```css interactive-example
.preference {
  display: flex;
  justify-content: space-between;
  width: 60%;
  margin: 0.5rem;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- [`for`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/for)
  - : The value is the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of the [labelable](Web-HTML-Guides-Content_categories--d5aed06c6f.md) form control in the same document, [associating the `<label>` with that form control](#associating_a_label_with_a_form_control). Note that its JavaScript reflection property is [`htmlFor`](../web-api/Web-API-HTMLLabelElement-htmlFor--f18241abab.md).

## Usage notes

### Associating a label with a form control

The first element in the document with an `id` attribute matching the value of the `for` attribute is the _labeled control_ for this `label` element — if the element with that `id` is actually a [labelable element](Web-HTML-Guides-Content_categories--d5aed06c6f.md). If it is _not_ a labelable element, then the `for` attribute has no effect. If there are other elements that also match the `id` value, later in the document, they are not considered.

Multiple `<label>` elements can be associated with the same form control by having multiple `<label>` elements with the same `for` attribute value, which gives the form control multiple labels.

Associating a `<label>` with a form control, such as [input](Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) offers some major advantages:

- The label text is not only visually associated with its corresponding text input; it is programmatically associated with it too. This means that, for example, a screen reader will read out the label when the user is focused on the form input, making it easier for an assistive technology user to understand what data should be entered.
- When a user clicks or touches/taps a label, the browser passes the focus to its associated input (the resulting event is also raised for the input). That increased hit area for focusing the input provides an advantage to anyone trying to activate it — including those using a touch-screen device.

There are two ways to associate a `<label>` with a form control, commonly referred to as _explicit_ and _implicit_ association.

To explicitly associate a `<label>` element with an `<input>` element, you first need to add the `id` attribute to the `<input>` element. Next, you add the `for` attribute to the `<label>` element, where the value of `for` is the same as the `id` in the `<input>` element.

```html
<label for="peas">I like peas.</label>
<input type="checkbox" name="peas" id="peas" />
```

Alternatively, you can nest the `<input>` directly inside the `<label>`, in which case the `for` and `id` attributes are not needed because the association is implicit:

```html
<label>
  I like peas.
  <input type="checkbox" name="peas" />
</label>
```

> [!NOTE]
> A `<label>` element can have both a `for` attribute and a contained control element, as long as the `for` attribute points to the contained control element.

These two methods are equivalent, but there are a few considerations:

- While common browser and [screen reader](https://developer.mozilla.org/en-US/docs/Glossary/screen%20reader) combinations support implicit association, not all assistive technologies do.
- Depending on your design, the type of association may impact stylability. Making the `<label>` and form control sibling elements instead of parent-child means they are separate, adjacent boxes, enabling more customizable layout such as lining them up with grid or flex layout methods.
- Explicit association requires the form control to have an `id`, which must be unique in the whole document. This is hard especially in a componentized application. Frameworks often provide their own solutions, such as React's [`useId()`](https://react.dev/reference/react/useId), but it still requires extra orchestration to get right.

Generally, we recommend using explicit association with the `for` attribute, to ensure compatibility with external tools and assistive technologies. In fact, you can simultaneously nest _and_ provide `id`/`for` for maximum compatibility.

The form control that a label is labeling is called the _labeled control_ of the label element. Multiple labels can be associated with the same form control:

```html
<label for="username">Enter your username:</label>
<input id="username" name="username" type="text" />
<label for="username">Forgot your username?</label>
```

Elements that can be associated with a `<label>` element include [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md) (except for `type="hidden"`), [meter](Web-HTML-Reference-Elements-meter--b17168a103.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md) and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).

## Accessibility

### Interactive content

Other than the [implicitly associated](#associating_a_label_with_a_form_control) form control, don't place additional interactive elements such as [anchors](Web-HTML-Reference-Elements-a--07936cb586.md) or [buttons](Web-HTML-Reference-Elements-button--7f37a65258.md) inside a `<label>`. Doing so makes it difficult for people to activate the form input associated with the `label`.

**Don't do this:**

```html example-bad
<label for="tac">
  <input id="tac" type="checkbox" name="terms-and-conditions" />
  I agree to the <a href="terms-and-conditions.html">Terms and Conditions</a>
</label>
```

**Prefer this:**

```html example-good
<p>
  <a href="terms-and-conditions.html">Read our Terms and Conditions</a>
</p>
<label for="tac">
  <input id="tac" type="checkbox" name="terms-and-conditions" />
  I agree to the Terms and Conditions
</label>
```

> [!NOTE]
> It is a good practice to place any necessary context, such as the link to the terms and conditions, before the form control, so that the user can read it before they interact with the control.

### Headings

Placing [heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) within a `<label>` interferes with many kinds of assistive technology, because headings are commonly used as [a navigation aid](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md). If the label's text needs to be adjusted visually, use CSS classes applied to the `<label>` element instead.

If a [form](Web-HTML-Reference-Elements-form--e617bd7006.md), or a section of a form needs a title, use the [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element placed within a [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md).

**Don't do this:**

```html example-bad
<label for="your-name">
  <h3>Your name</h3>
  <input id="your-name" name="your-name" type="text" />
</label>
```

**Prefer this:**

```html example-good
<label class="large-label" for="your-name">
  Your name
  <input id="your-name" name="your-name" type="text" />
</label>
```

### Buttons

An [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element with a `type="button"` declaration and a valid `value` attribute does not need a label associated with it. Doing so may actually interfere with how assistive technology parses the button input. The same applies for the [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element.

## Examples

### Defining an implicit label

```html
<label>Click me <input type="text" /></label>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label)

### Defining an explicit label with the "for" attribute

```html
<label for="username">Click me to focus on the input field</label>
<input type="text" id="username" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label)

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
          >interactive content</a
        >,
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >form-associated element</a
        >, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Phrasing content</a
        >, but no descendant <code>label</code> elements. No
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >labelable</a
        >
        elements other than the labeled control are allowed.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tags are mandatory.</td>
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
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLLabelElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label)
