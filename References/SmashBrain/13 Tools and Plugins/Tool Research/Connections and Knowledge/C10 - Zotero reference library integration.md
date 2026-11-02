---
title: "Zotero reference library integration"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# Zotero reference library integration

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Reference manager and documented API. **Readiness:** Official API reviewed; no installation or account connection checked. **Cost basis:** Desktop and storage terms require selection; no purchase made. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Verified scope

Zotero documents a version3 API, including separate guidance for local access, item metadata, file uploads, syncing and OAuth. This establishes a supported integration surface, not the presence of a Zotero library on this machine. [Zotero developer documentation](https://www.zotero.org/support/dev/web_api/v3/)

## Where it could fit

The growing research collection could benefit from a dedicated bibliographic layer when author, publication, edition, access date and duplicate management become difficult to maintain. That is a different problem from retrieving a Roblox class reference or reviewing a fight clip. Keep the primary production decisions in SmashBrain and use a reference manager only if it reduces citation errors.

Proposed initial dataset: twenty public technical papers or creator production articles with distinct canonical identities. Include two duplicate URLs and one revised edition to test merging behavior. Preserve the original source and the specific version studied. A new reference item should link to the actual production study rather than spawning several redundant summary notes.

## Acceptance contract

The integration should export stable citation metadata and a link that can be reopened. It should preserve a correction without silently overwriting a hand-authored analysis. Test how renamed titles, missing authors and revised publications are handled. For videos, retain creator, canonical video URL, duration and the reviewed time ranges in the study record; do not pretend a bibliographic entry means the footage was watched.

No full vault upload is needed for this pilot. Import metadata selectively and respect the source's retention terms. If the manager adds another manual inbox without improving traceability, the existing source-ledger JSON and Markdown links are preferable.

## Decision

Conditional rather than immediate. The current repository already has source manifests, local links and retrieval tooling, so adding Zotero is justified only by a demonstrated citation-management gap. No unofficial Zotero MCP is endorsed by this note. Any wrapper would require its own publisher, version, scope and read-only acceptance check; the existence of the official API does not certify third-party connectors.

Related tools: [Firecrawl structured research intake](C02%20-%20Firecrawl%20structured%20research%20intake.md)
