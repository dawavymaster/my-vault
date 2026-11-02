---
title: MDN — `dirname` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/dirname
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a762397d3479dc329cf29e682889bb8df4457d26805576d8d8a0a795ac4b9ef8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 400
---

# MDN — `dirname` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<input>` HTML input element](Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<input type="button">` HTML attribute value](Web-HTML-Reference-Elements-input-button--2ecae0da2a.md) · [`<input type="email">` HTML attribute value](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) · [`<input type="hidden">` HTML attribute value](Web-HTML-Reference-Elements-input-hidden--c1a2e13ecb.md) · [`<input type="password">` HTML attribute value](Web-HTML-Reference-Elements-input-password--27217395f4.md) · [`<input type="reset">` HTML attribute value](Web-HTML-Reference-Elements-input-reset--ab9a7ebcf3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/dirname) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/dirname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/dirname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.textarea.dirname', 'html.elements.input.dirname']`

## Reference text

The **`dirname`** attribute can be used on the [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element and several [input](Web-HTML-Reference-Elements-input--468e218f3a.md) types and describes the directionality of the element's text content during form submission.
The browser uses this attribute's value to determine whether text the user has entered is left-to-right or right-to-left oriented.
When used, the element's text directionality value is included in form submission data along with the `dirname` attribute's value as the name of the field.

## Usage notes

The `dirname` attribute can be used on any [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element, or any [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element with [hidden](Web-HTML-Reference-Elements-input-hidden--c1a2e13ecb.md), [text](Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), [search](Web-HTML-Reference-Elements-input-search--99eaf97e4b.md), [tel](Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), [url](Web-HTML-Reference-Elements-input-url--05e02f204a.md), [email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md), [password](Web-HTML-Reference-Elements-input-password--27217395f4.md), [submit](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md), [reset](Web-HTML-Reference-Elements-input-reset--ab9a7ebcf3.md) or [button](Web-HTML-Reference-Elements-input-button--2ecae0da2a.md) type.

The format of the submitted data is `{dirname_value}={direction}` where `{dirname_value}` is the value of the `dirname` attribute and `{direction}` is the directionality of the text.
For example, if the user enters "Hello" in an element with the attributes `name="comment"` and `dirname="comment-direction"`, the URL-encoded form submission data for `GET` requests will be `comment=Hello&comment-direction=ltr`.
The directionality is one of the following:

- `rtl`
  - : The text entered by the user is in a right-to-left writing direction.
- `ltr`
  - : The text entered by the user is in a left-to-right writing direction.

If no text directionality is specified, the user agent will use the directionality of the parent element containing the form, and if that is not specified, the default directionality of the user agent.

## Examples

### Textarea element directionality

In this example, the `dir="auto"` attribute on the textarea element allows the text directionality to be determined automatically based on the text entered by the user:

```html
<form method="get" action="https://www.example.com/submit">
  <textarea name="comment" dir="auto" dirname="comment-direction">سيب</textarea>
  <button type="submit">Send my greetings</button>
</form>
```

When the user submits the form, the user agent includes two fields, one called `comment` with the value "سيب", and one called `comment-direction` with the value "rtl".
The URL-encoded submission body looks like this:

```url
https://www.example.com/submit?comment=%D8%B3%D9%8A%D8%A8&comment-direction=rtl
```

### Input element directionality

In this example, the `dir="auto"` attribute on the input element allows the text directionality to be determined automatically based on the text entered by the user:

```html
<form method="get" action="https://www.example.com/submit">
  <input
    type="text"
    name="comment-input"
    dir="auto"
    dirname="comment-direction"
    value="Hello" />
  <button type="submit">Send my greetings</button>
</form>
```

When the user submits the form, the user agent includes two fields, one called `comment-input` with the value "Hello", and one called `comment-direction` with the value "ltr":

```url
https://www.example.com/submit?comment-input=Hello&comment-direction=ltr
```

### Inheriting directionality

The following `<input>` and `<textarea>` elements do not have a `dir` attribute, so they inherit the explicit directionality of their parent element, which is `rtl`:

```html
<div dir="rtl">
  <form method="get" action="https://www.example.com/submit">
    <input
      type="text"
      name="user"
      dirname="user-direction"
      value="LTR Username" />
    <textarea name="comment" dirname="comment-direction">LTR Comment</textarea>
    <button type="submit">Post Comment</button>
  </form>
</div>
```

The URL-encoded submission body looks like this:

```url
https://www.example.com/submit?user=LTR+Username&user-direction=rtl&comment=LTR+Comment&comment-direction=rtl
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/dirname)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/dirname)

## See also

- [`dir` attribute](Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
