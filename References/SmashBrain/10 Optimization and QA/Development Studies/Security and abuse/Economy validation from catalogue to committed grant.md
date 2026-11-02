---
title: "Economy validation from catalogue to committed grant"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Economy validation from catalogue to committed grant

## SMASH production guidance

The server must derive price, grant and eligibility from its own catalogue. A client purchase request should name an offer and operation identity, not provide a trusted price or resulting balance. Validate the current profile state, offer version, ownership policy and sufficient funds before a coherent debit-and-grant mutation.

SMASH's Credit packs and skin purchases have different outcomes. Buying a skin grants a specific entitlement; opening a pack consumes inventory and records a server-selected result. A reveal animation or client-reported rarity cannot decide the reward. Preserve approved pack weights and prices unless a later request explicitly changes them.

A failure occurs when a negative or fractional quantity changes the balance in the wrong direction, or when the same request races through two handlers before either marks it processed. Another is validating an offer by array position, allowing a stale UI request to purchase a different item after rotation. Stable identifiers and idempotent settlement address these distinct risks.

Validate insufficient funds, already-owned items, stale rotation, duplicate operation IDs, unsupported quantities and unavailable profiles. Confirm rejected requests leave every related field unchanged. Inspect transaction history and displayed balance after simulated response loss. Security should protect a coherent economic operation, not merely add scattered checks around an otherwise non-atomic sequence.

Basis: Economic inputs require value and permission validation. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Idempotent transactions under ambiguous retries](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Idempotent%20transactions%20under%20ambiguous%20retries.md), [Finite numbers units and range validation](Finite%20numbers%20units%20and%20range%20validation.md), [Daily shop rotation with a versioned catalogue](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Daily%20shop%20rotation%20with%20a%20versioned%20catalogue.md), [Economy shop and skins](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Economy%20shop%20and%20skins.md)
