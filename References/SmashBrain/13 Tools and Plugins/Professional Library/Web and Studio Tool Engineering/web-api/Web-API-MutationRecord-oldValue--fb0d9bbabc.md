---
title: 'MDN — MutationRecord: oldValue property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/oldValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7eebb3edfac1efe0d855db7ba166da1ab1cb51f7a8bf916f28aefb9dba8434ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — MutationRecord: oldValue property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [MutationObserver: MutationObserver() constructor](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) · [MutationObserver: observe() method](Web-API-MutationObserver-observe--22cc252366.md) · [MutationRecord](Web-API-MutationRecord--3267265c84.md) · [MutationRecord: type property](Web-API-MutationRecord-type--e7e2fae1cd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/oldValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/oldvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mutationrecord/oldvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MutationRecord.oldValue`

## Reference text

The [MutationRecord](Web-API-MutationRecord--3267265c84.md) read-only property **`oldValue`** contains the character data or attribute value of an observed node before it was changed.

## Value

A string representing the old value of an attribute which has been changed, if:

- the `attributeOldValue` parameter to [MutationObserver.observe()](Web-API-MutationObserver-observe--22cc252366.md) is `true`
- the `attributes` parameter to [MutationObserver.observe()](Web-API-MutationObserver-observe--22cc252366.md) is `true` or omitted
- the mutation [type](Web-API-MutationRecord-type--e7e2fae1cd.md) is `attributes`.

A string representing the old value of a [CharacterData](Web-API-CharacterData--b062658bac.md) node that has been changed, if:

- the `characterDataOldValue` parameter to [MutationObserver.observe()](Web-API-MutationObserver-observe--22cc252366.md) is `true`
- the `characterData` parameter to [MutationObserver.observe()](Web-API-MutationObserver-observe--22cc252366.md) is `true` or omitted
- the mutation [type](Web-API-MutationRecord-type--e7e2fae1cd.md) is `characterData`.

Otherwise this property is `null`.

## Examples

### Show old color value

In the following example, there is a button that changes the color of an `h1` to a random new color. A [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) is used to observe the target node (`h1`) for changes to the attribute; when a change is detected, the observer calls a function, `logOldValue()`.

The `logOldValue()` function is passed the `mutationRecords` array, which contains the `MutationRecord` objects. The `oldValue` property of the `MutationRecord` object is then displayed, in the color of the old value.

#### HTML

```html
<h1 id="h1">Hi, Mom!</h1>
<button id="changeColorButton">Change color</button>
<p id="log"></p>
```

#### JavaScript

```js
const h1 = document.getElementById("h1");
const changeValueButton = document.getElementById("changeColorButton");
const log = document.getElementById("log");

changeColorButton.addEventListener("click", () => {
  // Random 6 character hexadecimal number to use as the hex color value
  const newColor = Math.floor(Math.random() * 16777215).toString(16);
  h1.style.color = `#${newColor}`;
});

function logOldValue(mutationRecordArray) {
  for (const record of mutationRecordArray) {
    log.textContent = `Old value: ${record.oldValue}`;
    log.style.cssText = record.oldValue;
  }
}

const observer = new MutationObserver(logOldValue);
observer.observe(h1, {
  attributes: true,
  attributeOldValue: true,
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/oldValue)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/oldValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord/oldValue)
