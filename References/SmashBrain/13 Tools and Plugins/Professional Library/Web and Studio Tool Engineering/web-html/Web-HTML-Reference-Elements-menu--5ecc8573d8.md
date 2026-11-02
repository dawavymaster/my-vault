---
title: MDN — `<menu>` HTML menu element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/menu
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84cbea28285d457c67142ca7118f0ee4e2beb2d8d1cdf1ee04bf5b53602b83c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 562
---

# MDN — `<menu>` HTML menu element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: group role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [ARIA: list role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) · [ARIA: listbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md) · [ARIA: menu role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) · [ARIA: menubar role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/menu) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/menu/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/menu/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.menu`

## Reference text

The **`<menu>`** [HTML](Web-HTML--861c0fcac6.md) element is described in the HTML specification as a semantic alternative to [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md), but treated by browsers (and exposed through the accessibility tree) as no different than [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md). It represents an unordered list of items (which are represented by [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements).

[MDN InteractiveExample — HTML Demo: &lt;menu&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/menu)

```html interactive-example
<div class="news">
  <a href="#">NASA's Webb Delivers Deepest Infrared Image of Universe Yet</a>
  <menu>
    <li><button id="save">Save for later</button></li>
    <li><button id="share">Share this news</button></li>
  </menu>
</div>
```

```css interactive-example
.news {
  background-color: bisque;
  padding: 1em;
  border: solid thin black;
}

menu {
  list-style-type: none;
  display: flex;
  padding: 0;
  margin-bottom: 0;
  gap: 1em;
}
```

## Attributes

This element also accepts the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `compact` *[deprecated]*
  - : This Boolean attribute hints that the list should be rendered in a compact style. The interpretation of this attribute is browser-specific. Use [CSS](../web-css/Web-CSS--2f6ea8623d.md) instead: to give a similar effect as the `compact` attribute, the CSS property [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) can be used with a value of `80%`.

## Usage notes

The `<menu>` and [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md) elements both represent an unordered list of items. The key difference is that [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md) primarily contains items for display, while `<menu>` represents a toolbar containing commands that the user can perform or activate.

> [!NOTE]
> In early versions of the HTML specification, the `<menu>` element had an additional use case as a context menu. This functionality is considered obsolete and is not in the specification.

## Examples

### Toolbar

In this example, a `<menu>` is used to create a toolbar for an editing application.

#### HTML

```html
<menu>
  <li><button onclick="copy()">Copy</button></li>
  <li><button onclick="cut()">Cut</button></li>
  <li><button onclick="paste()">Paste</button></li>
</menu>
```

Note that this is functionally no different from:

```html
<ul>
  <li><button onclick="copy()">Copy</button></li>
  <li><button onclick="cut()">Cut</button></li>
  <li><button onclick="paste()">Paste</button></li>
</ul>
```

#### CSS

```css
menu,
ul {
  display: flex;
  list-style: none;
  padding: 0;
  width: 400px;
}

li {
  flex-grow: 1;
}

button {
  width: 100%;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/menu)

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
        <p>
          <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
            >Flow content</a
          >. If the element's children include at least one
          [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) element:
          <a
            href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
            >Palpable content</a
          >.
        </p>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <p>
          Zero or more occurrences of [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md),
          [script](Web-HTML-Reference-Elements-script--95b9671d49.md), and
          [template](Web-HTML-Reference-Elements-template--d459404402.md).
        </p>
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
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md"
            >listbox</a
          ></code
        >, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md"><code>menu</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md"><code>menubar</code></a>,
        <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md"><code>radiogroup</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md"><code>tablist</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-toolbar_role--a7c3f46f37.md"><code>toolbar</code></a> or <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md"><code>tree</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLMenuElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMenuElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/menu)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/menu)

## See also

- Other list-related HTML Elements: [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md), [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md), and [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md).
