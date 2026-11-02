---
title: MDN — `<selectedcontent>` HTML selected option display element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/selectedcontent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4ba078fbfb2045ee4852ec45494c3d60a2969e1b1718a13f54db14df25ef873
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 631
---

# MDN — `<selectedcontent>` HTML selected option display element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [HTMLElement: change event](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [Node: cloneNode() method](../web-api/Web-API-Node-cloneNode--b6cfc0a660.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<button>` HTML button element](Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/selectedcontent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/selectedcontent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/selectedcontent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.selectedcontent`

## Reference text

The **`<selectedcontent>`** [HTML](Web-HTML--861c0fcac6.md) is used inside a [select](Web-HTML-Reference-Elements-select--5496a62684.md) element to display the contents of its currently selected [option](Web-HTML-Reference-Elements-option--fc17878b99.md) within its first child [button](Web-HTML-Reference-Elements-button--7f37a65258.md). This enables you to style all parts of a `<select>` element, referred to as "[customizable selects](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)".

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Description

You use the `<selectedcontent>` element as the only child of a [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element, which must be the first child of the [select](Web-HTML-Reference-Elements-select--5496a62684.md) element. Any [option](Web-HTML-Reference-Elements-option--fc17878b99.md) element, the only other valid child of `<select>`, must come after the `<button>` and nested `<selectedcontent>` pair.

```html
<select>
  <button>
    <selectedcontent></selectedcontent>
  </button>
  <option></option>
  ...
</select>
```

### How `<selectedcontent>` works behind the scenes

The `<selectedcontent>` element contains a clone of the content of the currently selected [option](Web-HTML-Reference-Elements-option--fc17878b99.md). The browser renders this clone using [cloneNode()](../web-api/Web-API-Node-cloneNode--b6cfc0a660.md). When the selected `<option>` changes, such as during a [`change`](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) event, the contents of `<selectedcontent>` are replaced with a clone of the newly selected `<option>`. Being aware of this behavior is important, especially when working with dynamic content.

> [!WARNING]
> Since the browser updates `<selectedcontent>` only when the selected `<option>` changes, any dynamic modifications to the content of the selected `<option>` after the `<select>` is rendered won't be cloned to `<selectedcontent>`. You'll need to update `<selectedcontent>` manually. Watch out if you're using any of the popular front-end JavaScript frameworks where `<option>` elements are updated dynamically after the initial render–the result may not match what you expect in `<selectedcontent>`.

### `<selectedcontent>` inertness

By default, any `<button>` inside a `<select>` element is [inert](Web-HTML-Reference-Global_attributes-inert--6c86944128.md). As a result, all content inside that button—including `<selectedcontent>`—is also inert.
This means users can't interact with or focus on content inside `<selectedcontent>`.

### Styling the selected option's content with CSS

You can target the content of the currently selected `<option>` element and style how it appears inside the select button. Styling the button doesn't affect the styling of the content of the `<option>` that was cloned. This lets you customize how the selected option appears in the button, separately from how it appears in the drop-down list.

For example, your `<option>` elements may contain icons, images, or even videos that render nicely inside the drop-down, but could cause the select `<button>` to increase in size, look untidy, and affect the surrounding layout. By targeting the content inside `<selectedcontent>`, you can hide elements such as images in the button, without affecting how they appear in the drop-down, as shown in the following snippet:

```css
selectedcontent img {
  display: none;
}
```

> [!NOTE]
> If the `<button>` and/or `<selectedcontent>` elements are not included inside `<select>`, the browser creates an implicit `<button>` to display the contents of the selected `<option>`. This fallback button cannot be targeted with CSS using the `button` or `selectedcontent` type selector.

## Examples

You can see a full example that includes the `<selectedcontent>` element in our [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) guide.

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
       None
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        Mirrors content from the selected [option](Web-HTML-Reference-Elements-option--fc17878b99.md).
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        A [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element that is the first child of a [select](Web-HTML-Reference-Elements-select--5496a62684.md) element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        None
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        None
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLSelectedContentElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectedContentElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/selectedcontent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/selectedcontent)

## See also

- The [select](Web-HTML-Reference-Elements-select--5496a62684.md) element
- The [option](Web-HTML-Reference-Elements-option--fc17878b99.md) element
- The [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md) element
- [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)
