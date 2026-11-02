---
title: "09 Networking authority and security"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 09 Networking authority and security

Read for trust boundaries, networking-related ownership and capability concepts. Client requests are not trusted outcomes; privileged members are not callable simply because an example exists.

These are imported documentation fragments, not reviewed implementations. Validate identity, shape, bounds and rate at the authority boundary; compare the parent security guide and current live implementation before adopting anything.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

Literal fences are only part of the available networking evidence. Also read [remote events and callbacks](../../Documents/scripting/events/remote.md) and [the scripting and security guide index](../../Indexes/scripting.md); a guide can carry relevant contracts without an eligible Lua fence.

## Context groups

6 unique files are reachable through 6 source occurrences in 3 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### physics/network-ownership.md

[Read the containing document](../../Documents/physics/network-ownership.md) before combining or changing these fragments.

- [Fence 1 — 19 lines](../Snippets/5b/network-ownership--5b39723091f3a7d4232f.luau) · [all provenance](../Snippets/5b/network-ownership--5b39723091f3a7d4232f.provenance.json) — Setting ownership

### reference/engine/datatypes/SecurityCapabilities.md

[Read the containing document](../../Documents/reference/engine/datatypes/SecurityCapabilities.md) before combining or changing these fragments.

- [Fence 1 — 6 lines](../Snippets/c4/securitycapabilities--c4ca808de8e70b51ffc0.luau) · [all provenance](../Snippets/c4/securitycapabilities--c4ca808de8e70b51ffc0.provenance.json) — SecurityCapabilities.new

### scripting/security/client-server-boundary.md

[Read the containing document](../../Documents/scripting/security/client-server-boundary.md) before combining or changing these fragments.

- [Fence 3 — 4 lines](../Snippets/55/client-server-boundary--558b1424d2b3cece24e8.luau) · [all provenance](../Snippets/55/client-server-boundary--558b1424d2b3cece24e8.provenance.json) — Value validation
- [Fence 4 — 23 lines](../Snippets/8e/client-server-boundary--8ee1c6ef40c13bad8b18.luau) · [all provenance](../Snippets/8e/client-server-boundary--8ee1c6ef40c13bad8b18.provenance.json) — The danger of NaN
- [Fence 5 — 62 lines](../Snippets/a3/client-server-boundary--a3c2558caaf5e11b72ec.luau) · [all provenance](../Snippets/a3/client-server-boundary--a3c2558caaf5e11b72ec.provenance.json) — Token bucket example
- [Fence 6 — 26 lines](../Snippets/39/client-server-boundary--390e827ead104fda5257.luau) · [all provenance](../Snippets/39/client-server-boundary--390e827ead104fda5257.provenance.json) — Token bucket example

## Related responsibilities

[All subjects](../README.md) · [Persistence cloud and cross-server services](10%20Persistence%20cloud%20and%20cross-server%20services.md) · [Physics movement and spatial contact](11%20Physics%20movement%20and%20spatial%20contact.md) · [Players teams chat and travel](12%20Players%20teams%20chat%20and%20travel.md)

