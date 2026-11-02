---
title: 'MDN — Navigation: traverseTo() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigation/traverseTo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 60db2c67253acc900d48980c7fc08bed8f3a890373a3631c194e9cd630eb7a8c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 213
---

# MDN — Navigation: traverseTo() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Navigation](Web-API-Navigation--f1ceed2eab.md) · [Navigation: navigate event](Web-API-Navigation-navigate_event--be94c3783a.md) · [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) · [NavigationHistoryEntry: key property](Web-API-NavigationHistoryEntry-key--845e75abe5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/traverseTo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/traverseto/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigation/traverseto/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigation.traverseTo`

## Reference text

The **`traverseTo()`** method of the [Navigation](Web-API-Navigation--f1ceed2eab.md) interface navigates to the [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) identified by the given [key](Web-API-NavigationHistoryEntry-key--845e75abe5.md).

## Syntax

```js-nolint
traverseTo(key)
traverseTo(key, options)
```

### Parameters

- `key`
  - : The `key` of the [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) to navigate to.
- `options` *[optional]*
  - : An options object containing the following properties:
    - `info` *[optional]*
      - : Developer-defined information to be passed along to the [navigate](Web-API-Navigation-navigate_event--be94c3783a.md) event, made available in [NavigateEvent.info](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/info). This can be any data type. You might, for example, wish to display newly-navigated content with a different animation depending on how it was navigated to (swipe left, swipe right, or go home). A string indicating which animation to use could be passed in as `info`.

### Return value

An object with the following properties:

- `committed`
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will fulfill when the visible URL has changed and a new [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) has been created.
- `finished`
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will fulfill when all promises returned by the `intercept()` handler are fulfilled. This is equivalent to the [NavigationTransition.finished](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition/finished) promise fulfilling, when the [navigatesuccess](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigatesuccess_event) event fires.

Either one of these promises rejects if the navigation has failed for some reason.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [Navigation.currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry)'s [NavigationHistoryEntry.index](https://developer.mozilla.org/en-US/docs/Web/API/NavigationHistoryEntry/index) value is -1, meaning the current [Document](Web-API-Document--50ea3a2869.md) is not yet active, or if the navigation history list does not contain a [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) with the specified key, or if the current [Document](Web-API-Document--50ea3a2869.md) is unloading.

## Examples

### Set up home button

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/traverseTo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/traverseTo)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
