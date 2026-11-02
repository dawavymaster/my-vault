---
title: MDN — `<ol>` HTML ordered list element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4468fdcd9eeca87d36b9225c4cf13dce98d20f9a655a38c4ca03ddfc5f3ad264
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 814
---

# MDN — `<ol>` HTML ordered list element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLOListElement](../web-api/Web-API-HTMLOListElement--deb88a2e87.md) · [ARIA: group role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [ARIA: list role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) · [ARIA: listbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md) · [ARIA: menu role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) · [ARIA: menubar role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/ol/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/ol/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.ol`

## Reference text

The **`<ol>`** [HTML](Web-HTML--861c0fcac6.md) element represents an ordered list of items — typically rendered as a numbered list.

[MDN InteractiveExample — HTML Demo: &lt;ol&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol)

```html interactive-example
<ol>
  <li>Mix flour, baking powder, sugar, and salt.</li>
  <li>In another bowl, mix eggs, milk, and oil.</li>
  <li>Stir both mixtures together.</li>
  <li>Fill muffin tray 3/4 full.</li>
  <li>Bake for 20 minutes.</li>
</ol>
```

```css interactive-example
li {
  font:
    1rem "Fira Sans",
    sans-serif;
  margin-bottom: 0.5rem;
}
```

## Attributes

This element also accepts the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `compact` *[deprecated]* [Upstream template: non-standard_inline]
  - : This Boolean attribute hints that the list should be rendered in a compact style. The interpretation of this attribute is browser-specific. Use [CSS](../web-css/Web-CSS--2f6ea8623d.md) instead: to give a similar effect as the `compact` attribute, the CSS property [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) can be used with a value of `80%`.
- `reversed`
  - : This Boolean attribute specifies that the list's items are in reverse order. Items will be numbered from high to low.
- `start`
  - : An integer to start counting from for the list items. Always an Arabic numeral (1, 2, 3, etc.), even when the numbering `type` is letters or Roman numerals. For example, to start numbering elements from the letter "d" or the Roman numeral "iv," use `start="4"`.
- `type`
  - : Sets the numbering type:
    - `a` for lowercase letters
    - `A` for uppercase letters
    - `i` for lowercase Roman numerals
    - `I` for uppercase Roman numerals
    - `1` for numbers (default)

    The specified type is used for the entire list unless a different [`type`](Web-HTML-Reference-Elements-li--0c366cd0ed.md) attribute is used on an enclosed [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) element.

    > [!NOTE]
    > Unless the type of the list number matters (like legal or technical documents where items are referenced by their number/letter), use the CSS [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property instead.

## Usage notes

Typically, ordered list items display with a preceding [marker](../web-css/Web-CSS-Reference-Selectors--marker--63e857b3fa.md), such as a number or letter.

The `<ol>` and [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md) (or the synonym [menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md)) elements may nest as deeply as desired, alternating between `<ol>`, `<ul>` (or `<menu>`) as needed. To nest a list, place it inside an [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) element of the parent list; a list element can not be a direct child of another `<ul>` or `<ol>`.

The `<ol>` and [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md) elements both represent a list of items. The difference is with the `<ol>` element, the order is meaningful. For example:

- Steps in a recipe
- Turn-by-turn directions
- The list of ingredients in decreasing proportion on nutrition information labels

To determine which list to use, try changing the order of the list items; if the meaning changes, use the `<ol>` element — otherwise you can use [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md) otherwise, or [menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md) if your list is a menu.

## Examples

### Basic example

```html
<ol>
  <li>Fee</li>
  <li>Fi</li>
  <li>Fo</li>
  <li>Fum</li>
</ol>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol)

### Using Roman Numeral type

```html
<ol type="i">
  <li>Introduction</li>
  <li>List of Grievances</li>
  <li>Conclusion</li>
</ol>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol)

### Using the start attribute

```html
<p>Finishing places of contestants not in the winners' circle:</p>

<ol start="4">
  <li>Speedwalk Stu</li>
  <li>Saunterin' Sam</li>
  <li>Slowpoke Rodriguez</li>
</ol>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol)

### Nesting lists

```html
<ol>
  <li>first item</li>
  <li>
    second item
    <!-- closing </li> tag is not here! -->
    <ol>
      <li>second item first subitem</li>
      <li>second item second subitem</li>
      <li>second item third subitem</li>
    </ol>
  </li>
  <!-- Here's the closing </li> tag -->
  <li>third item</li>
</ol>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol)

### Unordered list inside ordered list

```html
<ol>
  <li>first item</li>
  <li>
    second item
    <!-- closing </li> tag is not here! -->
    <ul>
      <li>second item first subitem</li>
      <li>second item second subitem</li>
      <li>second item third subitem</li>
    </ul>
  </li>
  <!-- Here's the closing </li> tag -->
  <li>third item</li>
</ol>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol)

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
        >, and if the <code>&#x3C;ol></code> element's children include at least
        one [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) element,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >palpable content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        Zero or more [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md),
        [script](Web-HTML-Reference-Elements-script--95b9671d49.md) and
        [template](Web-HTML-Reference-Elements-template--d459404402.md) elements.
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
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md"
            >list</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/directory_role"><code>directory</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md"><code>group</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md"><code>listbox</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md"><code>menu</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md"><code>menubar</code></a>, <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md"><code>radiogroup</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md"><code>tablist</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-toolbar_role--a7c3f46f37.md"><code>toolbar</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md"><code>tree</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLOListElement](../web-api/Web-API-HTMLOListElement--deb88a2e87.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ol)

## See also

- Other list-related HTML Elements: [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md), [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md), [menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md)
- CSS properties that may be specially useful to style the `<ol>` element:
  - the [list-style](../web-css/Web-CSS-Reference-Properties-list-style--6a9651798c.md) property, to choose the way the ordinal displays
  - [CSS counters](../web-css/Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md), to handle complex nested lists
  - the [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) property, to simulate the deprecated `compact` attribute
  - the [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property, to control the list indentation
