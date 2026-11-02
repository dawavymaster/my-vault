---
title: "Rokit - pin tools before measuring reproducibility"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Rokit - pin tools before measuring reproducibility

**Type:** CLI toolchain manager. **Disposition:** Existing pinned toolchain; preserve and validate rather than install or migrate.

## Source-backed capability
Rokit manages project tools and documents compatibility with existing Aftman and Foreman manifests. Its commands can install or update tools, so it is an execution and dependency-management component rather than a passive editor plugin. Repository activity and README compatibility claims do not prove behavior on this Windows project.

## Original SMASH fit assessment
Its value is giving a local build and a CI build the same executable versions. It does not choose good versions, inspect generated animation or validate package semantics. Start with the existing toolchain inventory. If the current manager already resolves the required versions reproducibly, a migration adds little immediate value.

Record exact executable identity, project manifest, resolved version, operating system and architecture. Keep update proposals separate from ordinary validation. An agent that runs an update before every test can turn a code regression into a moving-toolchain problem. Authentication state also belongs outside checked-in project files.

## Exact proposed pilot
In a disposable directory, describe two tools already needed by an approved workflow, such as formatting and building. Resolve explicitly chosen versions, record the resulting version output and inspect which files or links the manager creates. Repeat from a clean directory with the same manifest. Verify that invoking a project tool outside that directory cannot unexpectedly select a different global version for the acceptance run.

## Failure and acceptance
Fail if the pilot requires uncontrolled global replacement, if PATH precedence selects a different executable, or if a floating version changes between local and CI. Accept only when the exact intended tools run reproducibly and existing projects retain their behavior. Keep a plain record of the previous manager configuration so reversal is straightforward. Do not execute installation snippets merely because they are present in upstream documentation; this research pass does not authorize them.

## Claude task prompt
“Inventory the current toolchain first. Propose a pinned, minimal tool set with expected resolution and rollback. Show the measured executable versions instead of assuming the manifest was obeyed.”

## Current local inventory handoff
The coordinator verified a Rokit manifest pinning Rojo 7.7.1, Selene 0.32.0 and StyLua 2.5.2, with tool storage and shims present on 2026-10-24. These are existing tools, not missing installation recommendations. The installed configuration and target-specific behavior still need the proposed pilot; newer upstream documentation does not authorize an update. This helper did not rerun the executable checks.

## Source, maintenance and cost receipt

- [rojo-rbx/rokit pinned README](https://github.com/rojo-rbx/rokit/blob/c8f279983046739d3a80a2d5fe976da08d26add7/README.md); revision `c8f279983046739d3a80a2d5fe976da08d26add7`, 2026-09-27T21:21:34Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Rojo - preserve ownership before synchronizing](06%20Rojo%20-%20preserve%20ownership%20before%20synchronizing.md) · [Wally - review dependency closure not just a package name](07%20Wally%20-%20review%20dependency%20closure%20not%20just%20a%20package%20name.md) · [StyLua - stable review diffs without semantic promises](12%20StyLua%20-%20stable%20review%20diffs%20without%20semantic%20promises.md) · [Reproducible authoring build and a release that stays gated](../Workflows/W05%20Reproducible%20authoring%20build%20and%20a%20release%20that%20stays%20gated.md) · [Research index](../INDEX.md)
