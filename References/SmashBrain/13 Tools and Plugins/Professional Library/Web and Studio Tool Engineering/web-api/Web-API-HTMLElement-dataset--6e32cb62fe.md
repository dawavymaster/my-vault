---
title: 'MDN — HTMLElement: dataset property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dataset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af89f185dd0422d330ddd56e77406da7912aff47d5d2a03fd0fc1a2dfaffbbb2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 551
---

# MDN — HTMLElement: dataset property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: getAttribute() method](Web-API-Element-getAttribute--fb77ab1e84.md) · [Element: setAttribute() method](Web-API-Element-setAttribute--94bc409c95.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [Use data attributes](../web-html/Web-HTML-How_to-Use_data_attributes--03342fb2f0.md) · [`data-*` HTML global attributes](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md) · [Inheritance and the prototype chain](../web-javascript/Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dataset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/dataset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/dataset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.dataset`

## Reference text

The **`dataset`** read-only property
of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface provides read/write access to [custom data attributes](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md)
(`data-*`) on elements. It exposes a map of strings
([DOMStringMap](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringMap)) with an entry for each `data-*` attribute.

> [!NOTE]
> The `dataset` property itself can be read, but not directly written.
> Instead, all writes must be to the individual properties within the
> `dataset`, which in turn represent the data attributes.

## Value

A [DOMStringMap](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringMap).

An HTML `data-*` attribute and its corresponding DOM
`dataset.property` modify their shared name according to where
they are read or written:

- In HTML
  - : The attribute name begins with `data-`. It can contain only letters,
    numbers, dashes (`-`), periods (`.`), colons (`:`),
    and underscores (`_`). Any [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) capital letters (`A` to
    `Z`) are converted to lowercase.
- In JavaScript
  - : The property name of a custom data attribute is the same as the HTML attribute
    without the `data-` prefix. Single dashes (`-`) are removed, and the next ASCII
    character after a removed dash is capitalized to form the property's camel-cased name.

Details and examples of converting between the HTML and JavaScript forms is described in more detail in the next section.

In addition to the information below, you'll find a how-to guide for using HTML data
attributes in our article [_Using data attributes_](../web-html/Web-HTML-How_to-Use_data_attributes--03342fb2f0.md).

### Name conversion

- `dash-style` to `camelCase` conversion
  - : A custom data attribute name is transformed to a key for the
    [DOMStringMap](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringMap) entry by the following:
    1. Lowercase all ASCII capital letters (`A` to
       `Z`);
    2. Remove the prefix `data-` (including the dash);
    3. For any dash (`U+002D`) followed by an ASCII lowercase letter
       `a` to `z`, remove the dash and uppercase the letter;
    4. Other characters (including other dashes) are left unchanged.

- `camelCase` to `dash-style` conversion
  - : The opposite transformation, which maps a key to an attribute name, uses the
    following:
    1. **Restriction:** Before transformation, a dash _must not_ be
       immediately followed by an ASCII lowercase letter `a` to
       `z`;
    2. Add the `data-` prefix;
    3. Add a dash before any ASCII uppercase letter `A` to `Z`,
       then lowercase the letter;
    4. Other characters are left unchanged.

For example, a `data-abc-def` attribute corresponds to
`dataset.abcDef`.

### Accessing values

- Attributes can be set and read by the camelCase name/key as an object property of
  the dataset: `element.dataset.keyname`.
- Attributes can also be set and read using bracket syntax:
  `element.dataset['keyname']`.
- The [`in` operator](../web-javascript/Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) can check if a given attribute exists:
  `'keyname' in element.dataset`. Note that this will walk the [prototype chain](../web-javascript/Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) of `dataset` and may be unsafe if you have external code that may pollute the prototype chain. Several alternatives exist, such as [Object.hasOwn(element.dataset, 'keyname')](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md), or just checking if `element.dataset.keyname !== undefined`.

### Setting values

- When the attribute is set, its value is always converted to a string.
  For example: `element.dataset.example = null` is
  converted into `data-example="null"`.

- To remove an attribute, you can use the [`delete` operator](../web-javascript/Web-JavaScript-Reference-Operators-delete--952c51b794.md): `delete element.dataset.keyname`.

## Examples

```html
<div id="user" data-id="1234567890" data-user="carinaanand" data-date-of-birth>
  Carina Anand
</div>
```

```js
const el = document.querySelector("#user");

// el.id === 'user'
// el.dataset.id === '1234567890'
// el.dataset.user === 'carinaanand'
// el.dataset.dateOfBirth === ''

// set a data attribute
el.dataset.dateOfBirth = "1960-10-03";
// Result on JS: el.dataset.dateOfBirth === '1960-10-03'
// Result on HTML: <div id="user" data-id="1234567890" data-user="carinaanand" data-date-of-birth="1960-10-03">Carina Anand</div>

delete el.dataset.dateOfBirth;
// Result on JS: el.dataset.dateOfBirth === undefined
// Result on HTML: <div id="user" data-id="1234567890" data-user="carinaanand">Carina Anand</div>

if (el.dataset.someDataAttr === undefined) {
  el.dataset.someDataAttr = "mydata";
  // Result on JS: 'someDataAttr' in el.dataset === true
  // Result on HTML: <div id="user" data-id="1234567890" data-user="carinaanand" data-some-data-attr="mydata">Carina Anand</div>
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dataset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dataset)

## See also

- The HTML [`data-*`](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md) class
  of global attributes
- [Using data attributes](../web-html/Web-HTML-How_to-Use_data_attributes--03342fb2f0.md)
- [Element.getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md) and [Element.setAttribute()](Web-API-Element-setAttribute--94bc409c95.md)
