---
title: MDN — HTMLDetailsElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLDetailsElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 166289e8df39c3e32ca2198db4856f23f8eb4dcde6e3ee6bb952889d328f1e40
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — HTMLDetailsElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: toggle event](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) · [`<details>` HTML details disclosure element](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) · [`<summary>` HTML disclosure summary element](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDetailsElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldetailselement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldetailselement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `['api.HTMLDetailsElement', 'api.HTMLElement.toggle_event.details_elements']`

## Reference text

The **`HTMLDetailsElement`** interface provides special properties (beyond the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDetailsElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLDetailsElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDetailsElement/name)
  - : A string reflecting the [`name`](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) HTML attribute, which allows you to create a group of mutually-exclusive [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) elements. Opening one of the named `<details>` elements of this group causes other elements of the group to close.
- [HTMLDetailsElement.open](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDetailsElement/open)
  - : A boolean value reflecting the [`open`](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) HTML attribute, indicating whether or not the element's contents (not counting the [summary](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md)) is to be shown to the user.

## Instance methods

_No specific method; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Events

_Inherits events from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Examples

### Log chapters as they are opened and closed

This example uses the `HTMLElement` [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event to add and remove chapters from a log aside as they are opened and closed.

#### HTML

```html
<section id="summaries">
  <p>Chapter summaries:</p>
  <details id="ch1">
    <summary>Chapter I</summary>
    Philosophy reproves Boethius for the foolishness of his complaints against
    Fortune. Her very nature is caprice.
  </details>
  <details id="ch2">
    <summary>Chapter II</summary>
    Philosophy in Fortune's name replies to Boethius' reproaches, and proves
    that the gifts of Fortune are hers to give and to take away.
  </details>
  <details id="ch3">
    <summary>Chapter III</summary>
    Boethius falls back upon his present sense of misery. Philosophy reminds him
    of the brilliancy of his former fortunes.
  </details>
</section>
<aside id="log">
  <p>Open chapters:</p>
  <div data-id="ch1" hidden>I</div>
  <div data-id="ch2" hidden>II</div>
  <div data-id="ch3" hidden>III</div>
</aside>
```

#### CSS

```css
body {
  display: flex;
}

#log {
  flex-shrink: 0;
  padding-left: 3em;
}

#summaries {
  flex-grow: 1;
}
```

#### JavaScript

```js
function logItem(e) {
  console.log(e);
  const item = document.querySelector(`[data-id=${e.target.id}]`);
  item.toggleAttribute("hidden");
}

const chapters = document.querySelectorAll("details");
chapters.forEach((chapter) => {
  chapter.addEventListener("toggle", logItem);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDetailsElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDetailsElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDetailsElement)

## See also

- The HTML element implementing this interface: [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md)
