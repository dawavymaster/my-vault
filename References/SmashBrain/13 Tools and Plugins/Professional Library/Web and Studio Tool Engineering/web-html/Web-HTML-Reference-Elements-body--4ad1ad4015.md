---
title: MDN — `<body>` HTML document body element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/body
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d7e1ed4e0e244183d9f072e2398aa9618aacc880740691fd8ed4f029f8516fd9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 936
---

# MDN — `<body>` HTML document body element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOM events](../web-api/Web-API-Document_Object_Model-Events--0f770d0111.md) · [EventTarget: addEventListener() method](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLBodyElement](../web-api/Web-API-HTMLBodyElement--5a8559ca30.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: beforeunload event](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) · [Window: error event](../web-api/Web-API-Window-error_event--178b7d1c10.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/body) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/body/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/body/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.body`

## Reference text

The **`<body>`** [HTML](Web-HTML--861c0fcac6.md) element represents the content of an HTML document. There can be only one `<body>` element in a document.

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md), event attributes, and deprecated attributes:

### Event attributes

> [!NOTE]
> Each of the below event attribute names is linked to its equivalent [Window](../web-api/Web-API-Window--0813be973f.md) interface event. You can listen to these events using [`addEventListener()`](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) instead of adding the `oneventname` attribute to the `<body>` element.

- [`onafterprint`](https://developer.mozilla.org/en-US/docs/Web/API/Window/afterprint_event)
  - : Function to call after the user has printed the document.
- [`onbeforeprint`](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeprint_event)
  - : Function to call when the user requests printing of the document.
- [`onbeforeunload`](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md)
  - : Function to call when the document is about to be unloaded.
- [`onblur`](https://developer.mozilla.org/en-US/docs/Web/API/Window/blur_event)
  - : Function to call when the document loses focus.
- [`onerror`](../web-api/Web-API-Window-error_event--178b7d1c10.md)
  - : Function to call when the document fails to load properly.
- [`onfocus`](https://developer.mozilla.org/en-US/docs/Web/API/Window/focus_event)
  - : Function to call when the document receives focus.
- [`onhashchange`](https://developer.mozilla.org/en-US/docs/Web/API/Window/hashchange_event)
  - : Function to call when the fragment identifier part (starting with the hash (`'#'`) character) of the document's current address has changed.
- [`onlanguagechange`](https://developer.mozilla.org/en-US/docs/Web/API/Window/languagechange_event)
  - : Function to call when the preferred languages changed.
- [`onload`](../web-api/Web-API-Window-load_event--2e859ee927.md)
  - : Function to call when the document has finished loading.
- [`onmessage`](https://developer.mozilla.org/en-US/docs/Web/API/Window/message_event)
  - : Function to call when the document has received a message.
- [`onmessageerror`](https://developer.mozilla.org/en-US/docs/Web/API/Window/messageerror_event)
  - : Function to call when the document has received a message that cannot be deserialized.
- [`onoffline`](https://developer.mozilla.org/en-US/docs/Web/API/Window/offline_event)
  - : Function to call when network communication has failed.
- [`ononline`](https://developer.mozilla.org/en-US/docs/Web/API/Window/online_event)
  - : Function to call when network communication has been restored.
- [`onpageswap`](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageswap_event)
  - : Function to call when you navigate across documents, when the previous document is about to unload.
- [`onpagehide`](../web-api/Web-API-Window-pagehide_event--1f4c21f66a.md)
  - : Function to call when the browser hides the current page in the process of presenting a different page from the session's history.
- [`onpagereveal`](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagereveal_event)
  - : Function to call when a document is first rendered, either when loading a fresh document from the network or activating a document.
- [`onpageshow`](../web-api/Web-API-Window-pageshow_event--99eb0c8d97.md)
  - : Function to call when the browser displays the window's document due to navigation.
- [`onpopstate`](../web-api/Web-API-Window-popstate_event--bf56a5c094.md)
  - : Function to call when the user has navigated session history.
- [`onresize`](../web-api/Web-API-Window-resize_event--6c708211e3.md)
  - : Function to call when the document has been resized.
- [`onrejectionhandled`](../web-api/Web-API-Window-rejectionhandled_event--fa40acfe81.md)
  - : Function to call when a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is handled late.
- [`onstorage`](../web-api/Web-API-Window-storage_event--fba021f5d4.md)
  - : Function to call when the storage area has changed.
- [`onunhandledrejection`](../web-api/Web-API-Window-unhandledrejection_event--c6344442b7.md)
  - : Function to call when a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that has no rejection handler is rejected.
- [`onunload`](../web-api/Web-API-Window-unload_event--c3a1465529.md) *[deprecated]*
  - : Function to call when the document is going away.

### Deprecated attributes

> [!WARNING]
> Do not use these deprecated attributes; opt for the CSS alternatives listed with each deprecated attribute instead.

- `alink` *[deprecated]*
  - : Color of text for hyperlinks when selected.
    Use the CSS [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property in conjunction with the [:active](../web-css/Web-CSS-Reference-Selectors--active--c517ff6cc6.md) and [:focus](../web-css/Web-CSS-Reference-Selectors--focus--326e3930ee.md) pseudo-classes instead.
- `background` *[deprecated]*
  - : URI of an image to use as a background.
    Use the CSS [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) property instead.
- `bgcolor` *[deprecated]*
  - : Background color for the document.
    Use the CSS [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) property instead.
- `bottommargin` *[deprecated]*
  - : Ignored.
- `leftmargin` *[deprecated]*
  - : The margin of the left and right of the body.
    Use the CSS [margin-left](../web-css/Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md) and [margin-right](../web-css/Web-CSS-Reference-Properties-margin-right--2a01f93b03.md) properties (or the logical [margin-inline](../web-css/Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md) property) instead.
- `link` *[deprecated]*
  - : Color of text for unvisited hypertext links.
    Use the CSS [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property in conjunction with the [:link](../web-css/Web-CSS-Reference-Selectors--link--3a3d0d6009.md) pseudo-class instead.
- `rightmargin` *[deprecated]*
  - : Ignored.
- `text` *[deprecated]*
  - : Foreground color of text.
    Use the CSS [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property instead.
- `topmargin` *[deprecated]*
  - : The margin of the top and bottom of the body.
    Use the CSS [margin-top](../web-css/Web-CSS-Reference-Properties-margin-top--3d98887bd5.md) and [margin-bottom](../web-css/Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md) properties (or the logical [margin-block](../web-css/Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md) property) instead.
- `vlink` *[deprecated]*
  - : Color of text for visited hypertext links.
    Use the CSS [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property in conjunction with the [:visited](../web-css/Web-CSS-Reference-Selectors--visited--df4170ec5a.md) pseudo-class instead.

## Examples

```html
<html lang="en">
  <head>
    <title>Document title</title>
  </head>
  <body>
    <p>
      The <code>&lt;body&gt;</code> HTML element represents the content of an
      HTML document. There can be only one <code>&lt;body&gt;</code> element in
      a document.
    </p>
  </body>
</html>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/body)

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
        None.
      </td>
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
        The start tag may be omitted if the element is empty, or if the first
        thing inside it is not ASCII whitespace or a comment, except if the
        first thing inside it is a [meta](Web-HTML-Reference-Elements-meta--bd56857722.md),
        [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md),
        [script](Web-HTML-Reference-Elements-script--95b9671d49.md), [style](Web-HTML-Reference-Elements-style--95c6887f65.md), or
        [template](Web-HTML-Reference-Elements-template--d459404402.md) element. The end tag may be omitted if the
        <code>&#x3C;body></code> element is not immediately followed by a
        comment.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        It must be the second element of an [html](Web-HTML-Reference-Elements-html--8e0215d858.md)
        element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md"
            >generic</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>
        [HTMLBodyElement](../web-api/Web-API-HTMLBodyElement--5a8559ca30.md)
        <ul>
          <li>
            The <code>&#x3C;body></code> element exposes the
            [HTMLBodyElement](../web-api/Web-API-HTMLBodyElement--5a8559ca30.md) interface.
          </li>
          <li>
            You can access the <code>&#x3C;body></code> element through the
            [document.body](https://developer.mozilla.org/en-US/docs/Web/API/document/body) property.
          </li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/body)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/body)

## See also

- [html](Web-HTML-Reference-Elements-html--8e0215d858.md)
- [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md)
- [Event handling overview](../web-api/Web-API-Document_Object_Model-Events--0f770d0111.md)
