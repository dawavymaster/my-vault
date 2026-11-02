---
title: RTBF and creators — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/publishing/RTBF-and-creators.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/publishing/RTBF-and-creators.md
license: CC-BY-4.0 prose; MIT code samples
---

# RTBF and creators

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/publishing/RTBF-and-creators.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

<AlertTitle>What is RTBF?</AlertTitle>
RTBF stands for the **right to be forgotten**, a principle in global privacy law that gives individuals the right to request the deletion of their personal data when it is no longer necessary. Honoring RTBF requests is a legal obligation for data controllers and is critical to maintaining user trust and regulatory compliance.



Global privacy regulations create rules for "controllers" of data, a term that means individuals or organizations that determine why and how data is processed. Privacy rules typically define "personal data" or Personally identifiable information (PII) broadly. It encompasses any information that relates to an identified or identifiable living individual. If a piece of data can be traced back to an individual user, it may be personal data subject to privacy regulations.

A fundamental principle across global frameworks is that controllers should not retain personal data indefinitely. Similarly, users can request the deletion of data that is no longer necessary. If a user requests that Roblox permanently delete their Roblox account, Roblox notifies creators so they can delete information that is no longer needed. The primary rule governing deletion is that personal data must be permanently erased after there is no longer a valid legal or business basis for processing it.

## RTBF notifications and automation

When an RTBF request affects one or more of your games, Roblox helps you identify and process the request in the following ways:

- **Roblox messages** — Roblox sends an automated message each day to your inbox that lists the RTBF requests requiring action and the affected games.
- **Automated data store deletion** — If you configure RTBF deletion templates for a game, Roblox uses them to automatically delete matching keys and data stores when it processes a request. For setup instructions, see [Data store right to be forgotten (RTBF)](../../cloud-services/data-stores/right-to-be-forgotten.md).
- **Creator webhooks** — If you configure a webhook with the **Right to Erasure Request** trigger, Roblox automatically invokes it for affected games. You can use the request payload in your own automation to delete personal data. For setup instructions and a sample workflow, see [Automate right to erasure using webhooks](../../cloud/webhooks/automate-right-to-erasure.md).

For automation, first use automated data store deletion for supported data. Use a creator webhook for more complex cases, such as custom deletion logic, data store schemas that RTBF deletion templates don't support, or personal data stored outside of data stores.



Roblox always sends the daily RTBF message for affected games, regardless of whether you configure automated data store deletion or a creator webhook. You remain responsible for permanently deleting all personal data covered by an RTBF request. Review the daily message and verify that data outside configured templates or custom automation is also deleted.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
