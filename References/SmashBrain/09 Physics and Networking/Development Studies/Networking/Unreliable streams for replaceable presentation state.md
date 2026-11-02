---
title: "Unreliable streams for replaceable presentation state"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Unreliable streams for replaceable presentation state

## SMASH production guidance

Some messages describe the newest state rather than an event that must happen once. Aim samples, transient cosmetic orientation or a nonessential trail update may be candidates for an unreliable stream. The acceptance test is simple: losing one sample must not break authoritative state, and receiving an older sample after a newer one must be harmless.

Include a sequence or timestamp suitable for that stream and discard stale samples. Keep a bounded expiry so a lost stop message cannot leave a visual running forever. Important start, stop and confirmed-result transitions may still need a reliable control path or periodic authoritative snapshot. Do not put damage, inventory changes or the only cinematic cleanup command on an unreliable channel.

A failure is assuming frequent updates make delivery certain. A congested connection may lose many consecutive samples. Another is bundling a mandatory action acknowledgment into a cosmetic packet merely because it saves one remote call. Separate consequence classes before optimizing payload count.

Validate by intentionally dropping every other sample, dropping a long burst, reversing sample order and receiving a sample for a retired actor. Observe whether the presentation recovers without duplicate or permanent effects. Check the current documented payload restrictions during implementation rather than hardcoding a remembered limit into a design note. No existing SMASH remote transport was changed by this research.

Basis: UnreliableRemoteEvent does not guarantee delivery or ordering. [UnreliableRemoteEvent reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Sequence numbers and action identity](Sequence%20numbers%20and%20action%20identity.md), [Bandwidth budgets based on scene consequences](Bandwidth%20budgets%20based%20on%20scene%20consequences.md), [Late join snapshots and incremental updates](Late%20join%20snapshots%20and%20incremental%20updates.md), [Effect phases and primary shapes](../../../14%20Studio%20Production/Knowledge/Concepts/Effect%20phases%20and%20primary%20shapes.md)
