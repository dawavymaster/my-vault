---
title: MDN — `<ul>` HTML unordered list element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ul
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0b6803e98678d22a774fd80184ea973b52aed2478fc9cb5ff6ace99c8053029d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 777
---

# MDN — `<ul>` HTML unordered list element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: group role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [ARIA: list role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) · [ARIA: listbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md) · [ARIA: menu role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) · [ARIA: menubar role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ul) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/ul/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/ul/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.ul`

## Reference text

The **`<ul>`** [HTML](Web-HTML--861c0fcac6.md) element represents an unordered list of items, typically rendered as a bulleted list.

[MDN InteractiveExample — HTML Demo: &lt;ul&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ul)

```html interactive-example
<ul>
  <li>Milk</li>
  <li>
    Cheese
    <ul>
      <li>Blue cheese</li>
      <li>Feta</li>
    </ul>
  </li>
</ul>
```

```css interactive-example
li {
  list-style-type: circle;
}

li li {
  list-style-type: square;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `compact` *[deprecated]*
  - : This Boolean attribute hints that the list should be rendered in a compact style. The interpretation of this attribute is browser-specific. Use [CSS](../web-css/Web-CSS--2f6ea8623d.md) instead: to give a similar effect as the `compact` attribute, the CSS property [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) can be used with a value of `80%`.
- `type` *[deprecated]*
  - : This attribute sets the bullet style for the list. The values defined under HTML3.2 and the transitional version of HTML 4.0/4.01 are:
    - `circle`
    - `disc`
    - `square`

    A fourth bullet type has been defined in the WebTV interface, but not all browsers support it: `triangle`.

    If not present and if no [CSS](../web-css/Web-CSS--2f6ea8623d.md) [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property applies to the element, the user agent selects a bullet type depending on the nesting level of the list.

    > [!WARNING]
    > Do not use this attribute, as it has been deprecated; use the [CSS](../web-css/Web-CSS--2f6ea8623d.md) [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property instead.

## Usage notes

- The `<ul>` element is for grouping a collection of items that do not have a numerical ordering, and their order in the list is meaningless. Typically, unordered-list items are displayed with a bullet, which can be of several forms, like a dot, a circle, or a square. The bullet style is not defined in the HTML description of the page, but in its associated CSS, using the [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property.
- The `<ul>` and [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md) elements may be nested as deeply as desired. Moreover, the nested lists may alternate between `<ol>` and `<ul>` without restriction. To nest a list, place it inside an [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) element of the parent list; a `<ul>` or `<ol>` can't be a direct child of another `<ul>` or `<ol>`.
- The [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md) and `<ul>` elements both represent a list of items. They differ in that, with the [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md) element, the order is meaningful. To determine which one to use, try changing the order of the list items; if the meaning is changed, the [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md) element should be used, otherwise you can use `<ul>`.

## Examples

### Basic example

```html
<ul>
  <li>first item</li>
  <li>second item</li>
  <li>third item</li>
</ul>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ul)

### Nesting a list

```html
<ul>
  <li>first item</li>
  <li>
    second item
    <!-- Look, the closing </li> tag is not placed here! -->
    <ul>
      <li>second item first subitem</li>
      <li>
        second item second subitem
        <!-- Same for the second nested unordered list! -->
        <ul>
          <li>second item second subitem first sub-subitem</li>
          <li>second item second subitem second sub-subitem</li>
          <li>second item second subitem third sub-subitem</li>
        </ul>
      </li>
      <!-- Closing </li> tag for the li that
                  contains the third unordered list -->
      <li>second item third subitem</li>
    </ul>
    <!-- Here is the closing </li> tag -->
  </li>
  <li>third item</li>
</ul>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ul)

### Ordered list inside unordered list

```html
<ul>
  <li>first item</li>
  <li>
    second item
    <!-- Look, the closing </li> tag is not placed here! -->
    <ol>
      <li>second item first subitem</li>
      <li>second item second subitem</li>
      <li>second item third subitem</li>
    </ol>
    <!-- Here is the closing </li> tag -->
  </li>
  <li>third item</li>
</ul>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ul)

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
        >, and if the <code>&#x3C;ul></code> element's children include at least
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
      <th scope="row">DOM Interface</th>
      <td>[HTMLUListElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLUListElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ul)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ul)

## See also

- Other list-related HTML Elements: [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md), [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md), [menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md)
- CSS properties that may be specially useful to style the `<ul>` element:
  - the [list-style](../web-css/Web-CSS-Reference-Properties-list-style--6a9651798c.md) property, to choose the way the ordinal displays.
  - [CSS counters](../web-css/Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md), to handle complex nested lists.
  - the [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) property, to simulate the deprecated [`compact`](#compact) attribute.
  - the [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property, to control the list indentation.
