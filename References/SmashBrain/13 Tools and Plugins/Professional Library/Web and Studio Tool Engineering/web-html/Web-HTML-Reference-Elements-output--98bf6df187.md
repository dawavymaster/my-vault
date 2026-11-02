---
title: MDN — `<output>` HTML output element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/output
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c483619a65a13ce9a6efeb8f95660433f56adbffd3f187c1a8c3b6f834e34b0e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 561
---

# MDN — `<output>` HTML output element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLFormElement: elements property](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md) · [HTMLOutputElement](../web-api/Web-API-HTMLOutputElement--2103df8635.md) · [ARIA live regions](../web-accessibility/Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) · [ARIA: status role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/output) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/output/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/output/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.output`

## Reference text

The **`<output>`** [HTML](Web-HTML--861c0fcac6.md) element is a container element into which a site or app can inject the results of a calculation or the outcome of a user action.

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- [`for`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/for)
  - : A space-separated list of other elements' [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md)s, indicating that those elements contributed input values to (or otherwise affected) the calculation.
- [`form`](Web-HTML-Reference-Attributes-form--7852e01183.md)
  - : The [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element to associate the output with (its _form owner_). The value of this attribute must be the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of a `<form>` in the same document. (If this attribute is not set, the `<output>` is associated with its ancestor `<form>` element, if any.)

    This attribute lets you associate `<output>` elements to `<form>`s anywhere in the document, not just inside a `<form>`. It can also override an ancestor `<form>` element. The `<output>` element's name and content are not submitted when the form is submitted.

- `name`
  - : The element's name. Used in the [form.elements](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md) API.

The `<output>` value, name, and contents are NOT submitted during form submission.

## Accessibility

Many browsers implement this element as an [`aria-live`](../web-accessibility/Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) region. Assistive technology will thereby announce the results of UI interactions posted inside it without requiring that focus is switched away from the controls that produce those results.

Live-region updates are generally announced as plain text, so links, buttons, and other semantics nested inside `<output>` may not be conveyed in the announcement.

## Examples

In the following example, we provide a slider whose value can range between `0` and `100`, and an [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element into which you can enter a second number. The two numbers are added together, and the result is displayed in the `<output>` element each time the value of any of the controls changes.

```html
<input type="range" id="b" name="b" value="50" /> +
<input type="number" id="a" name="a" value="10" /> =
<output id="result" for="a b">60</output>
```

```js
const a = document.getElementById("a");
const b = document.getElementById("b");
const result = document.getElementById("result");

function updateResult() {
  const aValue = a.valueAsNumber;
  const bValue = b.valueAsNumber;
  result.value = aValue + bValue;
}

a.addEventListener("input", updateResult);
b.addEventListener("input", updateResult);

updateResult();
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/output)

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
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >listed</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >labelable</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >resettable</a
        >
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
        >.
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
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md"><code>status</code></a></td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>Any</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLOutputElement](../web-api/Web-API-HTMLOutputElement--2103df8635.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/output)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/output)
