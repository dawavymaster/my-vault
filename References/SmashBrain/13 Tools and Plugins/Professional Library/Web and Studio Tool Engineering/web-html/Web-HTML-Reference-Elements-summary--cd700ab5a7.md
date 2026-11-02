---
title: MDN — `<summary>` HTML disclosure summary element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 026cadaaaf397ff55e26f69ba2493b9034077b9c26f298cbbed4338c811498ac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 867
---

# MDN — `<summary>` HTML disclosure summary element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: toggle event](../web-api/Web-API-HTMLElement-toggle_event--dcf21abbcc.md) · [ARIA: button role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md) · [CSS selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md) · [`content` CSS property](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) · [`list-style` CSS property](../web-css/Web-CSS-Reference-Properties-list-style--6a9651798c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/summary/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/summary/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.summary`

## Reference text

The **`<summary>`** [HTML](Web-HTML--861c0fcac6.md) element specifies a summary, caption, or legend for a [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md) element's disclosure box. Clicking the `<summary>` element toggles the state of the parent `<details>` element open and closed.

[MDN InteractiveExample — HTML Demo: &lt;summary&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary)

```html interactive-example
<details>
  <summary>
    I have keys but no doors. I have space but no room. You can enter but can't
    leave. What am I?
  </summary>
  A keyboard.
</details>
```

```css interactive-example
details {
  border: 1px solid #aaaaaa;
  border-radius: 4px;
  padding: 0.5em 0.5em 0;
}

summary {
  font-weight: bold;
  margin: -0.5em -0.5em 0;
  padding: 0.5em;
}

details[open] {
  padding: 0.5em;
}

details[open] summary {
  border-bottom: 1px solid #aaaaaa;
  margin-bottom: 0.5em;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

The `<summary>` element's contents can be any heading content, plain text, or HTML that can be used within a paragraph.

A `<summary>` element may _only_ be used as the first child of a `<details>` element. When the user clicks on the summary, the parent `<details>` element is toggled open or closed, and then a [toggle](../web-api/Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event is sent to the `<details>` element, which can be used to let you know when this state change occurs.

The content of the `<details>` provides the [accessible description](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20description) for the `<summary>`.

### Default label text

If a `<details>` element's first child is not a `<summary>` element, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) will use a default string (typically "Details") as the label for the disclosure box.

### Default style

Per the HTML specification, the default style for `<summary>` elements includes `display: list-item`. This makes it possible to change or remove the icon displayed as the disclosure widget next to the label from the default, which is typically a triangle.

You can also change the style to `display: block` to remove the disclosure triangle.

See the [Browser compatibility](#browser_compatibility) section for details, as not all browsers support full functionality of this element yet.

For WebKit-based browsers, such as Safari, it is possible to control the icon display through the non-standard CSS pseudo-element `::-webkit-details-marker`. To remove the disclosure triangle, use `summary::-webkit-details-marker { display: none }`.

## Examples

Below are some examples showing `<summary>` in use. You can find more examples in the documentation for the [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md) element.

### Basic example

A basic example showing the use of `<summary>` in a [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md) element:

```html
<details open>
  <summary>Overview</summary>
  <ol>
    <li>Cash on hand: $500.00</li>
    <li>Current invoice: $75.30</li>
    <li>Due date: 5/6/19</li>
  </ol>
</details>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary)

### Summaries as headings

You can use heading elements in `<summary>`, like this:

```html
<details open>
  <summary><h4>Overview</h4></summary>
  <ol>
    <li>Cash on hand: $500.00</li>
    <li>Current invoice: $75.30</li>
    <li>Due date: 5/6/19</li>
  </ol>
</details>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary)

This currently has some spacing issues that could be addressed using CSS.

> [!WARNING]
> The role assigned to the `<summary>` element varies across browsers. Some still assign it a default [`button`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md) role, which removes all roles from its children. This inconsistency can cause issues for users of assistive technologies such as screen readers (`<h4>` in the previous example will have its role removed and will not be treated as a heading for these users). You should test your `<summary>` implementation on multiple platforms to ensure there's consistent accessibility support.

### HTML in summaries

This example adds some semantics to the `<summary>` element to indicate the label as important:

```html
<details open>
  <summary><strong>Overview</strong></summary>
  <ol>
    <li>Cash on hand: $500.00</li>
    <li>Current invoice: $75.30</li>
    <li>Due date: 5/6/19</li>
  </ol>
</details>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary)

### Changing the summary's icon

The `<summary>` element's marker, the disclosure triangle, can be customized with CSS. The marker can be targeted using the [::marker](../web-css/Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-element. which accepts the [list-style](../web-css/Web-CSS-Reference-Properties-list-style--6a9651798c.md) shorthand property and its longhand component properties, such as [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md). This enables changing the triangle to an image (usually with [list-style-image](../web-css/Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md)) or a string (including emojis). In this example, we replace the content of one disclosure widget and remove the icon from another by setting `list-style: none` before adding a custom disclosure icon via generated content.

#### CSS

In the first disclosure widget, we style the `::marker`, changing the [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) based on the `<details>` element's `[open]` attribute. For the second widget, we remove the marker with `list-style` properties, then add styled generated content with the [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-element. We also include styles for `::-webkit-details-marker` to target Safari. The selector for the browser-specific pseudo-element is included in an [:is()](../web-css/Web-CSS-Reference-Selectors--is--4becd998bb.md) pseudo-class so it doesn't invalidate the selector list.

```css
details {
  font-size: 1rem;
  font-family: "Open Sans", "Calibri", sans-serif;
  border: solid;
  padding: 2px 6px;
  margin-bottom: 1em;
}

details:first-of-type summary::marker,
:is(::-webkit-details-marker) {
  content: "+ ";
  font-family: monospace;
  color: red;
  font-weight: bold;
}

details[open]:first-of-type summary::marker {
  content: "− ";
}

details:last-of-type summary {
  list-style: none;
  &::after {
    content: "+";
    color: white;
    background-color: darkgreen;
    border-radius: 1em;
    font-weight: bold;
    padding: 0 5px;
    margin-inline-start: 5px;
  }
  [open] &::after {
    content: "−";
  }
}
details:last-of-type summary::-webkit-details-marker {
  display: none;
}
```

The CSS includes the `[open]` [attribute selector](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md), matching only when the `open` attribute is present (when the `<details>` are open). The [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type) and [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type) pseudo-classes target the first and sibling elements of the same type. We included the prefixed `-webkit-` pseudo-element within a [:is()](../web-css/Web-CSS-Reference-Selectors--is--4becd998bb.md) pseudo-class as it takes a [forgiving selector list](../web-css/Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md), so if the prefixed pseudo-element is invalid in a browser, the whole selector block will not be invalid. We also used CSS [nesting](../web-css/Web-CSS-Reference-Selectors-Nesting_selector--a4356351ae.md). See the [CSS selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md) module.

#### HTML

```html-nolint
<h1>Quotes from Helen Keller</h1>

<details>
  <summary>On women's rights</summary>
  <p>
    <q>We have prayed, we have coaxed, we have begged, for the vote, with the
      hope that men, out of chivalry, would bestow equal rights upon women and
      take them into partnership in the affairs of the state. We hoped that
      their common sense would triumph over prejudices and stupidity. We thought
      their boasted sense of justice would overcome the errors that so often
      fetter the human spirit; but we have always gone away empty-handed. We
      shall beg no more.</q>
  </p>
</details>

<details>
  <summary>On optimism</summary>
  <p>
    <q>Optimism is the faith that leads to achievement; nothing can be done
      without hope.</q>
  </p>
</details>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary)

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
        none
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Phrasing content</a
        >, optionally intermixed with
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Heading content</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None; both the start tag and the end tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>The [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md) element.</td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td> <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role">No corresponding role</a></td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary)

## See also

- [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md)
