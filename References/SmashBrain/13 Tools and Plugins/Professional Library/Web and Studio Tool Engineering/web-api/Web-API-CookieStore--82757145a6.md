---
title: MDN — CookieStore
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CookieStore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: edead98841067066c045d29eb84fada2feddb40819ea343a17a0ef25e20c0125
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 467
---

# MDN — CookieStore

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [How do you set up a local testing server?](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md) · [CookieStore: delete() method](Web-API-CookieStore-delete--f1df96ae8e.md) · [CookieStore: get() method](Web-API-CookieStore-get--a68e120f36.md) · [CookieStore: getAll() method](Web-API-CookieStore-getAll--aabdd60e47.md) · [CookieStore: set() method](Web-API-CookieStore-set--d83fbae8d5.md) · [Document: cookie property](Web-API-Document-cookie--d7837dab31.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CookieStore`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`CookieStore`** interface of the [Cookie Store API](https://developer.mozilla.org/en-US/docs/Web/API/Cookie%20Store%20API) provides methods for getting and setting cookies asynchronously from either a page or a service worker.

The `CookieStore` is accessed via attributes in the global scope in a [Window](Web-API-Window--0813be973f.md) or [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) context. Therefore there is no constructor.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore)

## Instance methods

- [CookieStore.delete()](Web-API-CookieStore-delete--f1df96ae8e.md)
  - : The `delete()` method deletes a cookie with the given `name` or `options` object.
    It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the deletion completes or if no cookies are matched.
- [CookieStore.get()](Web-API-CookieStore-get--a68e120f36.md)
  - : The `get()` method gets a single cookie with the given `name` or `options` object.
    It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with details of a single cookie.
- [CookieStore.getAll()](Web-API-CookieStore-getAll--aabdd60e47.md)
  - : The `getAll()` method gets all matching cookies.
    It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a list of cookies.
- [CookieStore.set()](Web-API-CookieStore-set--d83fbae8d5.md)
  - : The `set()` method sets a cookie with the given `name` and `value` or `options` object.
    It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the cookie is set.

## Events

- [change](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/change_event)
  - : The `change` event fires when a change is made to any cookie.

## Examples

The examples below can be tested by copying the code into a test harness and running it with a [local server](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md), or deploying it to a website site such as GitHub pages.

<!-- The examples don't work as live examples in MDN environment (due to unknown errors) -->

### Setting cookies

This example shows how to set cookies by passing a `name` and `value`, and by setting an `options` value.

The `cookieTest()` method sets one cookie with `name` and `value` properties and another with `name`, `value`, and `expires` properties.
We then use the [CookieStore.get()](Web-API-CookieStore-get--a68e120f36.md) method to get each of the cookies, which are then logged.

```js
async function cookieTest() {
  // Set cookie: passing name and value
  try {
    await cookieStore.set("cookie1", "cookie1-value");
  } catch (error) {
    console.log(`Error setting cookie1: ${error}`);
  }

  // Set cookie: passing options
  const day = 24 * 60 * 60 * 1000;

  try {
    await cookieStore.set({
      name: "cookie2",
      value: "cookie2-value",
      expires: Date.now() + day,
      partitioned: true,
    });
  } catch (error) {
    log(`Error setting cookie2: ${error}`);
  }

  // Get named cookies and log their properties
  const cookie1 = await cookieStore.get("cookie1");
  console.log(cookie1);

  const cookie2 = await cookieStore.get("cookie2");
  console.log(cookie2);
}

cookieTest();
```

> [!NOTE]
> In [supporting browsers](Web-API-CookieStore-set--d83fbae8d5.md), you can set the cookie's expiry using `maxAge` instead of `expires`.

### Getting cookies

This example shows how you can get a particular cookie using [CookieStore.get()](Web-API-CookieStore-get--a68e120f36.md) or all cookies using [CookieStore.getAll()](Web-API-CookieStore-getAll--aabdd60e47.md).

The example code first sets three cookies that we'll use for demonstrating the get methods.
First it creates `cookie1` and `cookie2` using the [CookieStore.set()](Web-API-CookieStore-set--d83fbae8d5.md) method.
Then it creates a third cookie using the older synchronous [Document.cookie](Web-API-Document-cookie--d7837dab31.md) property (just so we can show that these are also fetched using the `get()` and `getAll()` methods).

The code then uses [CookieStore.get()](Web-API-CookieStore-get--a68e120f36.md) to fetch "cookie1" and log its properties, and [CookieStore.getAll()](Web-API-CookieStore-getAll--aabdd60e47.md) (without arguments) to fetch all cookies in the current context.

```js
async function cookieTest() {
  // Set a cookie passing name and value
  try {
    await cookieStore.set("cookie1", "cookie1-value");
  } catch (error) {
    console.log(`Error setting cookie1: ${error}`);
  }

  // Set a cookie passing an options object
  const day = 24 * 60 * 60 * 1000;
  try {
    await cookieStore.set({
      name: "cookie2",
      value: `cookie2-value`,
      expires: Date.now() + day,
      partitioned: true,
    });
  } catch (error) {
    console.log(`Error setting cookie2: ${error}`);
  }

  // Set cookie using document.cookie
  // (to demonstrate these are fetched too)
  document.cookie = "favorite_food=tripe; SameSite=None; Secure";

  // Get named cookie and log properties
  const cookie1 = await cookieStore.get("cookie1");
  console.log(cookie1);

  // Get all cookies and log each
  const cookies = await cookieStore.getAll();
  if (cookies.length > 0) {
    console.log(`getAll(): ${cookies.length}:`);
    cookies.forEach((cookie) => console.log(cookie));
  } else {
    console.log("Cookies not found");
  }
}

cookieTest();
```

The example should log "cookie1" and all three cookies separately.
One thing to note is that the cookie created using [Document.cookie](Web-API-Document-cookie--d7837dab31.md) may have a different path than those created using [set()](Web-API-CookieStore-set--d83fbae8d5.md) (which defaults to `/`).

### Delete a named cookie

This example shows how to delete a named cookie using the [delete()](Web-API-CookieStore-delete--f1df96ae8e.md) method.

The code first sets two cookies and logs them to the console.
We then delete one of the cookies, and then list all cookies again.
The deleted cookie ("cookie1") is present in the first log array, and not in the second.

```js
async function cookieTest() {
  // Set two cookies
  try {
    await cookieStore.set("cookie1", "cookie1-value");
  } catch (error) {
    console.log(`Error setting cookie1: ${error}`);
  }

  try {
    await cookieStore.set("cookie2", "cookie2-value");
  } catch (error) {
    console.log(`Error setting cookie2: ${error}`);
  }

  // Log cookie names
  let cookieNames = (await cookieStore.getAll())
    .map((cookie) => cookie.name)
    .join(" ");
  console.log(`Initial cookies: ${cookieNames}`);

  // Delete cookie1
  await cookieStore.delete("cookie1");

  // Log cookies again (to show cookie1 deleted)
  cookieNames = (await cookieStore.getAll())
    .map((cookie) => cookie.name)
    .join(" ");
  console.log(
    `Cookies remaining after attempted deletions (cookie1 should be deleted): ${cookieNames}`,
  );
}

cookieTest();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore)
