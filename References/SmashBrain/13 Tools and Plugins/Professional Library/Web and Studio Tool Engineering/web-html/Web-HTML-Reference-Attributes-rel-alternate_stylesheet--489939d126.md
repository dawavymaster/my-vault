---
title: MDN — `rel="alternate stylesheet"` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/alternate_stylesheet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed929f7848e972773d1cb931ee62e3eae2e4855544b989a0795e99201427a439
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 443
---

# MDN — `rel="alternate stylesheet"` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using dynamic styling information](../web-api/Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [`@media` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`prefers-color-scheme` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [`prefers-contrast` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md) · [`<link>` HTML external resource link element](Web-HTML-Reference-Elements-link--3d96bb0983.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/alternate_stylesheet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/alternate_stylesheet/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/alternate_stylesheet/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.link.rel.alternate_stylesheet`

## Reference text

The **`alternate stylesheet`** keyword pair, when used as a value for the [`rel`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute of the [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) element, indicates that the target resource is an _alternative style sheet_. Specifying **alternative style sheets** in a web page allows users to see multiple versions of a page based on their needs or preferences.

> [!NOTE]
> This feature is not well supported in browsers without an extension. To offer alternative presentations that work with a user's existing preferences, see the CSS [media features](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) [prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) and [prefers-contrast](../web-css/Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md).

Firefox lets users select alternate [stylesheets](https://developer.mozilla.org/en-US/docs/Glossary/style%20sheet) using the _View > Page Style_ submenu, which displays the values of the [`title`](Web-HTML-Reference-Global_attributes-title--47469b3d06.md) attributes. Other browsers require an extension to enable this functionality. The web page can also provide its own user interface to let users switch styles.

## Examples

### Specifying alternate stylesheets

Alternate stylesheets are specified using [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) elements with `rel="alternate stylesheet"` and `title="…"` attributes. For example:

```html
<link href="reset.css" rel="stylesheet" />

<link href="default.css" rel="stylesheet" title="Default Style" />
<link href="fancy.css" rel="alternate stylesheet" title="Fancy" />
<link href="basic.css" rel="alternate stylesheet" title="Basic" />
```

In this example, the styles "Default Style", "Fancy", and "Basic" will be listed in the Firefox _Page Style_ submenu with "Default Style" pre-selected. When the user selects a different style, the page will immediately be re-rendered using that style sheet.

No matter what style is selected, the rules from the `reset.css` stylesheet will always be applied.

### Try it out

[Try a working example here](https://mdn.github.io/css-examples/alt-style-sheets/).

## Details

Any stylesheet in a document falls into one of the following categories:

- **Persistent** (has `rel="stylesheet"`, no `title=""`): always applies to the document.
- **Preferred** (has `rel="stylesheet"`, with `title="…"` specified): applied by default, but [disabled](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet/disabled) if an alternate stylesheet is selected. **There can only be one preferred stylesheet**, so providing stylesheets with different title attributes will cause some of them to be ignored.
- **Alternate** (`rel="alternate stylesheet"`, with `title="…"` specified): disabled by default, can be selected.

In cases where a stylesheet menu exists, when style sheets are referenced with a `title` attribute on the [&lt;link rel=\"stylesheet\"&gt;](Web-HTML-Reference-Elements-link--3d96bb0983.md) or [style](Web-HTML-Reference-Elements-style--95c6887f65.md) element, the title becomes one of the choices offered to the user. Style sheets linked with the same [`title`](Web-HTML-Reference-Global_attributes-title--47469b3d06.md) are part of the same choice. Style sheets linked without a `title` attribute are always applied.

Use `rel="stylesheet"` to link to the default style, and `rel="alternate stylesheet"` to link to alternative style sheets. This tells the browser which style sheet title should be selected by default, and makes that default selection apply in browsers that do not support alternate style sheets.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/alternate_stylesheet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/alternate_stylesheet)

## See also

- [CSS](../web-css/Web-CSS--2f6ea8623d.md)
- [Using dynamic styling information](../web-api/Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md)
