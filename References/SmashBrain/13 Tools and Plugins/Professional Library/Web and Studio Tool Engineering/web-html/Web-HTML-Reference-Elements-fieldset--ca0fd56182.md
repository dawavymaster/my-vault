---
title: MDN — `<fieldset>` HTML field set element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1c05c1cc01497340b26baa9b6993078745904e05638779391928e8182e93ee9c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 794
---

# MDN — `<fieldset>` HTML field set element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLFieldSetElement](../web-api/Web-API-HTMLFieldSetElement--659ecf7946.md) · [HTMLFormElement: elements property](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md) · [ARIA: group role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) · [ARIA: radiogroup role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md) · [Block formatting context](../web-css/Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/fieldset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/fieldset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.fieldset`

## Reference text

The **`<fieldset>`** [HTML](Web-HTML--861c0fcac6.md) element is used to group several controls as well as labels ([label](Web-HTML-Reference-Elements-label--70bed8b2b6.md)) within a web form.

[MDN InteractiveExample — HTML Demo: &lt;fieldset&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset)

```html interactive-example
<form>
  <fieldset>
    <legend>Choose your favorite monster</legend>

    <input type="radio" id="kraken" name="monster" value="K" />
    <label for="kraken">Kraken</label><br />

    <input type="radio" id="sasquatch" name="monster" value="S" />
    <label for="sasquatch">Sasquatch</label><br />

    <input type="radio" id="mothman" name="monster" value="M" />
    <label for="mothman">Mothman</label>
  </fieldset>
</form>
```

```css interactive-example
legend {
  background-color: black;
  color: white;
  padding: 3px 6px;
}

input {
  margin: 0.4rem;
}
```

As the example above shows, the `<fieldset>` element provides a grouping for a part of an HTML form, with a nested [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element providing a caption for the `<fieldset>`. It takes few attributes, the most notable of which are `form`, which can contain the `id` of a [form](Web-HTML-Reference-Elements-form--e617bd7006.md) on the same page, allowing you to make the `<fieldset>` part of that `<form>` even if it is not nested inside it, and `disabled`, which allows you to disable the `<fieldset>` and all its contents in one go.

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md)
  - : If this Boolean attribute is set, all form controls that are descendants of the `<fieldset>`, are disabled, meaning they are not editable and won't be submitted along with the [form](Web-HTML-Reference-Elements-form--e617bd7006.md). They won't receive any browsing events, like mouse clicks or focus-related events. By default browsers display such controls grayed out. Note that form elements inside the [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element won't be disabled.
- [`form`](Web-HTML-Reference-Attributes-form--7852e01183.md)
  - : This attribute takes the value of the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute of a [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element you want the `<fieldset>` to be part of, even if it is not inside the form. Please note that usage of this is confusing — if you want the [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements inside the `<fieldset>` to be associated with the form, you need to use the `form` attribute directly on those elements. You can check which elements are associated with a form via JavaScript, using [HTMLFormElement.elements](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md).
- `name`
  - : The name associated with the group.

    > [!NOTE]
    > The caption for the fieldset is given by the first [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element nested inside it.

## Styling with CSS

There are several special styling considerations for `<fieldset>`.

Its [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value is `block` by default, and it establishes a [block formatting context](../web-css/Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md). If the `<fieldset>` is styled with an inline-level `display` value, it will behave as `inline-block`, otherwise it will behave as `block`. By default there is a `2px` `groove` border surrounding the contents, and a small amount of default padding. The element has [min-inline-size: min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size) by default.

If a [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md) is present, it is placed over the `block-start` border. The `<legend>` shrink-wraps, and also establishes a formatting context. The `display` value is blockified. (For example, `display: inline` behaves as `block`.)

There will be an anonymous box holding the contents of the `<fieldset>`, which inherits certain properties from the `<fieldset>`. If the `<fieldset>` is styled with `display: grid` or `display: inline-grid`, then the anonymous box will be a grid formatting context. If the `<fieldset>` is styled with `display: flex` or `display: inline-flex`, then the anonymous box will be a flex formatting context. Otherwise, it establishes a block formatting context.

You can feel free to style the `<fieldset>` and `<legend>` in any way you want to suit your page design.

## Examples

### Basic fieldset

This example includes a `<fieldset>` with a `<legend>`, with a single control inside it.

```html
<form action="#">
  <fieldset>
    <legend>Do you agree?</legend>
    <input type="checkbox" id="chbx" name="agree" value="Yes!" />
    <label for="chbx">I agree</label>
  </fieldset>
</form>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset)

### Disabled fieldset

This example shows a disabled `<fieldset>` with two controls inside it. Note how both the controls are disabled due to being inside a disabled `<fieldset>`.

```html
<form action="#">
  <fieldset disabled>
    <legend>Disabled login fieldset</legend>
    <div>
      <label for="name">Name: </label>
      <input type="text" id="name" value="Chris" />
    </div>
    <div>
      <label for="pwd">Archetype: </label>
      <input type="password" id="pwd" value="Wookie" />
    </div>
  </fieldset>
</form>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset)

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
        sectioning root,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >listed</a
        >,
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
        An optional [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element, followed by flow
        content.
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
          >flow content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md"><code>group</code></a></td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md"><code>radiogroup</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>, <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLFieldSetElement](../web-api/Web-API-HTMLFieldSetElement--659ecf7946.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset)

## See also

- The [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element
- The [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element
- The [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) element
- The [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element
