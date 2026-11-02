---
title: "10 Persistence cloud and cross-server services"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 10 Persistence cloud and cross-server services

Read for data stores, HTTP, secrets and cross-server messaging. A short save snippet may omit locking, uncertain completion, retries or quotas.

These are imported documentation fragments, not reviewed implementations. Write down idempotence, session ownership and durable acknowledgement rules; use isolated test keys and current service documentation only when implementation is authorized.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

## Context groups

65 unique files are reachable through 65 source occurrences in 10 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### cloud-services/cross-server-messaging.md

[Read the containing document](../../Documents/cloud-services/cross-server-messaging.md) before combining or changing these fragments.

- [Fence 1 — 19 lines](../Snippets/35/cross-server-messaging--35d80eddcd6551f12117.luau) · [all provenance](../Snippets/35/cross-server-messaging--35d80eddcd6551f12117.provenance.json) — Subscribe users to receive messages
- [Fence 2 — 15 lines](../Snippets/d8/cross-server-messaging--d897d12a469c910ef0e3.luau) · [all provenance](../Snippets/d8/cross-server-messaging--d897d12a469c910ef0e3.provenance.json) — Publish messages

### cloud-services/data-stores/index.md

[Read the containing document](../../Documents/cloud-services/data-stores/index.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/7f/index--7ff0b5faa4bccb743e4b.luau) · [all provenance](../Snippets/7f/index--7ff0b5faa4bccb743e4b.provenance.json) — Access data stores
- [Fence 2 — 10 lines](../Snippets/5f/index--5fdbf3ad8729133332e8.luau) · [all provenance](../Snippets/5f/index--5fdbf3ad8729133332e8.provenance.json) — Create data
- [Fence 3 — 15 lines](../Snippets/38/index--38f8dcce647624438049.luau) · [all provenance](../Snippets/38/index--38f8dcce647624438049.provenance.json) — Update data
- [Fence 4 — 10 lines](../Snippets/7d/index--7d6d2db602a431d3e8cd.luau) · [all provenance](../Snippets/7d/index--7d6d2db602a431d3e8cd.provenance.json) — Read data
- [Fence 5 — 10 lines](../Snippets/96/index--96b1254b4b65b2a142f3.luau) · [all provenance](../Snippets/96/index--96b1254b4b65b2a142f3.provenance.json) — Increment data
- [Fence 6 — 10 lines](../Snippets/4f/index--4f75a62bb171f34a6cf1.luau) · [all provenance](../Snippets/4f/index--4f75a62bb171f34a6cf1.provenance.json) — Remove data
- [Fence 7 — 14 lines](../Snippets/ab/index--ab676d807f68ea8e9982.luau) · [all provenance](../Snippets/ab/index--ab676d807f68ea8e9982.provenance.json) — Metadata
- [Fence 8 — 16 lines](../Snippets/42/index--428ead0e0ec330699705.luau) · [all provenance](../Snippets/42/index--428ead0e0ec330699705.provenance.json) — Metadata
- [Fence 9 — 23 lines](../Snippets/4a/index--4a670286ed8c2b330cfa.luau) · [all provenance](../Snippets/4a/index--4a670286ed8c2b330cfa.provenance.json) — Metadata
- [Fence 10 — 3 lines](../Snippets/16/index--16d93ae9181ececc10b9.luau) · [all provenance](../Snippets/16/index--16d93ae9181ececc10b9.provenance.json) — Ordered data stores
- [Fence 11 — 43 lines](../Snippets/7c/index--7ce7f5972b2a3c61b66c.luau) · [all provenance](../Snippets/7c/index--7ce7f5972b2a3c61b66c.provenance.json) — Ordered data stores
- [Fence 12 — 18 lines](../Snippets/65/index--656e314aaeb0e5ded975.luau) · [all provenance](../Snippets/65/index--656e314aaeb0e5ded975.provenance.json) — Read multiple entries

### cloud-services/data-stores/player-data-purchasing.md

[Read the containing document](../../Documents/cloud-services/data-stores/player-data-purchasing.md) before combining or changing these fragments.

- [Fence 1 — 19 lines](../Snippets/c7/player-data-purchasing--c7e4cf9a9f5ecd8f88a7.luau) · [all provenance](../Snippets/c7/player-data-purchasing--c7e4cf9a9f5ecd8f88a7.provenance.json) — Background
- [Fence 2 — 15 lines](../Snippets/0d/player-data-purchasing--0d236c451345181c339b.luau) · [all provenance](../Snippets/0d/player-data-purchasing--0d236c451345181c339b.provenance.json) — Save player data

### cloud-services/data-stores/versioning-listing-and-caching.md

[Read the containing document](../../Documents/cloud-services/data-stores/versioning-listing-and-caching.md) before combining or changing these fragments.

- [Fence 1 — 30 lines](../Snippets/1e/versioning-listing-and-caching--1e34f01780185baffb17.luau) · [all provenance](../Snippets/1e/versioning-listing-and-caching--1e34f01780185baffb17.provenance.json) — Versioning
- [Fence 2 — 5 lines](../Snippets/5b/versioning-listing-and-caching--5b07616989ee3910ccbb.luau) · [all provenance](../Snippets/5b/versioning-listing-and-caching--5b07616989ee3910ccbb.provenance.json) — Scopes
- [Fence 3 — 5 lines](../Snippets/04/versioning-listing-and-caching--04dc2e77388eca4c45e3.luau) · [all provenance](../Snippets/04/versioning-listing-and-caching--04dc2e77388eca4c45e3.provenance.json) — Scopes
- [Fence 4 — 6 lines](../Snippets/aa/versioning-listing-and-caching--aa0e2c78077e1914a4ad.luau) · [all provenance](../Snippets/aa/versioning-listing-and-caching--aa0e2c78077e1914a4ad.provenance.json) — AllScopes property
- [Fence 5 — 16 lines](../Snippets/72/versioning-listing-and-caching--72aaf37d3cbbf01c378c.luau) · [all provenance](../Snippets/72/versioning-listing-and-caching--72aaf37d3cbbf01c378c.provenance.json) — Disable caching

### cloud-services/http-service.md

[Read the containing document](../../Documents/cloud-services/http-service.md) before combining or changing these fragments.

- [Fence 1 — 31 lines](../Snippets/7f/http-service--7f14e9e93dd3d6a57d81.luau) · [all provenance](../Snippets/7f/http-service--7f14e9e93dd3d6a57d81.provenance.json) — Use with Open Cloud

### cloud-services/secrets.md

[Read the containing document](../../Documents/cloud-services/secrets.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/e4/secrets--e46267e639c39aeb4d1c.luau) · [all provenance](../Snippets/e4/secrets--e46267e639c39aeb4d1c.provenance.json) — Use secrets
- [Fence 2 — 1 lines](../Snippets/14/secrets--14aa188d1932bd53663a.luau) · [all provenance](../Snippets/14/secrets--14aa188d1932bd53663a.provenance.json) — Use secrets
- [Fence 3 — 9 lines](../Snippets/a6/secrets--a6a3c07945b5a8342cb2.luau) · [all provenance](../Snippets/a6/secrets--a6a3c07945b5a8342cb2.provenance.json) — Use secrets

### reference/engine/classes/GlobalDataStore.md

[Read the containing document](../../Documents/reference/engine/classes/GlobalDataStore.md) before combining or changing these fragments.

- [Fence 1 — 4 lines](../Snippets/02/globaldatastore--025cad51df81fdd2bd4f.luau) · [all provenance](../Snippets/02/globaldatastore--025cad51df81fdd2bd4f.provenance.json) — GlobalDataStore:BatchGetAsync

### tutorials/use-case-tutorials/data-storage/create-leaderboard.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/data-storage/create-leaderboard.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/19/create-leaderboard--196c7d4af25633e498a4.luau) · [all provenance](../Snippets/19/create-leaderboard--196c7d4af25633e498a4.provenance.json) — Create an ordered data store
- [Fence 2 — 13 lines](../Snippets/1a/create-leaderboard--1a125a7bdc01541d320f.luau) · [all provenance](../Snippets/1a/create-leaderboard--1a125a7bdc01541d320f.provenance.json) — Send player data to the leaderboard
- [Fence 3 — 5 lines](../Snippets/bd/create-leaderboard--bd83c143ed72e1542f67.luau) · [all provenance](../Snippets/bd/create-leaderboard--bd83c143ed72e1542f67.provenance.json) — Fetch the leaderboard scores
- [Fence 4 — 2 lines](../Snippets/ee/create-leaderboard--ee0306bb10c08e76cd64.luau) · [all provenance](../Snippets/ee/create-leaderboard--ee0306bb10c08e76cd64.provenance.json) — Fetch the leaderboard scores
- [Fence 5 — 33 lines](../Snippets/e4/create-leaderboard--e464f5b68550d0dc94f3.luau) · [all provenance](../Snippets/e4/create-leaderboard--e464f5b68550d0dc94f3.provenance.json) — Fetch the leaderboard scores
- [Fence 6 — 2 lines](../Snippets/b9/create-leaderboard--b937e5f2c82046b384a1.luau) · [all provenance](../Snippets/b9/create-leaderboard--b937e5f2c82046b384a1.provenance.json) — Fetch the leaderboard scores
- [Fence 7 — 5 lines](../Snippets/e6/create-leaderboard--e63549f2560fc83129f8.luau) · [all provenance](../Snippets/e6/create-leaderboard--e63549f2560fc83129f8.provenance.json) — Request leaderboard data from the server
- [Fence 8 — 2 lines](../Snippets/d6/create-leaderboard--d6b51955d80cefbf7f66.luau) · [all provenance](../Snippets/d6/create-leaderboard--d6b51955d80cefbf7f66.provenance.json) — Request leaderboard data from the server
- [Fence 9 — 4 lines](../Snippets/9a/create-leaderboard--9a289bee2e7b8bcfda41.luau) · [all provenance](../Snippets/9a/create-leaderboard--9a289bee2e7b8bcfda41.provenance.json) — Request leaderboard data from the server
- [Fence 10 — 3 lines](../Snippets/4f/create-leaderboard--4f0c5af97536d41909b6.luau) · [all provenance](../Snippets/4f/create-leaderboard--4f0c5af97536d41909b6.provenance.json) — Display data in the custom leaderboard UI
- [Fence 11 — 5 lines](../Snippets/13/create-leaderboard--138830f95fb1c0eb52ae.luau) · [all provenance](../Snippets/13/create-leaderboard--138830f95fb1c0eb52ae.provenance.json) — Display data in the custom leaderboard UI
- [Fence 12 — 8 lines](../Snippets/a3/create-leaderboard--a3c3a5b57da5315f642f.luau) · [all provenance](../Snippets/a3/create-leaderboard--a3c3a5b57da5315f642f.provenance.json) — Display data in the custom leaderboard UI
- [Fence 13 — 17 lines](../Snippets/af/create-leaderboard--af52059c6d6ba4fde120.luau) · [all provenance](../Snippets/af/create-leaderboard--af52059c6d6ba4fde120.provenance.json) — Display data in the custom leaderboard UI
- [Fence 14 — 12 lines](../Snippets/5d/create-leaderboard--5dc1cc112daed5787392.luau) · [all provenance](../Snippets/5d/create-leaderboard--5dc1cc112daed5787392.provenance.json) — Display data in the custom leaderboard UI
- [Fence 15 — 141 lines](../Snippets/96/create-leaderboard--967439ec8c9573303240.luau) · [all provenance](../Snippets/96/create-leaderboard--967439ec8c9573303240.provenance.json) — GoldManager
- [Fence 16 — 56 lines](../Snippets/93/create-leaderboard--93260c1d9726031aa113.luau) · [all provenance](../Snippets/93/create-leaderboard--93260c1d9726031aa113.provenance.json) — LeaderboardManager
- [Fence 17 — 15 lines](../Snippets/07/create-leaderboard--073485f7162319396522.luau) · [all provenance](../Snippets/07/create-leaderboard--073485f7162319396522.provenance.json) — LeaderboardRemoteHandler
- [Fence 18 — 63 lines](../Snippets/df/create-leaderboard--dfaac9def7bd0022a5a2.luau) · [all provenance](../Snippets/df/create-leaderboard--dfaac9def7bd0022a5a2.provenance.json) — LeaderboardGuiScript

### tutorials/use-case-tutorials/data-storage/save-player-data.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/data-storage/save-player-data.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/bd/save-player-data--bd161b1c67fc6593ff17.luau) · [all provenance](../Snippets/bd/save-player-data--bd161b1c67fc6593ff17.provenance.json) — Create a standard data store
- [Fence 2 — 8 lines](../Snippets/3b/save-player-data--3b62b960f82e5b25f75b.luau) · [all provenance](../Snippets/3b/save-player-data--3b62b960f82e5b25f75b.provenance.json) — Save and load player data
- [Fence 3 — 11 lines](../Snippets/93/save-player-data--936277480be11df453de.luau) · [all provenance](../Snippets/93/save-player-data--936277480be11df453de.provenance.json) — Save and load player data
- [Fence 4 — 22 lines](../Snippets/a1/save-player-data--a12da7e92fc5fad32a92.luau) · [all provenance](../Snippets/a1/save-player-data--a12da7e92fc5fad32a92.provenance.json) — Save and load player data
- [Fence 5 — 8 lines](../Snippets/0a/save-player-data--0a3db69d394094479db6.luau) · [all provenance](../Snippets/0a/save-player-data--0a3db69d394094479db6.provenance.json) — Save and load player data
- [Fence 6 — 3 lines](../Snippets/77/save-player-data--772ca35a432811171f01.luau) · [all provenance](../Snippets/77/save-player-data--772ca35a432811171f01.provenance.json) — Automatically save player data
- [Fence 7 — 11 lines](../Snippets/80/save-player-data--800739a9214e20c751c4.luau) · [all provenance](../Snippets/80/save-player-data--800739a9214e20c751c4.provenance.json) — Automatically save player data
- [Fence 8 — 3 lines](../Snippets/89/save-player-data--8943c4d82a4c42e00b39.luau) · [all provenance](../Snippets/89/save-player-data--8943c4d82a4c42e00b39.provenance.json) — Save and load player position
- [Fence 9 — 8 lines](../Snippets/e5/save-player-data--e59ee69a7486ded7fecc.luau) · [all provenance](../Snippets/e5/save-player-data--e59ee69a7486ded7fecc.provenance.json) — Save and load player position
- [Fence 10 — 12 lines](../Snippets/e6/save-player-data--e6877f2cfedf55e53c2a.luau) · [all provenance](../Snippets/e6/save-player-data--e6877f2cfedf55e53c2a.provenance.json) — Save and load player position
- [Fence 11 — 16 lines](../Snippets/95/save-player-data--95e2fe03c00f887ffb19.luau) · [all provenance](../Snippets/95/save-player-data--95e2fe03c00f887ffb19.provenance.json) — Save and load player position
- [Fence 12 — 15 lines](../Snippets/57/save-player-data--573ae826af3164faacf7.luau) · [all provenance](../Snippets/57/save-player-data--573ae826af3164faacf7.provenance.json) — Save and load player position
- [Fence 13 — 125 lines](../Snippets/b4/save-player-data--b4ce47abff383d1864d9.luau) · [all provenance](../Snippets/b4/save-player-data--b4ce47abff383d1864d9.provenance.json) — GoldManager
- [Fence 14 — 53 lines](../Snippets/3a/save-player-data--3a5978da45a8a8932e09.luau) · [all provenance](../Snippets/3a/save-player-data--3a5978da45a8a8932e09.provenance.json) — PositionManager

### tutorials/use-case-tutorials/scripting/intermediate-scripting/save-data.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/scripting/intermediate-scripting/save-data.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/38/save-data--38c9b353e58109bb23c2.luau) · [all provenance](../Snippets/38/save-data--38c9b353e58109bb23c2.provenance.json) — Create a data store
- [Fence 2 — 4 lines](../Snippets/88/save-data--88ad4497d1cc9f3ce4d7.luau) · [all provenance](../Snippets/88/save-data--88ad4497d1cc9f3ce4d7.provenance.json) — Create a data store
- [Fence 3 — 8 lines](../Snippets/ac/save-data--acf8f31aace64a0a1770.luau) · [all provenance](../Snippets/ac/save-data--acf8f31aace64a0a1770.provenance.json) — Promo Examples
- [Fence 4 — 16 lines](../Snippets/22/save-data--22251c7dd2cbb1231c6b.luau) · [all provenance](../Snippets/22/save-data--22251c7dd2cbb1231c6b.provenance.json) — Promo Examples
- [Fence 5 — 23 lines](../Snippets/61/save-data--61579fed1004d123b0e7.luau) · [all provenance](../Snippets/61/save-data--61579fed1004d123b0e7.provenance.json) — Read data
- [Fence 6 — 47 lines](../Snippets/ce/save-data--ceeff2ab712219ceb3f1.luau) · [all provenance](../Snippets/ce/save-data--ceeff2ab712219ceb3f1.provenance.json) — Read and save automatically
- [Fence 7 — 43 lines](../Snippets/c9/save-data--c938d602ec489b97d337.luau) · [all provenance](../Snippets/c9/save-data--c938d602ec489b97d337.provenance.json) — Read and save character position

## Related responsibilities

[All subjects](../README.md) · [Networking authority and security](09%20Networking%20authority%20and%20security.md) · [Monetization analytics and production operations](16%20Monetization%20analytics%20and%20production%20operations.md)

