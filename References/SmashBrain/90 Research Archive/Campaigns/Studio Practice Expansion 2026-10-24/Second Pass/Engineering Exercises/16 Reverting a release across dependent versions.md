---
title: "Reverting a release across dependent versions"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "release"]
status: research-study
implementation_tested: false
---

# Reverting a release across dependent versions

## Production failure

A release introduces a new move definition, an updated animation, and a configuration key that selects its timing contract. A critical issue appears, so the team reverts the script. The configuration still selects the new contract and some servers hold older snapshots. The revert increases inconsistency because “previous code” is not the same as a previously valid combination of dependencies.

This exercise rehearses release and revert as transitions between compatible bundles. It does not publish code, stage configuration, restart servers, or modify live data. The output is a dependency table and an isolated decision fixture that can be reviewed before an authorized deployment.

## Source evidence

[Roblox's Experience configs documentation](https://create.roblox.com/docs/production/configs) explains that snapshots remain fixed until refreshed, unavailable keys return nil, and staged changes can be tested before live publication. It also documents fallback to a previously obtained snapshot after connection loss. The compatibility bundle and revert rehearsal below are original production guidance.

## Original SMASH adaptation

Define a release bundle containing code revision, move catalog revision, asset manifest, configuration schema, data writer policy, and test evidence identity. Distinguish a version label from a verified compatible combination. A file called `final_v2` is not enough to reconstruct which animation and timing configuration were used in the accepted test.

Write the adoption boundary for each dependency. Some configuration can change safely between rounds; an action already in progress may need its accepted immutable definition until termination. An asset delivery revision may become available on clients at different times. A data writer policy may remain active on old servers. The release plan must address these different lifetimes rather than assuming one global instant of change.

A kill switch should disable or route a specific problematic capability through a declared safe policy. It must not rely on a missing key accidentally evaluating as false. Give defaults an explicit meaning and verify them under unavailable configuration. Avoid a global switch that silently changes unrelated combat rules, locomotion, or approved presentation.

## Concrete rehearsal

Construct three fake server cohorts: old code with old snapshot, new code with new snapshot, and new code retaining a cached old snapshot. Add a fake client whose new animation dependency is unavailable. For each cohort, evaluate whether the move is admitted, deferred, or disabled and which definition revision it would use.

Then request a revert in the fixture. The intended outcome is a known compatible old bundle or an explicitly safe restricted mode, not a mixture of old scripts and new assumptions. Keep active actions on their accepted contract if that is the declared policy, while preventing new actions from selecting the faulty revision. Record how long the transition can remain mixed and what evidence proves convergence.

Include a data change that cannot be reversed by simply restoring an older script. The rollback reader must tolerate records already written during the attempted release, or the revert procedure must choose another safe path. This is why a release bundle includes writer compatibility rather than just executable files.

## Asset and evidence integrity

Bind the bundle to the exact artifacts reviewed. For a Blender model, keep export hash, source scene identity, scale convention, and review evidence. For animation, keep clip revision and marker contract. For VFX, record required attachments and lifetime policy. A newer asset uploaded under a familiar semantic name must not inherit an older approval automatically.

Do not declare success because an automated check is green without confirming which bundle it evaluated. Reports should include the same release identity used by the fixture. If a test ran against an old configuration snapshot, state that clearly. A cache can preserve valid behavior or preserve a defect; the word “cached” alone is not a diagnosis.

## Adversarial checks

Exercise missing keys, stale snapshots, partial asset availability, an unsupported future configuration schema, and a revert while an ability is mid-release. Simulate an unavailable configuration service after one successful fetch and before any successful fetch; these paths may have different outcomes. Confirm that the status report distinguishes them.

Test the operator's read-only verification path. It should reveal the accepted bundle, snapshot identity, active action revisions, and disabled capabilities without requiring a risky write. Avoid an emergency procedure whose first step destroys the evidence needed to understand the failure.

## Acceptance and Claude task prompt

A pass includes the cohort matrix, an explicit safe outcome for each incompatible combination, a rehearsal of the revert, and evidence that data written during the attempted release remains interpretable. It includes no claim that a real release was deployed or that live services were tested.

“Describe this release as a compatibility bundle. Rehearse old, new, stale-cache, and missing-asset cohorts, then revert during an active ability. Keep configuration, assets, and data writer policy in the analysis. Produce a read-only verification checklist and reject any success report that cannot identify the exact bundle tested.”

Related: [Profile compatibility](05%20Mixed-version%20profile%20migration%20with%20dual%20readers.md) · [Readiness ledger](09%20Per-participant%20asset%20readiness%20outcome%20ledgers.md) · [Index](INDEX.md).
