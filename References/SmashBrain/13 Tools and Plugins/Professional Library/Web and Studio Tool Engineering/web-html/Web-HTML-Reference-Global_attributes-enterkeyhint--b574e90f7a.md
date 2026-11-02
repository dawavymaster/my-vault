---
title: MDN — `enterkeyhint` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/enterkeyhint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2395cce0d9d4d0ab2774d9e7865a2ce28bdda0f33d8ce6b361efb7faf9c337c9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 530
---

# MDN — `enterkeyhint` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [HTMLElement: enterKeyHint property](../web-api/Web-API-HTMLElement-enterKeyHint--776b87a99c.md) · [`<input>` HTML input element](Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<textarea>` HTML textarea element](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/enterkeyhint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/enterkeyhint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/enterkeyhint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.enterkeyhint`

## Reference text

The **`enterkeyhint`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md)
is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute defining what action label (or icon) to present for the enter key on virtual keyboards.

[MDN InteractiveExample — HTML Demo: enterkeyhint](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/enterkeyhint)

```html interactive-example
<input enterkeyhint="go" />

<p contenteditable enterkeyhint="go">https://example.org</p>
```

## Description

[Form controls](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) (such as [`<textarea>`](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
or [`<input>`](Web-HTML-Reference-Elements-input--468e218f3a.md) elements) or elements using
[`contenteditable`](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) can specify an
[`inputmode`](Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md) attribute to control what kind of virtual keyboard
will be used. To further improve the user's experience, the enter key can be customized specifically by providing an `enterkeyhint`
attribute indicating how the enter key should be labeled (or which icon should be shown). The enter key usually
represents what the user should do next; typical actions are: sending text, inserting a new line, or searching.

If no `enterkeyhint` attribute is provided, the user agent might use contextual information from the
[`inputmode`](Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md),
[`type`](Web-HTML-Reference-Elements-input--468e218f3a.md),
or [`pattern`](Web-HTML-Reference-Elements-input--468e218f3a.md)
attributes to display a suitable enter key label (or icon).

## Value

The `enterkeyhint` attribute is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute and only accepts the following values:

<table class="no-markdown">
  <thead>
    <tr>
      <th>Value</th>
      <th>Description</th>
      <th>Example label (depends on user agent and user language)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>enterkeyhint="enter"</code></td>
      <td>Typically inserting a new line.</td>
      <td><kbd>return</kbd>, <kbd>↵</kbd></td>
    </tr>
    <tr>
      <td><code>enterkeyhint="done"</code></td>
      <td>Typically meaning there is nothing more to input and the input method editor (IME) will be closed.</td>
      <td><kbd>done</kbd>, <kbd>✅</kbd></td>
    </tr>
    <tr>
      <td><code>enterkeyhint="go"</code></td>
      <td>Typically meaning to take the user to the target of the text they typed.</td>
      <td><kbd>go</kbd>, <kbd>🡢</kbd></td>
    </tr>
    <tr>
      <td><code>enterkeyhint="next"</code></td>
      <td>Typically taking the user to the next field that will accept text.</td>
      <td><kbd>next</kbd>, <kbd>⇥</kbd></td>
    </tr>
    <tr>
      <td><code>enterkeyhint="previous"</code></td>
      <td>Typically taking the user to the previous field that will accept text.</td>
      <td><kbd>return</kbd>, <kbd>⇤</kbd></td>
    </tr>
    <tr>
      <td><code>enterkeyhint="search"</code></td>
      <td>Typically taking the user to the results of searching for the text they have typed.</td>
      <td><kbd>search</kbd>, <kbd>🔍</kbd></td>
    </tr>
    <tr>
      <td><code>enterkeyhint="send"</code></td>
      <td>Typically delivering the text to its target.</td>
      <td><kbd>send</kbd></td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/enterkeyhint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/enterkeyhint)

## See also

- [`HTMLElement.enterKeyHint`](../web-api/Web-API-HTMLElement-enterKeyHint--776b87a99c.md) property reflecting this attribute
- [`inputmode`](Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md) global attribute
- [`contenteditable`](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) global attribute
- [`type`](Web-HTML-Reference-Elements-input--468e218f3a.md) and
  [`pattern`](Web-HTML-Reference-Elements-input--468e218f3a.md) attributes on
  [`<input>`](Web-HTML-Reference-Elements-input--468e218f3a.md) elements
