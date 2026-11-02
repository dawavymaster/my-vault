---
title: MDN — Speculation Rules API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ebd7c66f3afbe7f282326f01bf52649e674ad9956d189ac90b82fb6e1949c12
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 4481
upstream_status:
- experimental
---

# MDN — Speculation Rules API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Robots.txt](../glossary/Glossary-Robots-txt--310f2737c5.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [Audio Output Devices API](Web-API-Audio_Output_Devices_API--e523e20b10.md) · [BackgroundFetchManager: fetch() method](Web-API-BackgroundFetchManager-fetch--6f5f845b24.md) · [Background Fetch API](Web-API-Background_Fetch_API--8e31b71782.md) · [Bluetooth: requestDevice() method](Web-API-Bluetooth-requestDevice--349315cb0e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speculation_rules_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speculation_rules_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['html.elements.script.type.speculationrules', 'http.headers.Speculation-Rules']`
- spec-urls: `['https://html.spec.whatwg.org/multipage/speculative-loading.html#speculative-loading', 'https://wicg.github.io/nav-speculation/prerendering.html']`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API)[MDN DefaultAPISidebar — Speculation Rules API](https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API)

The **Speculation Rules API** is designed to improve performance for future navigations. It targets document URLs rather than specific resource files, and so makes sense for multi-page applications (MPAs) rather than single-page applications (SPAs).

The Speculation Rules API provides an alternative to the widely-available [`<link rel="prefetch">`](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md) feature and is designed to supersede the Chrome-only deprecated [`<link rel="prerender">`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/prerender) feature. It provides many improvements over these technologies, along with a more expressive, configurable syntax for specifying which documents should be prefetched or prerendered.

> [!NOTE]
> The Speculation Rules API doesn't handle subresource prefetches; for that you'll need to use `<link rel="prefetch">`.

## Concepts and usage

Speculation rules can be specified inside inline [`<script type="speculationrules">`](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md) elements and external text files referenced by the [Speculation-Rules](../web-http/Web-HTTP-Reference-Headers-Speculation-Rules--94e845bce4.md) response header. The rules are specified as a JSON structure.

A script example:

```html
<script type="speculationrules">
  {
    "prerender": [
      {
        "where": {
          "and": [
            { "href_matches": "/*" },
            { "not": { "href_matches": "/logout" } },
            { "not": { "href_matches": "/*\\?*(^|&)add-to-cart=*" } },
            { "not": { "selector_matches": ".no-prerender" } },
            { "not": { "selector_matches": "[rel~=nofollow]" } }
          ]
        }
      }
    ],
    "prefetch": [
      {
        "urls": ["next.html", "next2.html"],
        "requires": ["anonymous-client-ip-when-cross-origin"],
        "referrer_policy": "no-referrer"
      }
    ]
  }
</script>
```

Speculation rules using a `<script>` element need to be explicitly allowed in the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) [`script-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) directive if the site includes it. This is done by adding one of the `'inline-speculation-rules'` source, a hash-source, or nonce-source.

An HTTP header example:

```http
Speculation-Rules: "/rules/prefetch.json"
```

The text resource containing the speculation rules JSON can have any valid name and extension, but it must be served with an `application/speculationrules+json` MIME type.

> [!NOTE]
> Rules can be specified using both an inline script and the HTTP header simultaneously — all rules applied to a document are parsed and added to the document's speculation rules list.

You specify a different array to contain the rules for each speculative loading type (for example `"prerender"` or `"prefetch"`). Each rule is contained in an object that specifies for example a list of resources to be fetched, plus options such as an explicit [Referrer-Policy](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) setting for each rule. Note that prerendered URLs are also prefetched.

See [`<script type="speculationrules">`](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md) for a full explanation of the available syntax.

### Using prefetching

Including `prefetch` rules inside a `<script type="speculationrules">` element or `Speculation-Rules` header will cause supporting browsers to download the response body of the referenced pages, but none of the subresources referenced by the page. When a prefetched page is navigated to, it will render much more quickly than if it were not prefetched.

The results are kept in a per-document in-memory cache. Any cached prefetches are discarded when you navigate away from the current page, except of course a prefetched document that you then navigate to.

This means that if you prefetch something the user doesn't navigate to, it is generally a waste of resources, although the result may populate the HTTP cache if headers allow. That said, the upfront cost of a prefetch is much smaller than the upfront cost of a prerender, so you are encouraged to adopt prefetching broadly, for example prefetching all of the significant pages on your site, provided they are safe to prefetch (see [Unsafe speculative loading conditions](#unsafe_speculative_loading_conditions) for more details).

Same-site and cross-site prefetches will work, but cross-site prefetches are limited (see ["same-site" and "cross-site"](https://web.dev/articles/same-site-same-origin#same-site-cross-site) for an explanation of the difference between the two). For privacy reasons cross-site prefetches will currently only work if the user has no cookies set for the destination site — we don't want sites to be able to track user activity via prefetched pages (which they may never even actually visit) based on previously-set cookies.

> [!NOTE]
> In the future an opt-in for cross-site prefetches will be provided via the [Supports-Loading-Mode](../web-http/Web-HTTP-Reference-Headers-Supports-Loading-Mode--16981b6bd3.md) header, but this was not implemented at the time of writing (only cross-origin, same-site [prerendering](#using_prerendering) opt-in was available).

For browsers that support it, speculation rules prefetch should be preferred over older prefetch mechanisms, namely [`<link rel="prefetch">`](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md) and [fetch()](Web-API-Window-fetch--920006feb5.md) with a `priority: "low"` option set on it. Because we know that speculation rules prefetch is for navigations, not general resource prefetching, it can be used for cross-site navigations, whereas `<link rel="prefetch">` cannot.

In addition, speculation rules prefetch:

- Automatically lowers the priority when needed (`fetch()` doesn't).
- Is respectful of the user's configuration. For example, prefetching doesn't happen when the user's device is in Battery Saver or Data Saver mode.
- Stores the prefetched resources in a per-document in-memory cache as opposed to the HTTP cache, which may result in slightly faster prefetching.

### Using prerendering

Including `prerender` rules inside a `<script type="speculationrules">` element or `Speculation-Rules` header will cause supporting browsers to fetch, render, and load the content into an invisible tab, stored in a per-document in-memory cache. This includes loading all subresources, running all JavaScript, and even loading subresources and performing data fetches started by JavaScript. Any cached prerenders and their subresources are discarded when you navigate away from the current page, except of course a prerendered document that you then navigate to.

Future navigations to a prerendered page will be near-instant. The browser activates the invisible tab instead of carrying out the usual navigation process, replacing the old foreground page with the prerendered page. If a page is activated before it has fully prerendered, it is activated in its current state and then continues to load, which means you will still see a significant performance improvement.

Prerendering uses memory and network bandwidth. If you prerender something the user doesn't navigate to, these are wasted (although the result may populate the HTTP cache if headers allow, allowing later use). The upfront cost of a prerender is much larger than the upfront cost of a prefetch, and other conditions could also make content unsafe to prerender (see [Unsafe speculative loading conditions](#unsafe_speculative_loading_conditions) for more details). As a result, you are encouraged to adopt prerendering more sparingly, carefully considering cases where there is a high likelihood of the page being navigated to, and you think the user experience benefit is worth the extra cost.

> [!NOTE]
> To put the amount of potential resource wastage in perspective, a prerender uses about the same amount of resources as rendering an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).

> [!NOTE]
> Many APIs will be automatically deferred when prerendering/until activation. See [Platform features deferred or restricted during prerender](#platform_features_deferred_or_restricted_during_prerender) for more details.

Prerendering is restricted to same-origin documents by default. Cross-origin, same-site prerendering is possible — it requires the navigation target to opt-in using the [Supports-Loading-Mode](../web-http/Web-HTTP-Reference-Headers-Supports-Loading-Mode--16981b6bd3.md) header with a value of `credentialed-prerender`. Cross-site prerendering is not possible at this time.

For browsers that support it, speculation rules prerender should be preferred over older prerender mechanisms, namely [`<link rel="prerender">`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/prerender):

- `<link rel="prerender">` is Chrome-specific and was never standardized, and the Chrome engineering team are in the process of sunsetting it.
- It loads subresources loaded via JavaScript, whereas `<link rel="prerender">` doesn't.
- It doesn't get blocked by [Cache-Control](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) settings, whereas `<link rel="prerender">` often does.
- Speculation rules prerender should be treated as a hint and a progressive enhancement. Unlike `<link rel="prerender">`, it is a speculative hint and the browser may choose not to act upon the hint based on user settings, current memory usage, or other heuristics.

### Speculation rules API feature detection

You can check if the Speculation Rules API is supported using the following code:

```js
if (
  HTMLScriptElement.supports &&
  HTMLScriptElement.supports("speculationrules")
) {
  console.log("Your browser supports the Speculation Rules API.");
}
```

For example, you might want to insert speculation rules for prefetching in supporting browsers, but use an older technology such as `<link rel="prefetch">` in others:

```js
if (
  HTMLScriptElement.supports &&
  HTMLScriptElement.supports("speculationrules")
) {
  const specScript = document.createElement("script");
  specScript.type = "speculationrules";
  const specRules = {
    prefetch: [
      {
        source: "list",
        urls: ["/next.html"],
      },
    ],
  };
  specScript.textContent = JSON.stringify(specRules);
  document.body.append(specScript);
} else {
  const linkElem = document.createElement("link");
  linkElem.rel = "prefetch";
  linkElem.href = "/next.html";
  document.head.append(linkElem);
}
```

## Detecting prefetched and prerendered pages

This section looks at different ways to detect whether a requested page has been prefetched or prerendered.

### Server-side detection

Prefetched and prerendered page requests are sent with the [Sec-Purpose](../web-http/Web-HTTP-Reference-Headers-Sec-Purpose--733961bb12.md) request header:

For prefetch:

```http
Sec-Purpose: prefetch
```

For prerender:

```http
Sec-Purpose: prefetch;prerender
```

Servers can respond based on this header, for example, to log speculative load requests, return different content, or even prevent speculative loading from happening. If a non-success response code is returned (any HTTP status other than in the 200-299 range after redirects), then the page will not be prefetched/prerendered. In addition the 204 and 205 status codes also prevent prerendering (but do not prevent prefetch).

Using a non-success code (for example a 503) is the easiest way to prevent speculative loading server-side, although it is usually a better approach to allow the prefetch/prerender, and use JavaScript to delay any actions that should only happen when the page is actually viewed.

### JavaScript prefetch detection

When a page is prefetched, its [PerformanceResourceTiming.deliveryType](Web-API-PerformanceResourceTiming-deliveryType--9ca2ae6663.md) entry will return a value of `"navigational-prefetch"`. You could use the following to run a function when a performance entry of type `"navigational-prefetch"` is received:

```js
if (
  performance.getEntriesByType("navigation")[0].deliveryType ===
  "navigational-prefetch"
) {
  respondToPrefetch(); // Author-defined function
}
```

This technique is useful when measuring performance, or when you want to defer actions that might cause problems if they occur during prefetching (see [Unsafe prefetching](#unsafe_prefetching)).

### JavaScript prerender detection

To run an activity while the page is prerendering, you can check for the [Document.prerendering](Web-API-Document-prerendering--f409d059ab.md) property. You could for example run some analytics:

```js
if (document.prerendering) {
  analytics.sendInfo("got this far during prerendering!");
}
```

When a prerendered document is activated, [PerformanceNavigationTiming.activationStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/activationStart) is set to a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time between when the prerender was started and the document was activated. The following function can check for prerendering _and_ prerendered pages:

```js
function pagePrerendered() {
  return (
    document.prerendering ||
    self.performance?.getEntriesByType?.("navigation")[0]?.activationStart > 0
  );
}
```

When the prerendered page is activated by the user viewing the page, the [prerenderingchange](Web-API-Document-prerenderingchange_event--94010a1258.md) event will fire. This can be used to enable activities that previously would be started by default on page load but which you wish to delay until the page is viewed by the user. The following code sets up an event listener to run a function once prerendering has finished, on a prerendered page, or runs it immediately on a non-prerendered page:

```js
if (document.prerendering) {
  document.addEventListener("prerenderingchange", initAnalytics, {
    once: true,
  });
} else {
  initAnalytics();
}
```

## Unsafe speculative loading conditions

This section covers conditions to look out for, under which prefetching and/or prerendering are **unsafe**. This means that prefetching/prerendering pages that exhibit these conditions may require mitigations in your code, or need to be avoided altogether.

### Unsafe prefetching

As mentioned earlier, we recommend adopting prefetching broadly, as the risk-to-reward ratio is fairly low — the potential for resource wastage is minimal, and the performance improvements can be significant. However, you need to make sure prefetched pages do not cause problems with the flow of your application.

When a prefetch is done, the browser downloads the response body of the referenced page via a single GET request, which the user may navigate to at a future time. Problems can arise specifically when the URL of the request performs a server-initiated side effect that you don't want to happen until the URL is navigated to.

For example:

- Sign-out URLs.
- Language switching URLs.
- "Add to cart" URLs.
- Sign-in flow URLs where the server causes an SMS to be sent, for example as a one-time password (OTP).
- URLs that increment a user's usage allowance numbers, such as consuming their monthly free article allowance or starting the timer on their monthly minutes.
- URLs that initiate server-side ad conversion tracking.

Such issues can be mitigated on the server by watching for the [Sec-Purpose: prefetch](../web-http/Web-HTTP-Reference-Headers-Sec-Purpose--733961bb12.md) header as the requests come in, and then running specific code to defer problematic functionality. Later on, when the page is actually navigated to, you can initiate the deferred functionality via JavaScript if needed.

> [!NOTE]
> You can find more details about the detection code in the [Detecting prefetched and prerendered pages](#detecting_prefetched_and_prerendered_pages) section.

It is also potentially risky to prefetch a document whose server-rendered contents will change due to actions the user can take on the current page. This could include, for example, flash sale pages or movie theater seat maps. Test such cases carefully, and mitigate such issues by updating content once the page is loaded. See [Server-rendered varying state](#server-rendered_varying_state) for more details about these cases.

> [!NOTE]
> Browsers will cache prefetched pages for a short time (Chrome for example caches them for 5 minutes) before discarding them, so in any case, your users might see content that is up to 5 minutes out of date.

Stale prefetches can be cleared using the [prefetchCache](../web-http/Web-HTTP-Reference-Headers-Clear-Site-Data--70550a8893.md) value of the [Clear-Site-Data](../web-http/Web-HTTP-Reference-Headers-Clear-Site-Data--70550a8893.md) response header.
This might be used, for example, when for state changing requests mean that the cached data is no longer valid, such as when logging out of a site.

Prefetching is safe if all side effects of fetching the page result from JavaScript execution, since the JavaScript will not run until activation.

One final tip is to audit the URLs listed as disallowed in your [robots.txt](../glossary/Glossary-Robots-txt--310f2737c5.md) file — normally these URLs point to pages that can only be accessed by authenticated users, and therefore should not be included in search engine results. Many of these will be fine, but it can be a good place to find URLs unsafe for prefetching (i.e., they exhibit the conditions described above).

### Unsafe prerendering

Prerendering is more risky to adopt than prefetching and should therefore be done sparingly, in cases where it is worth it. There are more unsafe conditions to watch out for with prerendering so, while the reward is higher, the risk is too.

When a prerender is done, the browser GETs the URL and renders and loads the content into an invisible tab. This includes running the content's JavaScript and loading all subresources, including those fetched by JavaScript. Content can be potentially unsafe to prerender if any of the following conditions are observed:

- The URL is [unsafe to prefetch](#unsafe_prefetching). Read the previous section first if you haven't already, and understand that these conditions also equally apply to unsafe prerendering.
- The page's JavaScript modifies client-side storage (for example [Web Storage](Web-API-Web_Storage_API--76be8558d5.md) or [IndexedDB](Web-API-IndexedDB_API--e275a22abb.md)) on load in a way that may cause confusing effects in other, non-prerendered pages that the user is currently looking at.
- The page runs JavaScript or loads images that cause side effects such as sending analytics, recording ad impressions, or otherwise modifying the state of the application as if the user had already interacted with it. Again, this can affect the flow of the application, or cause incorrect performance or usage reporting. See [Server-rendered varying state](#server-rendered_varying_state) for more details about such use cases.

To mitigate such problems, you can use the following techniques:

- Watch for the [Sec-Purpose: prefetch](../web-http/Web-HTTP-Reference-Headers-Sec-Purpose--733961bb12.md) header on the server as the requests come in, and then run specific code to defer problematic functionality.
- Use the [prerenderingchange](Web-API-Document-prerenderingchange_event--94010a1258.md) event to detect when the prerendered page is actually activated and run code as a result. This is useful in two cases:
  - Deferring code that may cause problems if it is run before the page is viewed. For example, you may want to wait until after activation to update client-side storage or modify server-side state using JavaScript. This can avoid situations when the UI and the application state become out of sync with one another, for example a shopping cart showing no items even though the user has added some.
  - If the above is not possible, then you could still rerun code after the page is activated to bring the app up-to-date again. For example, a highly dynamic flash sale page might rely on content updates coming in from a third-party library. If you can't delay the updates, you can always get fresh updates once the user views the page. Prerendered pages can be updated in real-time using the [Broadcast Channel API](Web-API-Broadcast_Channel_API--ab43ebaba9.md), or another mechanism such as [fetch()](Web-API-Window-fetch--920006feb5.md) or a [WebSocket](Web-API-WebSocket--6fd54fcb38.md). This guarantees that the user will see up-to-date content after prerendering activation.
- Manage your third-party analytics scripts carefully — if possible, use scripts that are prerendering-aware (for example use the [Document.prerendering](Web-API-Document-prerendering--f409d059ab.md) property to defer running on prerendering pages) such as Google Analytics or NewRelic.
  - Note that loading the contents of cross-origin [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s is delayed while prerendering, until activation occurs. This is done to avoid breakage caused by loading cross-origin pages that are unaware of prerendering, and to avoid complexities around what credentials and storage to expose to these frames. It means that users may initially see blank frames in some cases, but it also means most third-party widgets such as ad tech are safe to use while prerendering.
  - For third-party scripts that are not prerendering-aware, avoid loading them until after activation using the [prerenderingchange](Web-API-Document-prerenderingchange_event--94010a1258.md) event, as mentioned earlier.

### Server-rendered varying state

There are two main types of server-rendered state to be concerned with: **outdated state**, and **user-specific state**. This can cause both unsafe prefetching and prerendering.

- Outdated state: Consider the example of a server-rendered list of blog comments, which may become out of date between the blog post being prerendered, and it being viewed. This might be particularly problematic if the current page is an admin panel where the user is deleting spam comments. If the user then navigates to the blog post, they might be confused as to why they can see the spam comments they just deleted.
- User-specific state: Consider the example of tracking sign-in state via a cookie. Problems can arise like the following:
  - The user visits `https://site.example/a` in tab 1 and `https://site.example/b` in tab 2, while logged out.
  - `https://site.example/b` prerenders `https://site.example/c`. It will be prerendered in a logged-out state.
  - The user signs in to `https://site.example` in tab 1.
  - The user switches to tab 2 and clicks the link to `https://site.example/c`, which activates the prerendered page.
  - Tab 2 displays a signed-out view of `https://site.example/c`, which confuses the user since they thought they were logged in.

User-specific state problems can occur for other user settings, for example language settings, dark-mode preferences, or adding items to a cart. They can also occur when only a single tab is involved:

- Let's say the user visits `https://site.example/product`.
- `https://site.example.com/product` prerenders `https://site.example.com/cart`. It prerenders with 0 items in the cart.
- The user clicks on the "Add to cart" buttons, which initiates a fetch request to add the item to the user's cart (with no page reload).
- The user clicks on the link to `https://site.example.com/cart`, which activates the prerendered page.
- The user sees an empty cart, even though they just added something to it.

The best mitigation for these cases, and indeed any time when content can get out of sync with the server, is for pages to refresh themselves as needed. For example, a server might use the [Broadcast Channel API](Web-API-Broadcast_Channel_API--ab43ebaba9.md), or another mechanism such as [fetch()](Web-API-Window-fetch--920006feb5.md) or a [WebSocket](Web-API-WebSocket--6fd54fcb38.md). Pages can then update themselves appropriately, including speculatively loaded pages that have not yet been activated.

Where refreshes are not possible, speculations can be cleared using the [Clear-Site-Data](../web-http/Web-HTTP-Reference-Headers-Clear-Site-Data--70550a8893.md) response header with the [Clear-Site-Data#prefetchCache](../web-http/Web-HTTP-Reference-Headers-Clear-Site-Data--70550a8893.md) or [Clear-Site-Data#prerenderCache](../web-http/Web-HTTP-Reference-Headers-Clear-Site-Data--70550a8893.md) values (or both) as appropriate.

The header can be returned on any same-site HTTP request (such as an `/api/add-to-cart` API call).

## Session history behavior for prerendered documents

Activating a prerendering/prerendered document behaves like any conventional navigation, from the end-user perspective. The activated document is displayed in the tab and appended to session history, and any existing forward history entries are pruned. Any navigations taking place within the prerendering browsing context _before_ activation do not affect the session history.

From the developer's perspective, a prerendering document can be thought of as having a **trivial session history** where only one entry — the current entry — exists. All navigations within the prerendering context are effectively replaced.

While API features that operate on session history (for example [History](Web-API-History--03b1b9a6f2.md) and [Navigation](Web-API-Navigation--f1ceed2eab.md)) can be called within prerendering documents, they only operate on the context's trivial session history. Consequently, prerendering documents do not take part in their referring page's joint session history. For example, they cannot navigate their referrer via [History.back()](https://developer.mozilla.org/en-US/docs/Web/API/History/back).

This design ensures that users get the expected experience when using the back button — i.e., that they are taken back to the last thing they saw. Once a prerendering document is activated, only a single session history entry gets appended to the joint session history, ignoring any previous navigations that happened within the prerendering browsing context. Going back one step in the joint session history — for example, by pressing the back button — takes the user back to the referrer page.

## Platform features deferred or restricted during prerender

Because a prerendered page is opened in a hidden state, several APIs features that cause potentially intrusive behaviors are not activated in this state, and are instead **deferred** until the page is activated. Other web platform features that are problematic when prerendering are restricted altogether. This section provides details of what features are deferred or restricted.

> [!NOTE]
> In the small number of cases where deferring and restricting are not possible, the prerender is canceled.

### Asynchronous API deferral

Deferring means that the API feature immediately returns a pending promise and then does nothing until page activation. After activation, the feature runs as normal and the promise is resolved or rejected as normal.

The following asynchronous features' results are deferred in prerendered documents until they are activated:

- [Audio Output Devices API](Web-API-Audio_Output_Devices_API--e523e20b10.md): [MediaDevices.selectAudioOutput()](Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md)
- [Background Fetch API](Web-API-Background_Fetch_API--8e31b71782.md): [BackgroundFetchManager.fetch()](Web-API-BackgroundFetchManager-fetch--6f5f845b24.md)
- [Broadcast Channel API](Web-API-Broadcast_Channel_API--ab43ebaba9.md): [BroadcastChannel.postMessage()](Web-API-BroadcastChannel-postMessage--5b6990cbf4.md)
- [Credential Management API](Web-API-Credential_Management_API--5d32e0b588.md): [CredentialsContainer.create()](Web-API-CredentialsContainer-create--c385dff349.md), [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md), [CredentialsContainer.store()](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/store)
- [Encrypted Media Extensions API](Web-API-Encrypted_Media_Extensions_API--d957400f50.md): [Navigator.requestMediaKeySystemAccess()](Web-API-Navigator-requestMediaKeySystemAccess--7017805158.md)
- [Gamepad API](Web-API-Gamepad_API--abac16851f.md): [Navigator.getGamepads()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getGamepads), [gamepadconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepadconnected_event) event, [gamepaddisconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepaddisconnected_event) event
- [Geolocation API](Web-API-Geolocation_API--901036a048.md): [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md), [Geolocation.watchPosition()](Web-API-Geolocation-watchPosition--63c89573e8.md), [Geolocation.clearWatch()](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/clearWatch)
- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) API: The playback position will not advance while the containing document is prerendering
- [Idle Detection API](Web-API-Idle_Detection_API--17d3636959.md): [IdleDetector.start()](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/start)
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md): [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) (and the legacy [Navigator.getUserMedia()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getUserMedia) version), [MediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md)
- [Notifications API](Web-API-Notifications_API--7b644fc534.md): [Notification()](Web-API-Notification-Notification--542cbe57a6.md) constructor, [Notification.requestPermission()](Web-API-Notification-requestPermission_static--b3140d6e36.md)
- [Push API](Web-API-Push_API--6c4c9c2f0d.md): [PushManager.subscribe()](Web-API-PushManager-subscribe--147aa5e11d.md)
- [Screen Orientation API](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Orientation_API): [ScreenOrientation.lock()](Web-API-ScreenOrientation-lock--5fce3c1bec.md), [ScreenOrientation.unlock()](https://developer.mozilla.org/en-US/docs/Web/API/ScreenOrientation/unlock)
- [Sensor APIs](Web-API-Sensor_APIs--a770137201.md): [Sensor.start()](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/start)
- [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md): [ServiceWorker.postMessage()](Web-API-ServiceWorker-postMessage--8c096ec69d.md), [ServiceWorkerContainer.register()](Web-API-ServiceWorkerContainer-register--621eccdc62.md), [ServiceWorkerRegistration.update()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/update), [ServiceWorkerRegistration.unregister()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/unregister)
- [Storage API](Web-API-Storage_API--1c1de9849d.md): [StorageManager.persist()](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/persist)
- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md): [AudioContext](Web-API-AudioContext--93abcf6983.md)s are not allowed to start while the containing document is prerendering
- [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md): [Bluetooth.getDevices()](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/getDevices), [Bluetooth.requestDevice()](Web-API-Bluetooth-requestDevice--349315cb0e.md)
- [WebHID API](Web-API-WebHID_API--dea2b0d770.md): [HID.getDevices()](https://developer.mozilla.org/en-US/docs/Web/API/HID/getDevices), [HID.requestDevice()](Web-API-HID-requestDevice--535ed629a9.md)
- [Web Locks API](Web-API-Web_Locks_API--327c4ffd8b.md): [LockManager.query()](Web-API-LockManager-query--175fdd13b3.md), [LockManager.request()](Web-API-LockManager-request--79c0370aca.md)
- [Web MIDI API](Web-API-Web_MIDI_API--008dc6a828.md): [Navigator.requestMIDIAccess()](Web-API-Navigator-requestMIDIAccess--212f243d11.md)
- [Web NFC API](https://developer.mozilla.org/en-US/docs/Web/API/Web_NFC_API): [NDefReader.write()](Web-API-NDEFReader-write--a7836605d9.md), [NDefReader.scan()](Web-API-NDEFReader-scan--4f81ed1b92.md)
- [Web Serial API](Web-API-Web_Serial_API--ac6cb980c8.md): [Serial.getPorts()](https://developer.mozilla.org/en-US/docs/Web/API/Serial/getPorts), [Serial.requestPort()](Web-API-Serial-requestPort--f82969eee9.md)
- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md): [SpeechRecognition.abort()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/abort), [SpeechRecognition.start()](Web-API-SpeechRecognition-start--54ad139968.md), [SpeechRecognition.stop()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/stop), [SpeechSynthesis.cancel()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/cancel), [SpeechSynthesis.pause()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/pause), [SpeechSynthesis.resume()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/resume), [SpeechSynthesis.speak()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/speak)
- [WebUSB API](Web-API-WebUSB_API--430c33e656.md): [USB.getDevices()](https://developer.mozilla.org/en-US/docs/Web/API/USB/getDevices), [USB.requestDevice()](Web-API-USB-requestDevice--cc962cd475.md)
- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md): [XRSystem.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md)

### Implicitly restricted APIs

The following features will automatically fail or no-op in documents that are not activated.

APIs that require [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation) or [sticky activation](https://developer.mozilla.org/en-US/docs/Glossary/sticky%20activation):

- Confirmation dialogs generated by the [beforeunload](Web-API-Window-beforeunload_event--10b47428bf.md) event
- The firing of any events in the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md).
- [File System API](Web-API-File_System_API--ad68eb0532.md): [Window.showDirectoryPicker()](Web-API-Window-showDirectoryPicker--9cd5438ce0.md), [Window.showOpenFilePicker()](Web-API-Window-showOpenFilePicker--aee5f28d69.md), [Window.showSaveFilePicker()](Web-API-Window-showSaveFilePicker--13d41b3719.md)
- [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md): [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md)
- [Idle Detection API](Web-API-Idle_Detection_API--17d3636959.md): [IdleDetector.requestPermission()](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/requestPermission_static)
- [Keyboard API](Web-API-Keyboard_API--33a5625041.md): [Keyboard.lock()](Web-API-Keyboard-lock--35191a452c.md) (which requires fullscreen)
- [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md): [PaymentRequest.show()](Web-API-PaymentRequest-show--10288ff0d5.md)
- [Presentation API](Web-API-Presentation_API--3946057cb4.md): [PresentationRequest.start()](https://developer.mozilla.org/en-US/docs/Web/API/PresentationRequest/start)
- [Pointer Lock API](Web-API-Pointer_Lock_API--79ab3e5907.md): [Element.requestPointerLock()](Web-API-Element-requestPointerLock--eb39ecafa2.md)
- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md): [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
- [Web Share API](Web-API-Web_Share_API--45f4188d0d.md): [Navigator.share()](Web-API-Navigator-share--613cd9b4ac.md)
- [Window.open()](Web-API-Window-open--d2ca9b46c1.md)

APIs that require the containing document to be focused:

- [Clipboard API](Web-API-Clipboard_API--12be9dc917.md): [Clipboard.read()](Web-API-Clipboard-read--ccc6b05809.md), [Clipboard.readText()](Web-API-Clipboard-readText--9610ab128f.md), [Clipboard.write()](Web-API-Clipboard-write--e170f25d91.md), [Clipboard.writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText)

APIs that require the containing document's [Document.visibilityState](https://developer.mozilla.org/en-US/docs/Web/API/Document/visibilityState) to be `"visible"`:

- [Picture-in-Picture API](Web-API-Picture-in-Picture_API--962b0300bc.md): [HTMLVideoElement.requestPictureInPicture()](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md) (requires the containing document's visibility state to be `"visible"`, _or_ [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation))
- [Screen Wake Lock API](Web-API-Screen_Wake_Lock_API--d8c23a22cc.md): [WakeLock.request()](Web-API-WakeLock-request--2201643afe.md)

### Other restricted features

- Download links, i.e., [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) and [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) elements with the `download` attribute, will have their downloads delayed until prerendering has finished.
- No cross-site navigations: Any prerendering document that navigates to a different site will be immediately discarded before a request to that other site is sent.
- Restricted URLs: Prerendering documents cannot host non-HTTP(S) top-level URLs. Including the following URL types will cause the prerender to be immediately discarded:
  - [`javascript:` URLs](../web-uri/Web-URI-Reference-Schemes-javascript--32a967a624.md)
  - [`data:` URLs](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md)
  - [`blob:` URLs](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md)
  - `about:` URLs, including `about:blank` and `about:srcdoc`
- Session storage: [Window.sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md) can be used, but the behavior is very specific, to avoid breaking sites that expect only one page to access the tab's session storage at a time. A prerendered page therefore starts out with a clone of the tab's session storage state from when it was created. Upon activation, the prerendered page's storage clone is discarded, and the tab's main storage state is used instead. Pages that use session storage can use the [prerenderingchange](Web-API-Document-prerenderingchange_event--94010a1258.md) event to detect when this storage swap occurs.
- [Window.print()](https://developer.mozilla.org/en-US/docs/Web/API/Window/print): Any calls to this method are ignored.
- "Simple dialog methods" are restricted as follows:
  - [Window.alert()](Web-API-Window-alert--b0356be752.md) immediately returns without showing a dialog.
  - [Window.confirm()](Web-API-Window-confirm--1dc5ec746e.md) immediately returns `false` without showing a dialog.
  - [Window.prompt()](Web-API-Window-prompt--d3501707b2.md) immediately returns an empty string (`""`) without showing a dialog.
- Dedicated/shared worker scripts are loaded, but their execution is deferred until the prerendered document is activated.
- Cross-origin [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) loads are delayed while prerendering until after the page is activated.

## Interfaces

The Speculation Rules API does not define any interfaces of its own.

### Extensions to other interfaces

- [Document.prerendering](Web-API-Document-prerendering--f409d059ab.md) *[experimental]*
  - : A boolean property that returns `true` if the document is currently in the process of prerendering.
- [prerenderingchange](Web-API-Document-prerenderingchange_event--94010a1258.md) event *[experimental]*
  - : Fired on a prerendered document when it is activated (i.e., the user views the page).
- [PerformanceNavigationTiming.activationStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/activationStart) *[experimental]*
  - : A number representing the time between when a document starts prerendering and when it is activated.
- [PerformanceResourceTiming.deliveryType](Web-API-PerformanceResourceTiming-deliveryType--9ca2ae6663.md) `"navigational-prefetch"` value *[experimental]*
  - : Signals that the type of a performance entry is a prefetch.

## HTTP headers

- [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) `'inline-speculation-rules'` value *[experimental]*
  - : Used to opt-in to allowing usage of `<script type="speculationrules">` to define speculation rules on the document being fetched.
- [Clear-Site-Data](../web-http/Web-HTTP-Reference-Headers-Clear-Site-Data--70550a8893.md) `'prefetchCache'` and `'prerenderCache'` values *[experimental]*
  - : Use to clear speculations. For example, when state changes that renders the speculations stale.
- [Speculation-Rules](../web-http/Web-HTTP-Reference-Headers-Speculation-Rules--94e845bce4.md) *[experimental]*
  - : Provides a list of URLs pointing to text resources containing speculation rule JSON definitions. When the response is an HTML document, these rules will be added to the document's speculation rule set.
- [Supports-Loading-Mode](../web-http/Web-HTTP-Reference-Headers-Supports-Loading-Mode--16981b6bd3.md) *[experimental]*
  - : Set by a navigation target to opt-in to using various higher-risk loading modes. For example, cross-origin, same-site prerendering requires a `Supports-Loading-Mode` value of `credentialed-prerender`.

## HTML features

- [`<script type="speculationrules">`](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md) *[experimental]*
  - : Used to define a set of prefetch and/or prerender speculation rules inside the current document, which are added to the document's speculation rule set.

## Examples

For code examples, see [Prerender pages in Chrome for instant page navigations](https://developer.chrome.com/docs/web-platform/prerender-pages) on developer.chrome.com (2025)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API)

## See also

- [Speculative loading](../web-performance/Web-Performance-Guides-Speculative_loading--90cb44a9d1.md) for a comparison of speculation rules and other similar performance improvement features.
