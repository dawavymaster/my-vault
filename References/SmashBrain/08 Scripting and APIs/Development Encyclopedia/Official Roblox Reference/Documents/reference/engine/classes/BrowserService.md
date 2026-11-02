---
title: BrowserService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BrowserService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BrowserService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BrowserService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BrowserService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Bridges the Roblox client to its native web browser or WebView.


This service is reserved for Roblox's own code and isn't accessible from
experience scripts.

`BrowserService` bridges the Roblox client to its native web browser or
embedded WebView. It opens browser windows and native overlays, runs
JavaScript inside the resulting WebView, and relays messages to and from the
web-side hybrid bridge (`window.Roblox.Hybrid`).

`OpenBrowserWindow` opens a URL only if it is allowlisted (a Roblox site, a
`youtube.com/watch` page, or a `stripe.com` or `vnggames.com` subdomain);
otherwise the request is rejected. `OpenNativeOverlay` opens a native overlay
for Roblox URLs only. `SendCommand` forwards a JSON command to the WebView,
`ExecuteJavaScript` evaluates a script inside it, and `CloseBrowserWindow`
closes it. `OpenWeChatAuthWindow` launches the Tencent (WeChat) authentication
flow, while `ReturnToJavaScript` and `EmitHybridEvent` invoke callbacks and
dispatch events on the web-side hybrid bridge. Signals such as
`BrowserWindowClosed`, `BrowserWindowWillNavigate`, `JavaScriptCallback`, and
`AuthCookieCopiedToEngine` report WebView activity back to the client.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
