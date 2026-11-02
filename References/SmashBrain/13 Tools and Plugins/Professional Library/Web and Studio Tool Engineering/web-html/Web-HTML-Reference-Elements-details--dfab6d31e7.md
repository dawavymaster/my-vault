---
title: MDN — `<details>` HTML details disclosure element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9774d52bab6c1051ccb00b030d68dc6ed394fe3143fd49ea7e9af452efb12d9c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 913
---

# MDN — `<details>` HTML details disclosure element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLDetailsElement](../web-api/Web-API-HTMLDetailsElement--3a63f42fb5.md) · [HTMLElement: toggle event](../web-api/Web-API-HTMLElement-toggle_event--dcf21abbcc.md) · [ARIA: group role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [`list-style-position` CSS property](../web-css/Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md) · [`list-style-type` CSS property](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) · [`::details-content` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--details-content--8112353307.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/details/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/details/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.details`

## Reference text

The **`<details>`** [HTML](Web-HTML--861c0fcac6.md) element creates a disclosure widget in which information is visible only when the widget is toggled into an open state. A summary or label must be provided using the [summary](Web-HTML-Reference-Elements-summary--cd700ab5a7.md) element.

A disclosure widget is typically presented onscreen using a small triangle that rotates (or twists) to indicate open/closed state, with a label next to the triangle. The contents of the `<summary>` element are used as the label for the disclosure widget. The contents of the `<details>` provide the [accessible description](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20description) for the `<summary>`.

[MDN InteractiveExample — HTML Demo: &lt;details&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details)

```html interactive-example
<details>
  <summary>Details</summary>
  Something small enough to escape casual notice.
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

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `open`
  - : This Boolean attribute indicates whether the details — that is, the contents of the `<details>` element — are currently visible. The details are shown when this attribute exists, or hidden when this attribute is absent. By default this attribute is absent which means the details are not visible.

    > [!NOTE]
    > You have to remove this attribute entirely to make the details hidden. `open="false"` makes the details visible because this attribute is Boolean.

- `name`
  - : This attribute enables multiple `<details>` elements to be connected, with only one open at a time. This allows developers to easily create UI features such as accordions without scripting.

    The `name` attribute specifies a group name — give multiple `<details>` elements the same `name` value to group them. Only one of the grouped `<details>` elements can be open at a time — opening one will cause another to close. If multiple grouped `<details>` elements are given the `open` attribute, only the first one in the source order will be rendered open.

    > [!NOTE]
    > `<details>` elements don't have to be adjacent to one another in the source to be part of the same group.

## Usage notes

A `<details>` widget can be in one of two states. The default _closed_ state displays only the triangle and the label inside `<summary>` (or a [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent)-defined default string if no `<summary>`).

When the user clicks on the widget or focuses it then presses the space bar, it "twists" open, revealing its contents. The common use of a triangle which rotates or twists around to represent opening or closing the widget is why these are sometimes called "twisty".

You can programmatically open and close the widget by setting/removing its [`open`](#open) attribute.

### Styling the `<details>` element

The `<details>` element can be thought of as a container of two elements: the `<summary>` element, which is visible both when expanded and collapsed; and the [::details-content](../web-css/Web-CSS-Reference-Selectors--details-content--8112353307.md) pseudo-element, whose contents are hidden when collapsed.

The `<summary>` element is automatically given a [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value of `list-item`. You can style the marker just like a list marker, using [list-style-type](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md), [list-style-position](../web-css/Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md), [::marker](../web-css/Web-CSS-Reference-Selectors--marker--63e857b3fa.md), etc. See also [Changing the summary's icon](Web-HTML-Reference-Elements-summary--cd700ab5a7.md).

The [::details-content](../web-css/Web-CSS-Reference-Selectors--details-content--8112353307.md) pseudo-element enables you to animate the transition between open and closed. See the [`::details-content` reference page](../web-css/Web-CSS-Reference-Selectors--details-content--8112353307.md) for an example.

### Events

In addition to the usual events supported by HTML elements, the `<details>` element supports the [toggle](../web-api/Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event, which is dispatched to the `<details>` element whenever its state changes between open and closed. It is sent _after_ the state is changed, although if the state changes multiple times before the browser can dispatch the event, the events are coalesced so that only one is sent.

You can use an event listener for the `toggle` event to detect when the widget changes state:

```js
details.addEventListener("toggle", (event) => {
  if (details.open) {
    /* the element was toggled open */
  } else {
    /* the element was toggled closed */
  }
});
```

## Examples

### A basic disclosure example

This example shows a basic `<details>` element with a `<summary>`.

```html
<details>
  <summary>System Requirements</summary>
  <p>
    Requires a computer running an operating system. The computer must have some
    memory and ideally some kind of long-term storage. An input device as well
    as some form of output device is recommended.
  </p>
</details>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details)

### Creating an open disclosure box

To start the `<details>` box in its open state, add the Boolean `open` attribute:

```html
<details open>
  <summary>System Requirements</summary>
  <p>
    Requires a computer running an operating system. The computer must have some
    memory and ideally some kind of long-term storage. An input device as well
    as some form of output device is recommended.
  </p>
</details>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details)

### Multiple named disclosure boxes

We include several `<details>` boxes, all with the same name so only one can be open at a time:

```html
<details name="requirements">
  <summary>Graduation Requirements</summary>
  <p>
    Requires 40 credits, including a passing grade in health, geography,
    history, economics, and wood shop.
  </p>
</details>
<details name="requirements">
  <summary>System Requirements</summary>
  <p>
    Requires a computer running an operating system. The computer must have some
    memory and ideally some kind of long-term storage. An input device as well
    as some form of output device is recommended.
  </p>
</details>
<details name="requirements">
  <summary>Job Requirements</summary>
  <p>
    Requires knowledge of HTML, CSS, JavaScript, accessibility, web performance,
    privacy, security, and internationalization, as well as a dislike of
    broccoli.
  </p>
</details>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details)

Try opening all the disclosure widgets. When you open one, all the others automatically close.

### Customizing the appearance

Now let's apply some CSS to customize the appearance of the disclosure box.

#### CSS

```css
details {
  font:
    16px "Open Sans",
    "Calibri",
    sans-serif;
  width: 620px;
}

details > summary {
  padding: 2px 6px;
  width: 15em;
  background-color: #dddddd;
  border: none;
  box-shadow: 3px 3px 4px black;
  cursor: pointer;
}

details > p {
  border-radius: 0 0 10px 10px;
  background-color: #dddddd;
  padding: 2px 6px;
  margin: 0;
  box-shadow: 3px 3px 4px black;
}

details:open > summary {
  background-color: #ccccff;
}
```

This CSS creates a look similar to a tabbed interface, where clicking the tab opens it to reveal its contents.

> [!NOTE]
> In browsers that don't support the [:open](../web-css/Web-CSS-Reference-Selectors--open--2f985f79c4.md) pseudo-class, you can use the attribute selector `details[open]` to style the `<details>` element when it is in the open state.

#### HTML

```html
<details>
  <summary>System Requirements</summary>
  <p>
    Requires a computer running an operating system. The computer must have some
    memory and ideally some kind of long-term storage. An input device as well
    as some form of output device is recommended.
  </p>
</details>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details)

See the [summary](Web-HTML-Reference-Elements-summary--cd700ab5a7.md) page for an [example of customizing the disclosure widget](Web-HTML-Reference-Elements-summary--cd700ab5a7.md).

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
        >, sectioning root, interactive content, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        One [summary](Web-HTML-Reference-Elements-summary--cd700ab5a7.md) element followed by
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >flow content</a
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
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLDetailsElement](../web-api/Web-API-HTMLDetailsElement--3a63f42fb5.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details)

## See also

- [summary](Web-HTML-Reference-Elements-summary--cd700ab5a7.md)
- [::details-content](../web-css/Web-CSS-Reference-Selectors--details-content--8112353307.md)
