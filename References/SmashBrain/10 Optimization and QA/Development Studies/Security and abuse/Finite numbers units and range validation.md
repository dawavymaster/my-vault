---
title: "Finite numbers units and range validation"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Finite numbers units and range validation

## SMASH production guidance

A value being a number does not make it safe arithmetic input. Validate finiteness before range checks, then enforce the domain: nonnegative quantity, permitted integer count, bounded direction components or an allowed time interval. Make units explicit so a duration cannot be interpreted as both seconds and frames in different layers.

Aim vectors need a meaningful magnitude and a clear normalization policy. A zero vector can make direction calculations undefined; an enormous finite vector can distort range or cost. Client-supplied positions and timestamps should remain claims checked against server context, not be accepted because each coordinate fits a broad numeric range.

A failure occurs when NaN slips through comparisons that were intended to reject values below or above bounds. Another is truncating a fractional purchase quantity after checking balance with the untruncated value, producing inconsistent debit and grant calculations. Normalize only after validation and use the same canonical value throughout the transaction.

Proposed tests include positive and negative infinity, NaN, zero-length vectors, extreme finite magnitudes, fractions where integers are required, and values just inside and outside the allowed domain. Check both direct inputs and derived results before they affect damage, movement or Credits. This note does not prescribe new gameplay ranges; bounds must come from the current approved move and economy definitions.

Basis: Numeric validation must reject non-finite values. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Structural validation before expensive work](Structural%20validation%20before%20expensive%20work.md), [Economy validation from catalogue to committed grant](Economy%20validation%20from%20catalogue%20to%20committed%20grant.md), [Hit plausibility beyond a claimed target](Hit%20plausibility%20beyond%20a%20claimed%20target.md), [INDEX](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)
