---
title: MDN — Origin-Agent-Cluster header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin-Agent-Cluster
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 25b5352471954f24c8a7b39a7ccf05fb2b1ae1c4efe18caaf7482d51ebf18e72
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 579
---

# MDN — Origin-Agent-Cluster header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Site](../glossary/Glossary-Site--1851054942.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [Window: originAgentCluster property](../web-api/Web-API-Window-originAgentCluster--9d156df1c3.md) · [Window: postMessage() method](../web-api/Web-API-Window-postMessage--9e3b12bb0e.md) · [JavaScript execution model](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin-Agent-Cluster) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/origin-agent-cluster/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/origin-agent-cluster/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Origin-Agent-Cluster`

## Reference text

The HTTP **`Origin-Agent-Cluster`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used to request that the associated [Document](../web-api/Web-API-Document--50ea3a2869.md) should be placed in an origin-keyed [agent cluster](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md).
This means that operating system resources (for example, the operating system process) used to evaluate the document should be shared only with other documents from the same [origin](../glossary/Glossary-Origin--63ebd9f4a6.md).

The effect of this is that a resource-intensive document will be less likely to degrade the performance of documents from other origins.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Origin-Agent-Cluster: <boolean>
```

### Directives

- `<boolean>`
  - : `?1` indicates that the associated [Document](../web-api/Web-API-Document--50ea3a2869.md) should be placed in an origin-keyed agent cluster.
    Values other than `?1` are ignored (e.g., the `?0` structured field for false).

## Description

Modern web browsers have a multiprocess architecture in which pages from different origins can run in different operating system processes. This is important for performance, because it means that a resource-intensive page will not have as much of an impact on other pages that the user has open.

However, browsers can't as a general rule run [same-site](../glossary/Glossary-Site--1851054942.md), [cross-origin](../glossary/Glossary-Origin--63ebd9f4a6.md) pages in different processes, because of certain DOM APIs that depend on same-site, cross-origin communication. For example, by default, pages from the following two origins will share the same operating system resources:

```plain
https://apples.example.org
https://oranges.example.org
```

By setting the `Origin-Agent-Cluster` header, a page can request that the browser allocate dedicated resources to this origin that are not shared with any other origins.

The browser is not required to honor the request. If it does, the [Window.originAgentCluster](../web-api/Web-API-Window-originAgentCluster--9d156df1c3.md) property returns `true`, and the window is not able to do the following things, which all depend on same-site, cross-origin communication:

- Use [Document.domain](https://developer.mozilla.org/en-US/docs/Web/API/Document/domain).
- Send [`WebAssembly.Module`](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) objects to other same-site cross-origin pages using [postMessage()](../web-api/Web-API-Window-postMessage--9e3b12bb0e.md).
- Send [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) or [`WebAssembly.Memory`](../webassembly/WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) objects to other same-site cross-origin pages.

Origin-keyed agent clusters should not be viewed as a security feature: browsers may ignore the request for various reasons, or choose to implement it in a way that does not provide memory protection (for example, using separate threads instead of separate processes). Instead, this feature is a hint that the user experience would be improved if this origin were allocated dedicated resources.

For example, suppose your site includes a page from one origin that embeds a same-site, cross-origin iframe which runs a resource-intensive game. By setting `Origin-Agent-Cluster` on the document in the iframe, you can prevent the game from affecting the performance of the main page.

The browser will ensure that all pages from a given origin are either origin-keyed or they are not. This means that:

- If the first page from an origin does not set the header, then no other pages from that origin will be origin-keyed, even if those other pages do set the header.
- If the first page from an origin sets the header and is made origin-keyed, then all other pages from that origin will be origin-keyed whether they ask for it or not.

To avoid this kind of unpredictable situation, you should set this header for all pages from a given origin, or none of them.

## Examples

```http
Origin-Agent-Cluster: ?1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin-Agent-Cluster)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin-Agent-Cluster)

## See also

- [Window.originAgentCluster](../web-api/Web-API-Window-originAgentCluster--9d156df1c3.md)
- [Agent clusters and memory sharing](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md) in _JavaScript execution model_
- [Requesting performance isolation with the Origin-Agent-Cluster header](https://web.dev/articles/origin-agent-cluster) on web.dev
