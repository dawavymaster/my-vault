---
title: MDN — `<form>` HTML form element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 63afa4dcaf59c74e5287b2d58de6d422f3fdf398a6d06b8681f898d978ca4946
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1324
---

# MDN — `<form>` HTML form element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [Document: forms property](../web-api/Web-API-Document-forms--e5a5a790e6.md) · [HTMLFormElement](../web-api/Web-API-HTMLFormElement--4e7136926f.md) · [HTMLFormElement: elements property](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/form/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/form/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.form`

## Reference text

The **`<form>`** [HTML](Web-HTML--861c0fcac6.md) element represents a document section containing interactive controls for submitting information.

It is possible to use the [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS [pseudo-classes](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) to style a `<form>` element based on whether the [elements](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md) inside the form are valid.

[MDN InteractiveExample — HTML Demo: &lt;form&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form)

```html interactive-example
<form action="" method="get" class="form-example">
  <div class="form-example">
    <label for="name">Enter your name: </label>
    <input type="text" name="name" id="name" required />
  </div>
  <div class="form-example">
    <label for="email">Enter your email: </label>
    <input type="email" name="email" id="email" required />
  </div>
  <div class="form-example">
    <input type="submit" value="Subscribe!" />
  </div>
</form>
```

```js interactive-example
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

```css interactive-example
form.form-example {
  display: table;
}

div.form-example {
  display: table-row;
}

label,
input {
  display: table-cell;
  margin-bottom: 10px;
}

label {
  padding-right: 10px;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `accept` *[deprecated]*
  - : Comma-separated [content types](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) the server accepts.

    > [!NOTE]
    > **This attribute has been deprecated and should not be used.** Instead, use the [`accept`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute on `<input type=file>` elements.

- `accept-charset`
  - : The [character encoding](https://developer.mozilla.org/en-US/docs/Glossary/character%20encoding) accepted by the server.
    The specification allows a single case-insensitive value of `"UTF-8"`, reflecting the ubiquity of this encoding (historically multiple character encodings could be specified as a comma-separated or space-separated list).

- `autocapitalize`
  - : Controls whether inputted text is automatically capitalized and, if so, in what manner. See the [`autocapitalize`](Web-HTML-Reference-Global_attributes-autocapitalize--e7be1c530e.md) global attribute page for more information.

- [`autocomplete`](Web-HTML-Reference-Attributes-autocomplete--34152da029.md)
  - : Indicates whether input elements can by default have their values automatically completed by the browser. `autocomplete` attributes on form elements override it on `<form>`. Possible values:
    - `off`: The browser may not automatically complete entries. (Browsers tend to ignore this for suspected login forms; see [Managing autofill for login fields](../web-security/Web-Security-Practical_implementation_guides-Turning_off_form_aut--3a185f1283.md).)
    - `on`: The browser may automatically complete entries.

- `name`
  - : The name of the form. The value must not be the empty string, and must be unique among the `form` elements in the forms collection that it is in, if any. The name becomes a property of the [Window](../web-api/Web-API-Window--0813be973f.md), [Document](../web-api/Web-API-Document--50ea3a2869.md), and [document.forms](../web-api/Web-API-Document-forms--e5a5a790e6.md) objects, containing a reference to the form element.

- [`rel`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md)
  - : Controls the annotations and what kinds of links the form creates. Annotations include [`external`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), [`nofollow`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), [`opener`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), [`noopener`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), and [`noreferrer`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md). Link types include [`help`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), [`prev`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), [`next`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), [`search`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), and [`license`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md). The [`rel`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md) value is a space-separated list of these enumerated values.

### Attributes for form submission

The following attributes control behavior during form submission.

- `action`
  - : The URL that processes the form submission. This value can be overridden by a [`formaction`](Web-HTML-Reference-Elements-button--7f37a65258.md) attribute on a [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md), or [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) element. This attribute is ignored when `method="dialog"` is set.
- `enctype`
  - : If the value of the `method` attribute is `post`, `enctype` is the [MIME type](https://en.wikipedia.org/wiki/Mime_type) of the form submission. Possible values:
    - `application/x-www-form-urlencoded`: The default value.
    - `multipart/form-data`: Use this if the form contains [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements with `type=file`.
    - `text/plain`: Useful for debugging purposes.

    This value can be overridden by [`formenctype`](Web-HTML-Reference-Elements-button--7f37a65258.md) attributes on [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md), or [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) elements.

- `method`
  - : The [HTTP](../web-http/Web-HTTP--b32a60486b.md) method to submit the form with.
    The only allowed methods/values are (case insensitive):
    - `post`: The [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) method; form data sent as the [request body](https://developer.mozilla.org/en-US/docs/Web/API/Request/body).
    - `get` (default): The [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md); form data appended to the `action` URL with a `?` separator. Use this method when the form [has no side effects](../glossary/Glossary-Idempotent--1653046f47.md).
    - `dialog`: When the form is inside a [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md), closes the dialog and causes a `submit` event to be fired on submission, without submitting data or clearing the form.

    This value is overridden by [`formmethod`](Web-HTML-Reference-Elements-button--7f37a65258.md) attributes on [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md), or [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) elements.

- `novalidate`
  - : This Boolean attribute indicates that the form shouldn't be validated when submitted. If this attribute is not set (and therefore the form **_is_** validated), it can be overridden by a [`formnovalidate`](Web-HTML-Reference-Elements-button--7f37a65258.md) attribute on a [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md), or [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) element belonging to the form.
- `target`
  - : Indicates where to display the response after submitting the form. It is a name/keyword for a _browsing context_ (for example, tab, window, or iframe). The following keywords have special meanings:
    - `_self` (default): Load into the same browsing context as the current one.
    - `_blank`: Load into a new unnamed browsing context. This provides the same behavior as setting [`rel="noopener"`](#rel) which does not set [`window.opener`](../web-api/Web-API-Window-opener--18af04cafb.md).
    - `_parent`: Load into the parent browsing context of the current one. If no parent, behaves the same as `_self`.
    - `_top`: Load into the top-level browsing context (i.e., the browsing context that is an ancestor of the current one and has no parent). If no parent, behaves the same as `_self`.
    - `_unfencedTop`: Load the response from a form inside an embedded [fenced frame](https://developer.mozilla.org/en-US/docs/Web/API/Fenced_frame_API) into the top-level frame (i.e., traversing beyond the root of the fenced frame, unlike other reserved destinations). Only available inside fenced frames.

    This value can be overridden by a [`formtarget`](Web-HTML-Reference-Elements-button--7f37a65258.md) attribute on a [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md), or [`<input type="image">`](Web-HTML-Reference-Elements-input-image--550bb35701.md) element.

## Examples

```html
<!-- Form which will send a GET request to the current URL -->
<form method="get">
  <label>
    Name:
    <input name="submitted-name" autocomplete="name" />
  </label>
  <button>Save</button>
</form>

<!-- Form which will send a POST request to the current URL -->
<form method="post">
  <label>
    Name:
    <input name="submitted-name" autocomplete="name" />
  </label>
  <button>Save</button>
</form>

<!-- Form with fieldset, legend, and label -->
<form method="post">
  <fieldset>
    <legend>Do you agree to the terms?</legend>
    <label><input type="radio" name="radio" value="yes" /> Yes</label>
    <label><input type="radio" name="radio" value="no" /> No</label>
  </fieldset>
</form>
```

```js hidden
document.querySelectorAll("form").forEach((form) => {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
  });
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">palpable content</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>, but not containing <code>&#x3C;form></code> elements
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
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">flow content</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md">form</a></code>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md">search</a></code>,
        <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>
         or <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLFormElement](../web-api/Web-API-HTMLFormElement--4e7136926f.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form)

## See also

- [HTML forms guide](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
- Other elements that are used when creating forms: [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md), [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md), [meter](Web-HTML-Reference-Elements-meter--b17168a103.md), [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md), [option](Web-HTML-Reference-Elements-option--fc17878b99.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).
- Getting a list of the elements in the form: [HTMLFormElement.elements](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md)
- [ARIA: Form role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md)
- [ARIA: Search role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md)
