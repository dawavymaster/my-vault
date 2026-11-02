---
title: 'MDN — Window: originAgentCluster property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/originAgentCluster
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 190e4b149a1a0f9f17a44888c2e84053d81ac1ca2dfe19fc59c789a6a3e2ff22
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — Window: originAgentCluster property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](Web-API-Window--0813be973f.md) · [Window: postMessage() method](Web-API-Window-postMessage--9e3b12bb0e.md) · [Origin-Agent-Cluster header](../web-http/Web-HTTP-Reference-Headers-Origin-Agent-Cluster--e8a491f9a2.md) · [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) · [WebAssembly.Memory](../webassembly/WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) · [WebAssembly.Module](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/originAgentCluster) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/originagentcluster/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/originagentcluster/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Window.originAgentCluster`

## Reference text

The **`originAgentCluster`** read-only property of the [Window](Web-API-Window--0813be973f.md) interface returns `true` if this window belongs to an _origin-keyed [agent cluster](https://tc39.es/ecma262/#sec-agent-clusters)_: this means that the operating system has provided dedicated resources (for example an operating system process) to this window's origin that are not shared with windows from other origins.

Otherwise this property returns `false`.

Windows that are part of an origin-keyed agent cluster are subjects to some additional restrictions, compared with windows that are not. In particular, they cannot:

- Set [Document.domain](https://developer.mozilla.org/en-US/docs/Web/API/Document/domain), which is a legacy feature that normally allows same-site cross-origin pages to synchronously access each other's DOM.
- Send [`WebAssembly.Module`](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) objects to other same-site cross-origin pages via [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md).
- Send [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) or [`WebAssembly.Memory`](../webassembly/WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) objects to other same-site cross-origin pages.

To request that the browser assign this window to an origin-keyed agent cluster, the server must send the [Origin-Agent-Cluster](../web-http/Web-HTTP-Reference-Headers-Origin-Agent-Cluster--e8a491f9a2.md) response header.

Note that the origin-keyed agent cluster feature is only supported in [secure contexts](https://developer.mozilla.org/en-US/docs/Glossary/Secure%20Context). If a site is not a secure context, the `window.originAgentCluster` will always return `false`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/originAgentCluster)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/originAgentCluster)

## See also

- [Origin-Agent-Cluster](../web-http/Web-HTTP-Reference-Headers-Origin-Agent-Cluster--e8a491f9a2.md) HTTP response header
- [Requesting performance isolation with the Origin-Agent-Cluster header](https://web.dev/articles/origin-agent-cluster)
