---
title: 'MDN — HTMLModElement: dateTime property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLModElement/dateTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6f71d0bb7c200a07dfcf07c4c311b6f711ac726b96d8301d4645aaadf9c7896a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — HTMLModElement: dateTime property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: insertAdjacentElement() method](Web-API-Element-insertAdjacentElement--778247ff7c.md) · [Using date and time formats in HTML](../web-html/Web-HTML-Guides-Date_and_time_formats--e336f2d1fd.md) · [`<del>` HTML deleted text element](../web-html/Web-HTML-Reference-Elements-del--17efd5484a.md) · [`<ins>` HTML inserted text element](../web-html/Web-HTML-Reference-Elements-ins--dcd3bab53b.md) · [`<time>` HTML time (date) element](../web-html/Web-HTML-Reference-Elements-time--7f69c771f9.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLModElement/dateTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmodelement/datetime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmodelement/datetime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLModElement.dateTime`

## Reference text

The **`dateTime`** property of the [HTMLModElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLModElement) interface is a string containing a machine-readable date with an optional time value. It reflects the [`datetime`](../web-html/Web-HTML-Reference-Elements-time--7f69c771f9.md) HTML attribute of the [del](../web-html/Web-HTML-Reference-Elements-del--17efd5484a.md) and [ins](../web-html/Web-HTML-Reference-Elements-ins--dcd3bab53b.md) elements.

## Value

A string. For valid string formats, see the [`datetime` valid values](../web-html/Web-HTML-Reference-Elements-time--7f69c771f9.md).

## Examples

Given the following HTML:

```html
<p>The paragraph <del datetime="2021-11-01">has been</del> changed</p>
```

We can get the value of the `dateTime` attribute of the `<del>` element:

```js
const deletedText = document.querySelector("del");
console.log(deletedText.dateTime); // "2021-11-01"
```

We can also set the `dateTime` property. Here, we create an `<ins>` element, then set the `dateTime` property of the `<ins>` element to the current date in `YYYY-MM-DD` format then insert it after the deleted text:

```js
const insertedText = document.createElement("ins");
const now = new Date();
insertedText.dateTime = `${now.getFullYear()}-${now.getMonth() + 1}-${now.getDate()}`;
insertedText.appendChild(document.createTextNode("was"));
deletedText.insertAdjacentElement("afterend", insertedText);
```

If our script ran on January 9, 2025, our HTML would be as follows:

```html
<p>
  The paragraph <del datetime="2021-11-01">has been</del
  ><ins datetime="2025-1-9">was</ins> changed
</p>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLModElement/dateTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLModElement/dateTime)

## See also

- [del](../web-html/Web-HTML-Reference-Elements-del--17efd5484a.md)
- [ins](../web-html/Web-HTML-Reference-Elements-ins--dcd3bab53b.md)
- [HTMLModElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLModElement)
- [HTMLModElement.cite](https://developer.mozilla.org/en-US/docs/Web/API/HTMLModElement/cite)
- [HTMLTimeElement.dateTime](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTimeElement/dateTime)
- [Date strings](../web-html/Web-HTML-Guides-Date_and_time_formats--e336f2d1fd.md)
- [Local date and time strings](../web-html/Web-HTML-Guides-Date_and_time_formats--e336f2d1fd.md)
- [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)
- [Element.insertAdjacentElement()](Web-API-Element-insertAdjacentElement--778247ff7c.md)
