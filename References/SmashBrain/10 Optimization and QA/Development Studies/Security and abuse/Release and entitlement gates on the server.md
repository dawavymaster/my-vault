---
title: "Release and entitlement gates on the server"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Release and entitlement gates on the server

## SMASH production guidance

A hero hidden from the menu may still be requested by identifier. Enforce public release, staff exceptions, ownership and current mode eligibility on the server at the point of selection and again where a consequential action depends on them. Keep display filtering and authorization as separate consumers of one reviewed policy.

SMASH has distinct concepts that must not collapse: public player roster, staff access, owned skins and bot-only appearances. A rare bot exception does not grant public access to that hero. A retired owned skin may remain valid for its owner without appearing in the shop. Use stable account identifiers for staff policy and avoid trusting display names or client attributes.

A failure occurs when an equip endpoint validates skin ownership but not whether the skin belongs to the selected hero. Another is a cached permission surviving a session or policy change longer than intended. Define when permissions are refreshed and what happens to an already active character if access is revoked; do not improvise that behavior in a generic validator.

Validate ordinary users, each approved staff case, bots, unknown identities, unreleased heroes and mismatched skins. Exercise the direct server entry points rather than only clicking the legitimate UI. Current owner preferences override historical lists, so the audit must compare the latest release note and current policy source before implementation.

Basis: Context and permission checks belong on the server. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Pure policy functions for roster and reward rules](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Pure%20policy%20functions%20for%20roster%20and%20reward%20rules.md), [Admin commands with narrow capabilities](Admin%20commands%20with%20narrow%20capabilities.md), [A trust map for every consequential action](A%20trust%20map%20for%20every%20consequential%20action.md), [Public release](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md)
