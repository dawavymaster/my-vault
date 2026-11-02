---
title: 'MDN — Element: ariaNotify() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaNotify
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 750d69335a531d5b86193fa8efc380cb40327cdfa693d480522c9c1e6ebcc188
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 633
---

# MDN — Element: ariaNotify() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: ariaNotify() method](Web-API-Document-ariaNotify--762028be3a.md) · [Element](Web-API-Element--269bf6482f.md) · [ARIA live regions](../web-accessibility/Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) · [`<body>` HTML document body element](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<html>` HTML document root element](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaNotify) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/arianotify/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/arianotify/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.ariaNotify`

## Reference text

The **`ariaNotify()`** method of the [Element](Web-API-Element--269bf6482f.md) interface queues a string of text to be announced by a [screen reader](https://developer.mozilla.org/en-US/docs/Glossary/screen%20reader).

## Syntax

```js-nolint
ariaNotify(announcement)
ariaNotify(announcement, options)
```

### Parameters

- `announcement`
  - : A string specifying the text to be announced.
- `options` *[optional]*
  - : An options object containing the following properties:
    - `priority`
      - : An enumerated value specifying the priority of the announcement.
        Possible values are:
        - `normal`
          - : The announcement has normal priority.
            It will be spoken after any announcement that a screen reader is currently making.
            This is the default value.
        - `high`
          - : The announcement has high priority.
            It will be spoken immediately, interrupting any announcement that a screen reader is currently making.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

The **`ariaNotify()`** method can be used to programmatically trigger a screen reader announcement. This method provides similar functionality to [ARIA live regions](../web-accessibility/Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md), with some advantages:

- Live regions can only make announcements following changes to the DOM, whereas an `ariaNotify()` announcement can be made at any time.
- Live region announcements involve reading out the updated content of the changed DOM node, whereas `ariaNotify()` announcement content can be defined independently of DOM content.

Developers often work around the limitations of live regions using hidden DOM nodes with live regions set on them, which have their contents updated with the content to be announced. This is inefficient and error-prone, and `ariaNotify()` provides a way to avoid such issues.

Some screen readers will read out multiple `ariaNotify()` announcements in order, but this cannot be guaranteed across all screen readers and platforms. Normally, only the most recent announcement is spoken. It is more reliable to combine multiple announcements into one.

For example, the following calls:

```js
elemRef.ariaNotify("Hello there.");
elemRef.ariaNotify("The time is now 8 o'clock.");
```

would be better combined:

```js
elemRef.ariaNotify("Hello there. The time is now 8 o'clock.");
```

An `ariaNotify()` call can be fired on any element in the DOM, except for ones that the browser does not consider "interesting" for accessibility, and ignores when building the accessibility tree. Exactly which elements are ignored varies by browser, but the list generally includes container elements of little to no semantic value, such as the [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) and [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) elements.

`ariaNotify()` announcements do not require [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation); you should take care not to spam screen reader users with too many notifications, as this could create a bad user experience.

### Announcement priorities

An `ariaNotify()` announcement with `priority: high` set is announced before an `ariaNotify()` announcement with `priority: normal` set.

`ariaNotify()` announcements are roughly equivalent to ARIA live region announcements as follows:

- `ariaNotify()` `priority: high`: `aria-live="assertive"`.
- `ariaNotify()` `priority: normal`: `aria-live="polite"`.

However, `aria-live` announcements will take priority over `ariaNotify()` announcements.

### Language selection

Screen readers choose an appropriate voice with which to read `ariaNotify()` announcements (in terms of accent, pronunciation, etc.) based on the language specified in the element's [`lang`](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute or, if the element does not have a specified `lang` attribute, the `lang` attribute set on its nearest ancestor. If there is no `lang` attribute specified in the HTML, the user agent's default language is used.

### Permissions policy integration

Usage of `ariaNotify()` in a document or [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) can be controlled by an [aria-notify](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/aria-notify) [Permission Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).

Specifically, where a defined policy blocks usage, any announcements created using `ariaNotify()` silently fail (they will not be sent).

## Examples

For a more substantial example, see the [Accessible shopping list example](Web-API-Document-ariaNotify--762028be3a.md) on the [Document.ariaNotify()](Web-API-Document-ariaNotify--762028be3a.md) page. The example would work just the same if you called `ariaNotify()` on an element reference rather than the `Document` object.

### Basic `ariaNotify()` usage

This example includes a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) that fires a screen reader announcement on itself when clicked.

```html live-sample___basic-arianotify
<button>Press</button>
```

```css hidden live-sample___basic-arianotify
html,
body {
  height: 100%;
}

body {
  display: flex;
  justify-content: center;
  align-items: center;
}
```

```js live-sample___basic-arianotify
document.querySelector("button").addEventListener("click", () => {
  document.querySelector("button").ariaNotify("You ain't seen me, right?");
});
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaNotify)

Try activating a screen reader and then pressing the button. You should hear "You ain't seen me, right?" spoken by the screen reader.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaNotify)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaNotify)

## See also

- [Document.ariaNotify()](Web-API-Document-ariaNotify--762028be3a.md)
- [ARIA live regions](../web-accessibility/Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md)
