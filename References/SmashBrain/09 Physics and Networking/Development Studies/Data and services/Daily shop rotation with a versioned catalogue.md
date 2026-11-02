---
title: "Daily shop rotation with a versioned catalogue"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Daily shop rotation with a versioned catalogue

## SMASH production guidance

A revolving shop needs agreement on what is offered and what price was valid when a purchase was accepted. Define a server-owned rotation identifier, catalogue version, item identifiers and effective interval. Clients display that public view, while purchases name the intended offer and are revalidated against the authoritative rotation.

Separate owned items from currently purchasable items. A retired skin can remain equipped and owned even after it leaves the rotation. Keep the owner's approved three-skin plus Character Pack structure and existing prices as project requirements to verify against current source, not as values to silently rebalance during engineering work.

A failure occurs when the UI still shows yesterday's offer at rollover and the server interprets the same slot index as today's different skin. Use stable offer identity and return a clear stale-offer result. Another is generating a new random rotation independently on every server without a shared version or deterministic policy, leaving players with inconsistent shops.

Validate two server instances around a rollover, stale UI purchase attempts, missing catalogue entries and a rotation with no eligible skins. Confirm the committed purchase names the exact item and price it accepted. If cached rotation data is unavailable, prefer a coherent known state or explicit unavailability over inventing an offer that other services cannot recognize.

Basis: Cross-server messages can announce a configuration revision. [Cross-server messaging](https://create.roblox.com/docs/cloud-services/cross-server-messaging). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Daily and weekly rollover without double claims](Daily%20and%20weekly%20rollover%20without%20double%20claims.md), [Cross-server messages as refresh hints](Cross-server%20messages%20as%20refresh%20hints.md), [Idempotent transactions under ambiguous retries](Idempotent%20transactions%20under%20ambiguous%20retries.md), [Daily shop and character packs](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)
