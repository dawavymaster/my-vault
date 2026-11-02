---
title: MDN — `browsingContext.getTree` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/getTree
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2fdfbe032b27956ebdda060f3eb09aa84dc275d189cd52f4745f7174fc72c6c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 932
---

# MDN — `browsingContext.getTree` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: open() method](../web-api/Web-API-Window-open--d2ca9b46c1.md) · [Window: opener property](../web-api/Web-API-Window-opener--18af04cafb.md) · [`rel="noopener"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-noopener--ce181b0302.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/getTree) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/gettree/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/gettree/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browsingContext.getTree`

## Reference text

The `browsingContext.getTree` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module returns the tree of all [top-level contexts](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) or the subtree starting with the specified context.

## Syntax

```json-nolint
/* Without optional parameters */
{
  "method": "browsingContext.getTree",
  "params": {}
}

/* With optional parameters */
{
  "method": "browsingContext.getTree",
  "params": {
    "maxDepth": 1,
    "root": "93ee5bd6-d256-4608-a002-9a8995cc0e5f"
  }
}
```

### Parameters

The `params` field can contain:

- `maxDepth` *[optional]*
  - : A non-negative integer that specifies the maximum depth of the tree to return.
    If not included, which is equivalent to the value `null`, the full tree is returned.
    A value of `0` returns only the root context itself.
    For example, if a top-level context contains an `<iframe>`, which itself contains another `<iframe>`, then a `maxDepth` of `0` returns only the top-level context; a `maxDepth` of `1` returns the top-level context and the first `<iframe>`, but not the nested one.
- `root` *[optional]*
  - : A string that contains the ID of the context to use as the root of the returned tree.
    Context IDs are returned by commands such as [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md) or events such as [`browsingContext.contextCreated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextCreat--9331f2212b.md).
    If not included, all [top-level contexts](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) are returned.

### Return value

The `result` object in the response contains the following fields:

- `contexts`
  - : An array of context objects, each representing the properties of a context. Each object has the following fields:
    - `children`
      - : An array of context objects that represents the child contexts of this context. Each child object has the same structure, with its own `children` array, making this a recursive representation of the context tree.
        An empty array indicates that the context has no children, while a `null` value indicates that children are excluded from the response, such as when the `maxDepth` limit is reached.
    - `clientWindow`
      - : A string that contains the ID of the [client window](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) that contains this context.
    - `context`
      - : A string that contains the ID of the context.
    - `originalOpener`
      - : A string that contains the ID of the context that originally opened this context.
        The value is `null` if the context was opened directly (not by another context).

        > [!NOTE]
        > `originalOpener` is set once when the context is created. It never changes and always retains the opener's context ID. This differs from the JavaScript [`window.opener`](../web-api/Web-API-Window-opener--18af04cafb.md) property, which references the window that opened the current window — it becomes `null` if the [`rel=noopener`](../web-html/Web-HTML-Reference-Attributes-rel-noopener--ce181b0302.md) attribute is used on the link or if the [`noopener`](../web-api/Web-API-Window-open--d2ca9b46c1.md) window feature is specified in [window.open()](../web-api/Web-API-Window-open--d2ca9b46c1.md).

    - `parent` *[optional]*
      - : A string that contains the ID of the parent context.
        The value is `null` if the context has no parent.
        This field is present only for the root-level items in the returned array.
    - `url`
      - : A string that contains the URL of the context, including the fragment.
    - `userContext`
      - : A string that contains the ID of the [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) associated with this context.

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.
- `no such frame`
  - : No context with the given `root` ID is found.

## Examples

### Getting all top-level contexts

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md).

Suppose two tabs are open in the browser: the first tab at `https://example.com/page1.html` has an `<iframe>` loading `https://example.com/frame.html`, and the second tab shows `https://example.com/page2.html`:

```plain
Browser
├── https://example.com/page1.html (Tab 1)
│   └── https://example.com/frame.html (<iframe>)
└── https://example.com/page2.html (Tab 2)
```

Send the following message to get the full context tree:

```json
{
  "id": 1,
  "method": "browsingContext.getTree",
  "params": {}
}
```

The `contexts` array lists the two top-level contexts. The `<iframe>` inside Tab 1 appears nested under its `children`. The browser responds as follows:

```json-nolint
{
  "id": 1,
  "type": "success",
  "result": {
    "contexts": [
      {
        "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f", // Tab 1
        "children": [
          // Tab 1 has one child <iframe>
          {
            "context": "6442450945", // The <iframe>
            "children": [], // No child contexts
            "originalOpener": null,
            "url": "https://example.com/frame.html",
            "userContext": "default",
            "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386"
          }
        ],
        "originalOpener": null,
        "url": "https://example.com/page1.html",
        "userContext": "default",
        "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
        "parent": null
      },
      {
        "context": "32ed30da-24ad-459d-8f0d-660526e92d96", // Tab 2
        "children": [], // No child contexts
        "originalOpener": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
        "url": "https://example.com/page2.html",
        "userContext": "default",
        "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
        "parent": null
      }
    ]
  }
}
```

### Getting a subtree from a specific context

Using the same setup as in the previous example, to get only Tab 1 and its immediate child context, send the following message with Tab 1's context ID as `root` and `maxDepth` set to `1`:

```json
{
  "id": 2,
  "method": "browsingContext.getTree",
  "params": {
    "root": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "maxDepth": 1
  }
}
```

The browser responds with Tab 1 and its immediate child. The `children` field for the iframe is `null`; the `maxDepth` setting of `1` limits the response to one level below the root, so the `<iframe>`'s own children are not included:

```json
{
  "id": 2,
  "type": "success",
  "result": {
    "contexts": [
      {
        "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
        "children": [
          {
            "context": "6442450945",
            "children": null,
            "originalOpener": null,
            "url": "https://example.com/frame.html",
            "userContext": "default",
            "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386"
          }
        ],
        "originalOpener": null,
        "url": "https://example.com/page1.html",
        "userContext": "default",
        "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
        "parent": null
      }
    ]
  }
}
```

In this example, if the `root` parameter of the `browsingContext.getTree` message were set to the iframe's context ID (`"6442450945"`), the `<iframe>`'s `parent` field in the response would be `"93ee5bd6-d256-4608-a002-9a8995cc0e5f"` (Tab 1's context ID) rather than `null`.

To limit the lookup to only the root context with no children, set `maxDepth` to `0`:

```json
{
  "id": 3,
  "method": "browsingContext.getTree",
  "params": {
    "root": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "maxDepth": 0
  }
}
```

The browser responds as follows:

```json
{
  "id": 3,
  "type": "success",
  "result": {
    "contexts": [
      {
        "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
        "children": null,
        "originalOpener": null,
        "url": "https://example.com/page1.html",
        "userContext": "default",
        "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
        "parent": null
      }
    ]
  }
}
```

### Identifying the opener of a context

Expanding on the same setup, consider that Tab 2 (`https://example.com/page2.html`) was opened from Tab 1 (`https://example.com/page1.html`) using `window.open()`. Send the following message to see how this relationship is conveyed in the response:

```json
{
  "id": 4,
  "method": "browsingContext.getTree",
  "params": {}
}
```

The browser responds with the full context tree. The `originalOpener` field identifies the context that opened Tab 2:

```json-nolint
{
  "id": 4,
  "type": "success",
  "result": {
    "contexts": [
      {
        "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
        "children": [
          {
            "context": "6442450945",
            "children": [],
            "originalOpener": null,
            "url": "https://example.com/frame.html",
            "userContext": "default",
            "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386"
          }
        ],
        "originalOpener": null, // Opened directly
        "url": "https://example.com/page1.html",
        "userContext": "default",
        "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
        "parent": null
      },
      {
        "context": "32ed30da-24ad-459d-8f0d-660526e92d96",
        "children": [],
        "originalOpener": "93ee5bd6-d256-4608-a002-9a8995cc0e5f", // Opened by Tab 1
        "url": "https://example.com/page2.html",
        "userContext": "default",
        "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
        "parent": null
      }
    ]
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/getTree)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/getTree)

## See also

- [`browsingContext.activate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-activate--96f0f0eb38.md) command
- [`browsingContext.close`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-close--d5344d2331.md) command
- [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md) command
- [`browsingContext.contextCreated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextCreat--9331f2212b.md) event
- [`browsingContext.contextDestroyed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextDestr--9603dc7a10.md) event
