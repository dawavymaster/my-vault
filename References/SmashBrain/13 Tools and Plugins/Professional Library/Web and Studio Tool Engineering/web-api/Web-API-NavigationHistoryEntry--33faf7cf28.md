---
title: MDN — NavigationHistoryEntry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e19908577f210d3d914773793fdad0a56ee9b2037ea19a9dc893377d26e593a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 330
---

# MDN — NavigationHistoryEntry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Navigation: traverseTo() method](Web-API-Navigation-traverseTo--d78aa8655b.md) · [NavigationHistoryEntry: key property](Web-API-NavigationHistoryEntry-key--845e75abe5.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Referrer-Policy header](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationhistoryentry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationhistoryentry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NavigationHistoryEntry`

## Reference text

The **`NavigationHistoryEntry`** interface of the [Navigation API](https://developer.mozilla.org/en-US/docs/Web/API/Navigation%20API) represents a single navigation history entry.

These objects are commonly accessed via the [Navigation.currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) property and [Navigation.entries()](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/entries) method.

The Navigation API only exposes history entries created in the current browsing context that have the same origin as the current page (e.g., not navigations inside embedded [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s, or cross-origin navigations), providing an accurate list of all previous history entries just for your app. This makes traversing the history a much less fragile proposition than with the older [History API](https://developer.mozilla.org/en-US/docs/Web/API/History%20API).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry)

## Instance properties

_Inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [id](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/id) *[read-only]*
  - : Returns the `id` of the history entry. This is a unique, UA-generated value that always represents a specific history entry, useful to correlate it with an external resource such as a storage cache.
- [index](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/index) *[read-only]*
  - : Returns the index of the history entry in the history entries list (that is, the list returned by [Navigation.entries()](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/entries)), or `-1` if the entry does not appear in the list.
- [key](Web-API-NavigationHistoryEntry-key--845e75abe5.md) *[read-only]*
  - : Returns the `key` of the history entry. This is a unique, UA-generated value that represents the history entry's slot in the entries list rather than the entry itself. It is used to navigate that particular slot via [Navigation.traverseTo()](Web-API-Navigation-traverseTo--d78aa8655b.md). The `key` will be reused by other entries that replace the entry in the list (that is, if the [NavigateEvent.navigationType](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/navigationType) is `replace`).
- [sameDocument](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/sameDocument) *[read-only]*
  - : Returns `true` if this history entry is for the same `document` as the current [Document](Web-API-Document--50ea3a2869.md) value, or `false` otherwise.
- [url](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/url) *[read-only]*
  - : Returns the absolute URL of this history entry. If the entry corresponds to a different document than the current one (like `sameDocument` property is `false`), and that document was fetched with a [Referrer-Policy](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) header set to `no-referrer` or `origin`, the property returns `null`.

## Instance methods

_Inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [getState()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/getState)
  - : Returns a clone of the available state associated with this history entry.

## Events

- [dispose](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/dispose_event)
  - : Fires when the entry is no longer part of the history entry list.

## Examples

```js
function initHomeBtn() {
  // Get the key of the first loaded entry
  // so the user can always go back to this view.
  const { key } = navigation.currentEntry;
  backToHomeButton.onclick = () => {
    navigation.traverseTo(key);
  };
}
// Intercept navigate events, such as link clicks, and
// replace them with single-page navigations
navigation.addEventListener("navigate", (event) => {
  event.intercept({
    async handler() {
      // Navigate to a different view,
      // but the "home" button will always work.
    },
  });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
- [Navigation API live demo](https://mdn.github.io/dom-examples/navigation-api/) ([view demo source](https://github.com/mdn/dom-examples/tree/main/navigation-api))
