---
title: 'MDN — NavigationHistoryEntry: key property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/key
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5550bdb227e0e1546c973f9026b524a462a65e8f21f9ef9d267d7602e11577e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — NavigationHistoryEntry: key property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Navigation: traverseTo() method](Web-API-Navigation-traverseTo--d78aa8655b.md) · [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/key) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationhistoryentry/key/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationhistoryentry/key/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.NavigationHistoryEntry.key`

## Reference text

The **`key`** read-only property of the [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) interface returns the `key` of the history entry, or an empty string if current document is not fully active. This is a unique, UA-generated value that represents the history entry's slot in the entries list. It is used to navigate that particular slot via [Navigation.traverseTo()](Web-API-Navigation-traverseTo--d78aa8655b.md). The `key` will be reused by other entries that replace the entry in the list (that is, if the [NavigateEvent.navigationType](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/navigationType) is `replace`).

This differs from the [id](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/id) of a history entry. The `id` is a unique, UA-generated value that always represents a specific history entry rather than its slot in the entries list. This is useful to correlate it with an external resource such as a storage cache.

## Value

A string representing the `key` of the [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md).

## Examples

### Basic usage

```js
const current = navigation.currentEntry;
console.log(current.key);
```

### Set up a home button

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/key)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/key)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
