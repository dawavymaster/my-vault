---
title: MDN — `<input type="reset">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/reset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d142cb6c204ed5cfc24be5aa6e9d1440bad773d32bcd79c859db06747214d7cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 693
---

# MDN — `<input type="reset">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Basic native form controls](../learn_web_development/Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md) · [Element: click event](../web-api/Web-API-Element-click_event--d744aafd10.md) · [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) · [ARIA: button role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md) · [`<button>` HTML button element](Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/reset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/reset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/reset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.input.type_reset`

## Reference text

[input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of type **`reset`** are rendered as buttons, with a default [click](../web-api/Web-API-Element-click_event--d744aafd10.md) event handler that resets all inputs in the form to their initial values.

[MDN InteractiveExample — HTML Demo: &lt;input type=&quot;reset&quot;&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/reset)

```html interactive-example
<form>
  <div class="controls">
    <label for="comments">Comments:</label>
    <textarea id="comments" name="comments"></textarea>

    <input type="reset" value="Reset" />
  </div>
</form>
```

```css interactive-example
.controls {
  padding-top: 1rem;
  display: grid;
  grid-template-rows: repeat(2, auto);
  grid-template-columns: 1fr 2fr;
  gap: 0.7rem;
}

label {
  font-size: 0.8rem;
  justify-self: end;
}

input[type="reset"] {
  width: 5rem;
  justify-self: end;
}

input[type="reset"] {
  grid-column: 2;
  grid-row: 2;
}
```

## Value

An `<input type="reset">` element's [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute contains a string that is used as the button's label providing the button with an [accessible description](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20description). Buttons such as `reset` don't have a value otherwise.

### Setting the value attribute

```html
<input type="reset" value="Reset the form" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/reset)

### Omitting the value attribute

If you don't specify a `value`, you get a button with the default label (typically "Reset," but this will vary depending on the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent)):

```html
<input type="reset" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/reset)

## Using reset buttons

`<input type="reset">` buttons are used to reset forms. If you want to create a custom button and then customize the behavior using JavaScript, you need to use [`<input type="button">`](Web-HTML-Reference-Elements-input-button--2ecae0da2a.md), or better still, a [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element.

You should usually avoid including reset buttons in your forms. They're rarely useful, and are instead more likely to frustrate users who click them by mistake (often while trying to click the [submit button](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md)).

### A basic reset button

We'll begin by creating a basic reset button:

```html
<form>
  <div>
    <label for="example">Type in some sample text</label>
    <textarea id="example"></textarea>
  </div>
  <div>
    <input type="reset" value="Reset the form" />
  </div>
</form>
```

This renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/reset)

Try entering some text into the text field, and then pressing the reset button.

### Adding a reset keyboard shortcut

To add a keyboard shortcut to a reset button — just as you would with any [input](Web-HTML-Reference-Elements-input--468e218f3a.md) for which it makes sense — you use the [`accesskey`](Web-HTML-Reference-Global_attributes-accesskey--d52e2e4dca.md) global attribute.

In this example, <kbd>r</kbd> is specified as the access key (you'll need to press <kbd>r</kbd> plus the particular modifier keys for your browser/OS combination; see [`accesskey`](Web-HTML-Reference-Global_attributes-accesskey--d52e2e4dca.md) for a useful list of those).

```html
<form>
  <div>
    <label for="example">Type in some sample text</label>
    <textarea id="example"></textarea>
  </div>
  <div>
    <input type="reset" value="Reset the form" accesskey="r" />
  </div>
</form>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/reset)

The problem with the above example is that there's no way for the user to know what the access key is! This is especially true since the modifiers are typically non-standard to avoid conflicts. When building a site, be sure to provide this information in a way that doesn't interfere with the site design (for example by providing an easily accessible link that points to information on what the site access keys are). Adding a tooltip to the button (using the [`title`](Web-HTML-Reference-Global_attributes-title--47469b3d06.md) attribute) can also help, although it's not a complete solution for accessibility purposes.

### Disabling and enabling a reset button

To disable a reset button, specify the [`disabled`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute on it, like so:

```html
<input type="reset" value="Disabled" disabled />
```

You can enable and disable buttons at run time by setting `disabled` to `true` or `false`; in JavaScript this looks like `btn.disabled = true` or `btn.disabled = false`.

> [!NOTE]
> See the [`<input type="button">`](Web-HTML-Reference-Elements-input-button--2ecae0da2a.md) page for more ideas about enabling and disabling buttons.

## Validation

Buttons don't participate in constraint validation; they have no real value to be constrained.

## Examples

We've included basic examples above. There isn't really anything more to say about reset buttons.

## Technical summary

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/reset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/reset)

## See also

- [input](Web-HTML-Reference-Elements-input--468e218f3a.md) and the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) interface which implements it.
- [Forms and buttons](../learn_web_development/Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md)
- [HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
- The [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element
