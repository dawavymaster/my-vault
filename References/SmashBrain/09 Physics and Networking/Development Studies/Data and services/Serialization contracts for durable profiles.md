---
title: "Serialization contracts for durable profiles"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Serialization contracts for durable profiles

## SMASH production guidance

A runtime profile may contain helper objects, caches or references that do not belong in durable storage. Create a deliberate serialization boundary that emits only supported, bounded data with explicit schema and units. Keep actor Instances, functions, connection objects and transient leases out unless a field is intentionally represented as serializable metadata.

Validate numbers for finiteness and domain meaning, strings for expected encoding and length, and collections for size and nesting. A valid serialization format does not imply valid game data: a negative Credit balance or unknown equipped skin still needs policy validation. Preserve retired owned identifiers even when the current catalogue cannot render them, using a safe presentation fallback.

A failure occurs when a new feature stores a dictionary with a shape that the old reader interprets as an array, silently discarding entries. Another is truncating a large receipt history without understanding deduplication requirements. Define bounded history and archival rules as part of the schema, not as an emergency response to write errors.

Round-trip representative profiles through the serializer and parser in an isolated harness. Compare semantic equality, including empty collections, optional fields and non-ASCII names where such text is allowed. Inject unsupported values and verify refusal before a cloud request. Record the exact schema version in any diagnostic export so future readers know which contract produced it.

Basis: Data-store strings must be valid UTF-8. [GlobalDataStore reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Schema migrations that preserve old ownership](Schema%20migrations%20that%20preserve%20old%20ownership.md), [Profile lifecycle from loading to released ownership](Profile%20lifecycle%20from%20loading%20to%20released%20ownership.md), [Retention boundaries for diagnostics and receipts](Retention%20boundaries%20for%20diagnostics%20and%20receipts.md), [Data and persistence](../../SMASH%20Production/Data%20and%20persistence.md)
