---
title: MDN — `<li>` HTML list item element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/li
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b1b848697e66da311b4ee78a68a6945d253a4fe7ca3f5144e093e6f3b2bb0848
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 636
---

# MDN — `<li>` HTML list item element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: listitem role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md) · [ARIA: menuitem role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md) · [ARIA: menuitemcheckbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md) · [ARIA: menuitemradio role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md) · [ARIA: option role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/li) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/li/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/li/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.li`

## Reference text

The **`<li>`** [HTML](Web-HTML--861c0fcac6.md) element is used to represent an item in a list. It must be contained in a parent element: an ordered list ([ol](Web-HTML-Reference-Elements-ol--d71f44885f.md)), an unordered list ([ul](Web-HTML-Reference-Elements-ul--e22f246f51.md)), or a menu ([menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md)). In menus and unordered lists, list items are usually displayed using bullet points. In ordered lists, they are usually displayed with an ascending counter on the left, such as a number or letter.

[MDN InteractiveExample — HTML Demo: &lt;li&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/li)

```html interactive-example
<p>Apollo astronauts:</p>

<ul>
  <li>Neil Armstrong</li>
  <li>Alan Bean</li>
  <li>Peter Conrad</li>
  <li>Edgar Mitchell</li>
  <li>Alan Shepard</li>
</ul>
```

```css interactive-example
p,
li {
  font:
    1rem "Fira Sans",
    sans-serif;
}

p {
  font-weight: bold;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `value`
  - : This integer attribute indicates the current ordinal value of the list item as defined by the [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md) element. The only allowed value for this attribute is a number, even if the list is displayed with Roman numerals or letters. List items that follow this one continue numbering from the value set. This attribute has no meaning for unordered lists ([ul](Web-HTML-Reference-Elements-ul--e22f246f51.md)) or for menus ([menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md)).
- `type` *[deprecated]*
  - : This character attribute indicates the numbering type:
    - `a`: lowercase letters
    - `A`: uppercase letters
    - `i`: lowercase Roman numerals
    - `I`: uppercase Roman numerals
    - `1`: numbers

    This type overrides the one used by its parent [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md) element, if any.

    > [!NOTE]
    > This attribute has been deprecated; use the CSS [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property instead.

## Examples

For more detailed examples, see the [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md) and [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md) pages.

### Ordered list

```html
<ol>
  <li>first item</li>
  <li>second item</li>
  <li>third item</li>
</ol>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/li)

### Ordered list with a custom value

```html
<ol type="I">
  <li value="3">third item</li>
  <li>fourth item</li>
  <li>fifth item</li>
</ol>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/li)

### Unordered list

```html
<ul>
  <li>first item</li>
  <li>second item</li>
  <li>third item</li>
</ul>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/li)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>None.</td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The end tag can be omitted if the list item is immediately followed by
        another <code>&lt;li&gt;</code> element, or if there is no more
        content in its parent element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        An [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md), [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md), or
        [menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md) element. Though not a conforming usage,
        the obsolete [dir](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dir) can also be a parent.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md"
            >listitem</a
          ></code
        >
        when child of an
        <code><a href="Web-HTML-Reference-Elements-ol--d71f44885f.md">ol</a></code
        >, <code><a href="Web-HTML-Reference-Elements-ul--e22f246f51.md">ul</a></code> or
        <code><a href="Web-HTML-Reference-Elements-menu--5ecc8573d8.md">menu</a></code>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md"><code>menuitem</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md"><code>menuitemcheckbox</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md"><code>menuitemradio</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md"><code>option</code></a>,
        <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md"><code>radio</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md"><code>separator</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md"><code>tab</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-treeitem_role--078754127f.md"><code>treeitem</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLLIElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLIElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/li)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/li)

## See also

- Other list-related HTML Elements: [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md), [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md), [menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md), and the obsolete [dir](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dir);
- CSS properties that may be specially useful to style the `<li>` element:
  - the [list-style](../web-css/Web-CSS-Reference-Properties-list-style--6a9651798c.md) property, to choose the way the ordinal is displayed,
  - [CSS counters](../web-css/Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md), to handle complex nested lists,
  - the [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property, to control the indent of the list item.
