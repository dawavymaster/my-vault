---
title: "Persistence fault witness guide"
date: 2026-10-25
tags: [smashbrain, engineering, synthetic-evidence, persistence]
review_state: executed-offline-python
---

# Persistence fault witness guide

This original standard-library artifact explores a finite set of persistence failures without service access. It makes no Roblox requests, uses no credentials, changes no player data, and installs nothing. It is a fake single-key compare-and-set cell, a one-item temporary queue model and a conservative local recovery planner. These are tools for reasoning and falsifying unsafe designs, not production replacements for the game's existing persistence framework.

The [implementation](persistence_fault_witness.py) and [tests](test_persistence_fault_witness.py) are original. The [diagnostic receipt](../Records/session007-diagnostic.json), [test output](../Records/session007-test-output.txt) and [witness data](../Records/session007-witness.json) identify exactly what ran.

```text
python -B -m unittest test_persistence_fault_witness -v
python -B persistence_fault_witness.py
```

Twenty-five test methods cover seven transform cases, five ambiguous-write cases, five queue cases and eight recovery cases. Two transform methods each enumerate the twenty order-preserving schedules of A/B read, transform and commit. The schedules are cases inside those methods, not forty extra tests. A deliberately defective external-notice control shows why a correct final value does not prove callback-side effects occurred once.

The unknown-write fixture makes failure-before-commit and failure-after-commit return identical error responses. Verification distinguishes fresh evidence, cached evidence and a failed read. The queue fixture demonstrates crash-after-work redelivery, acknowledgement-before-work loss, temporary expiry and obsolete claim identifiers. No actual queue implementation, receipt callback or cache was exercised.

The recovery planner changes only explicitly selected top-level fixture fields. It requires externally supplied application field-mutation lineage for a correction, rejects unknown or changed lineage even when current values equal bad values, and guards the current record by a strict JSON fingerprint. It distinguishes absence from null and boolean values from numeric values. This per-field lineage is an assumption supplied by a synthetic application journal; Roblox does not automatically provide it. A local fingerprint does not substitute for an atomic production write boundary. The apply helper consumes its internally generated trusted plan; it is not a validator for arbitrary untrusted recovery documents. Its strict JSON fixture format is a limited local subset, not a Roblox serializer.

The tests do not prove arbitrary concurrency safety, distributed consensus, receipt fulfilment, shutdown saving, service quotas or performance. Twenty schedules cover only two modeled writers with three phases each. The temporary queue has one item and explicit synthetic time. Recovery fixtures are small and have known incident inputs. Current session locking, schema compatibility and any real framework must be inspected separately before a future implementation change.

Related: [EP49 Retried transforms must not perform irreversible side effects](../EP49%20Retried%20transforms%20must%20not%20perform%20irreversible%20side%20effects.md), [EP50 An errored save is an unknown outcome not an empty profile](../EP50%20An%20errored%20save%20is%20an%20unknown%20outcome%20not%20an%20empty%20profile.md), [EP51 Queue visibility is not durable completion](../EP51%20Queue%20visibility%20is%20not%20durable%20completion.md), [EP53 Selective recovery needs lineage beyond equal field values](../EP53%20Selective%20recovery%20needs%20lineage%20beyond%20equal%20field%20values.md), [INDEX](../INDEX.md)
