---
title: MDN — `<progress>` HTML progress indicator element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d80c77b4e432fe854a80628310f26700fe39d6e9d0a0cb09ac4d6af0f99f091e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 592
---

# MDN — `<progress>` HTML progress indicator element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-busy attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md) · [ARIA: aria-describedby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-label attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: progressbar role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md) · [Creating vertical form controls](../web-css/Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/progress/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/progress/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.progress`

## Reference text

The **`<progress>`** [HTML](Web-HTML--861c0fcac6.md) element displays an indicator showing the completion progress of a task, typically displayed as a progress bar.

[MDN InteractiveExample — HTML Demo: &lt;progress&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress)

```html interactive-example
<label for="file">File progress:</label>

<progress id="file" max="100" value="70">70%</progress>
```

```css interactive-example
label {
  padding-right: 10px;
  font-size: 1rem;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)
  - : This attribute describes how much work the task indicated by the `progress` element requires. The `max` attribute, if present, must have a value greater than `0` and be a valid floating point number. The default value is `1`.
- `value`
  - : This attribute specifies how much of the task that has been completed. It must be a valid floating point number between `0` and `max`, or between `0` and `1` if `max` is omitted. If there is no `value` attribute, the progress bar is indeterminate; this indicates that an activity is ongoing with no indication of how long it is expected to take.

> [!NOTE]
> Unlike the [meter](Web-HTML-Reference-Elements-meter--b17168a103.md) element, the minimum value is always 0, and the `min` attribute is not allowed for the `<progress>` element.

> [!NOTE]
> The [:indeterminate](../web-css/Web-CSS-Reference-Selectors--indeterminate--1a79eeb29a.md) pseudo-class can be used to match against indeterminate progress bars. To change the progress bar to indeterminate after giving it a value you must remove the value attribute with [element.removeAttribute('value')](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttribute).

## Accessibility

### Labeling

In most cases you should provide an accessible label when using `<progress>`. While you can use the standard ARIA labeling attributes [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-label`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) as you would for any element with `role="progressbar"`, when using `<progress>` you can alternatively use the [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) element.

> [!NOTE]
> Text placed between the element's tags is not an accessible label, it is only recommended as a fallback for old browsers that do not support this element.

#### Examples

```html
<label>
  Uploading Document: <progress value="70" max="100">70 %</progress>
</label>

<!-- OR -->
<br />

<label for="progress-bar">Uploading Document</label>
<progress id="progress-bar" value="70" max="100">70 %</progress>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress)

### Describing a particular region

If the `<progress>` element is describing the loading progress of a section of a page, use [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) to point to the status, and set [`aria-busy="true"`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md) on the section that is being updated, removing the `aria-busy` attribute when it has finished loading.

#### Examples

```html
<div aria-busy="true" aria-describedby="progress-bar">
  <!-- content is for this region is loading -->
</div>

<!-- ... -->

<progress id="progress-bar" aria-label="Content loading…"></progress>
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress)

## Examples

```html
<progress value="70" max="100">70 %</progress>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>, labelable content,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">palpable content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Phrasing content</a>, but there must be no <code>&#x3C;progress></code> element among its
        descendants.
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
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md"><code>progressbar</code></a></td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLProgressElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLProgressElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress)

## See also

- [Creating vertical form controls](../web-css/Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md)
- [meter](Web-HTML-Reference-Elements-meter--b17168a103.md)
- [:indeterminate](../web-css/Web-CSS-Reference-Selectors--indeterminate--1a79eeb29a.md)
- [-moz-orient](https://developer.mozilla.org/en-US/docs/Web/CSS/-moz-orient)
- [::-moz-progress-bar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-progress-bar)
- [::-webkit-progress-bar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-progress-bar)
- [::-webkit-progress-value](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-progress-value)
- [::-webkit-progress-inner-element](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-progress-inner-element)
