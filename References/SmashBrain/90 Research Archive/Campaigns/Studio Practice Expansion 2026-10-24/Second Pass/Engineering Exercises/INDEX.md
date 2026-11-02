---
title: "Engineering Exercises - Second Pass"
date: 2026-10-24
tags: ["smash", "engineering", "index", "studio-practice"]
status: research-index
implementation_tested: false
---

# Engineering Exercises - Second Pass

This pass adds **18 applied studies and 13,501 prose words**, excluding code blocks and link destinations. They address specific production failures beyond the first engineering pass. Sources are summarized narrowly; the scenarios, decisions, adversarial fixtures, acceptance criteria, and Claude task prompts are original proposals.

**Evidence boundary:** these are written research studies. No proposed Luau was executed in Studio, no live game or settings were changed, no new software was installed, and no footage was downloaded or reviewed for this pass. The Guerrilla source is explicitly an abstract-level review; the other sources were read at the scopes recorded in the manifest. Reading material does not permanently train a model or certify professional competence.

## Applied study map

| Study | Focus | Prose words |
| --- | --- | ---: |
| [Two abilities spending the same resource](01%20Two%20abilities%20spending%20the%20same%20resource.md) | resources | 683 |
| [Same-step interrupt arbitration](02%20Same-step%20interrupt%20arbitration.md) | scheduling | 658 |
| [Charge release across round boundaries](03%20Charge%20release%20across%20round%20boundaries.md) | networking | 708 |
| [Compiling move definitions before play](04%20Compiling%20move%20definitions%20before%20play.md) | authoring | 718 |
| [Mixed-version profile migration with dual readers](05%20Mixed-version%20profile%20migration%20with%20dual%20readers.md) | data-migration | 775 |
| [Catalog identity remap without lost ownership](06%20Catalog%20identity%20remap%20without%20lost%20ownership.md) | asset-identity | 783 |
| [Undoable authoring patches and stale selections](07%20Undoable%20authoring%20patches%20and%20stale%20selections.md) | editor-tools | 777 |
| [Animation marker contracts after clip revision](08%20Animation%20marker%20contracts%20after%20clip%20revision.md) | animation-integration | 729 |
| [Per-participant asset readiness outcome ledgers](09%20Per-participant%20asset%20readiness%20outcome%20ledgers.md) | asset-readiness | 790 |
| [Server and client spatial query disagreement](10%20Server%20and%20client%20spatial%20query%20disagreement.md) | spatial-queries | 749 |
| [Projectile sweeps at initial overlap and rotation](11%20Projectile%20sweeps%20at%20initial%20overlap%20and%20rotation.md) | projectiles | 744 |
| [Release from rotating supports and gravity](12%20Release%20from%20rotating%20supports%20and%20gravity.md) | physics | 762 |
| [Bounded diagnostics without cardinality explosions](13%20Bounded%20diagnostics%20without%20cardinality%20explosions.md) | diagnostics | 808 |
| [Parallel workers and stale result rejection](14%20Parallel%20workers%20and%20stale%20result%20rejection.md) | parallelism | 692 |
| [Profiling experiments with observer effects](15%20Profiling%20experiments%20with%20observer%20effects.md) | profiling | 761 |
| [Reverting a release across dependent versions](16%20Reverting%20a%20release%20across%20dependent%20versions.md) | release | 804 |
| [Metamorphic ability tests and counterexamples](17%20Metamorphic%20ability%20tests%20and%20counterexamples.md) | testing | 778 |
| [Late-join snapshots with a gap recovery path](18%20Late-join%20snapshots%20with%20a%20gap%20recovery%20path.md) | replication | 782 |

## Use this as an evidence workflow

For a relevant task, retrieve the matching exercise and its linked prerequisites. Inspect the actual project implementation, state the intended behavior, build the smallest isolated fixture, and report the observed result. Do not copy illustrative pseudocode into live combat as though it were tested. A code pass does not prove animation quality, and an attractive clip does not prove authoritative state correctness.

Preserve the approved BZ1-based default walk/run, unchanged flying characters, Theme089/Inked Steel, and current scoped combat controls. Older blanket G-only guidance is superseded by the current owner contract. This pass makes no control changes. Loading repair is owned by the concurrent live task; readiness studies provide diagnostic reasoning only and do not authorize changes to streaming, loading screens, or player access policy. E-RIDE is excluded.

## Sources and audit

Read the [source catalog](SOURCES.md) for authors, dates when available, exact URLs, and review scopes. The machine-readable [source manifest](source_manifest.json), [study manifest](study_manifest.json), and [validation report](validation.json) preserve provenance and file checksums. The retained build script regenerates only this assigned folder's authored outputs.

Related: [First engineering pass](../../../../../10%20Optimization%20and%20QA/Studio%20Practice/Engineering%20and%20Reliability/INDEX.md) · [Current movement-pack context](../../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md).
