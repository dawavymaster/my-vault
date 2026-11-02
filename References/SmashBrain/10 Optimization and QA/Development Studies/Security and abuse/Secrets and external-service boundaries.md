---
title: "Secrets and external-service boundaries"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Secrets and external-service boundaries

## SMASH production guidance

External integrations create a different trust boundary from ordinary combat remotes. Keep credentials out of replicated modules, client attributes, diagnostic payloads and downloadable artifacts. If a future service needs authentication, use the platform's supported secret mechanism and restrict the destination to the intended service. A key that can manage an entire account is excessive for a narrow reporting task.

Define exactly what leaves the game and why. An error report may need a policy version and operation identifier; it rarely needs an entire profile or raw user input. Validate outbound payloads and handle service failures without blocking combat or profile safety. Keep external analytics optional where the game can continue coherently without them.

A failure occurs when a debug log prints request headers or an error response containing sensitive details. Another is allowing a client to choose the destination URL, turning a legitimate server credential into a forwarding mechanism. The server should choose the endpoint and request shape from an approved configuration.

Review a proposed integration using redacted configuration and synthetic data. Confirm secrets never appear in client-visible state or logs, destination restrictions are deliberate, and rotation can be performed without changing gameplay logic. No credentials were read, created or transmitted in this research. Current secret-store availability and testing behavior should be checked when implementation is authorized.

Basis: Roblox provides server secret storage with destination restrictions. [Secrets stores](https://create.roblox.com/docs/cloud-services/secrets). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [A trust map for every consequential action](A%20trust%20map%20for%20every%20consequential%20action.md), [Retention boundaries for diagnostics and receipts](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Retention%20boundaries%20for%20diagnostics%20and%20receipts.md), [Third-party scripts and asset dependency review](Third-party%20scripts%20and%20asset%20dependency%20review.md), [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)
