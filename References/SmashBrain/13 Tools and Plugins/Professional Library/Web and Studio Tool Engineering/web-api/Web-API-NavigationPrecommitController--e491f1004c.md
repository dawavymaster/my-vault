---
title: MDN — NavigationPrecommitController
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e678407d6eb15bb44f540e1751868b931a9b6a45f14eff257bca021ebad385c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 547
---

# MDN — NavigationPrecommitController

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NavigateEvent: intercept() method](Web-API-NavigateEvent-intercept--40172daaf8.md) · [Navigation: navigate() method](Web-API-Navigation-navigate--dba3a7074a.md) · [NavigationPrecommitController: addHandler() method](Web-API-NavigationPrecommitController-addHandler--c20751c5c5.md) · [NavigationPrecommitController: redirect() method](Web-API-NavigationPrecommitController-redirect--43152599ba.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationprecommitcontroller/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationprecommitcontroller/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NavigationPrecommitController`

## Reference text

The **`NavigationPrecommitController`** interface of the [Navigation API](https://developer.mozilla.org/en-US/docs/Web/API/Navigation%20API) is passed as an argument to a navigation [precommit handler](Web-API-NavigateEvent-intercept--40172daaf8.md) callback.

The callback is used to handle any modifications to the navigation that are required before it is committed (and the destination URL is actually displayed in the browser), such as canceling or redirecting it somewhere else as required.
This interface provides methods to redirect to a new URL and update history and state, and to dynamically configure post-commit navigation behavior.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController)

## Instance methods

- [addHandler()](Web-API-NavigationPrecommitController-addHandler--c20751c5c5.md)
  - : Adds a handler callback function that will be run after the navigation has committed, as though it has been added to [NavigateEvent.intercept()](Web-API-NavigateEvent-intercept--40172daaf8.md) using the [`options.handler`](Web-API-NavigateEvent-intercept--40172daaf8.md) argument.
- [redirect()](Web-API-NavigationPrecommitController-redirect--43152599ba.md)
  - : Redirects the browser to a specified URL and specifies history behavior and any desired state information.

## Description

When specifying same-document navigation behavior via the [NavigateEvent.intercept()](Web-API-NavigateEvent-intercept--40172daaf8.md) method, it is possible to specify navigation precommit actions via the [`precommitHandler`](Web-API-NavigateEvent-intercept--40172daaf8.md) callback. Precommit actions are used to modify or cancel in-flight navigation, or to perform work while the navigation is ongoing and before it is committed (see [Basic precommit navigation example](#basic_precommit_navigation_example)).

To specify the redirect behavior, you use the `NavigationPrecommitController` object that is passed into your the `precommitHandler` callback function.
Inside the function body, you can call the `NavigationPrecommitController.redirect()` method, which takes as an argument an object containing the redirect URL, plus any required history behavior and state information.

After a navigation is committed, a post-commit handler callback can be run in order to perform operations such as fetching and rendering content.
If the post-commit navigation code depends on data gathered at runtime in your `precommitHandler`, you can call the [addHandler()](Web-API-NavigationPrecommitController-addHandler--c20751c5c5.md) in your precommit handler to dynamically add this post-commit handler callback.
Note that if the post-commit code is independent of the pre-commit code you can instead pass the [`handler`](Web-API-NavigateEvent-intercept--40172daaf8.md) callback to the [NavigateEvent.intercept()](Web-API-NavigateEvent-intercept--40172daaf8.md) method.

See the [`intercept()` description](Web-API-NavigateEvent-intercept--40172daaf8.md) for additional context.

## Examples

### Basic precommit navigation example

The following snippet shows how you would redirect the browser to a sign-in page if the user navigates to a restricted page and is not signed in.

```js
navigation.addEventListener("navigate", (event) => {
  const url = new URL(event.destination.url);

  if (url.pathname.startsWith("/restricted/") && !userSignedIn) {
    event.intercept({
      async precommitHandler(controller) {
        controller.redirect("/signin/", {
          state: "signin-redirect",
          history: "push",
        });
      },
    });
  }
});
```

This pattern is simpler than the alternative of canceling the original navigation and starting a new one to the redirect location, because it avoids exposing the intermediate state. For example, only one [navigatesuccess](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigatesuccess_event) or [navigateerror](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigateerror_event) event fires, and if the navigation was triggered by a call to [Navigation.navigate()](Web-API-Navigation-navigate--dba3a7074a.md), the promise only fulfills once the redirect destination is reached.

### Add handler that is conditional on precommit behavior

This is a small modification of the previous example that also shows a message to the user indicating the reason they have landed on the sign-in page after the redirection.
This uses `addHandler()` in the pre-commit handler to add the post-commit handler that displays the message.

```js
navigation.addEventListener("navigate", (event) => {
  const url = new URL(event.destination.url);

  if (url.pathname.startsWith("/restricted/") && !userSignedIn) {
    event.intercept({
      async precommitHandler(controller) {
        controller.redirect("/signin/", {
          state: "signin-redirect",
          history: "push",
        });

        // Use addHandler to trigger logic once the /signin/ page commits
        controller.addHandler(() => {
          showMessage("Please sign in to view that content.");
        });
      },
    });
  }
});
```

One benefit of this approach is that the handler only runs if the redirect is committed.
The handler would be run for all events if it were added by passing [`options.handler`](Web-API-NavigateEvent-intercept--40172daaf8.md) to `intercept()`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPrecommitController)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
