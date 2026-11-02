---
title: "Wally - review dependency closure not just a package name"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Wally - review dependency closure not just a package name

**Type:** CLI and package registry ecosystem. **Disposition:** Good fit if a real dependency need exists; prior archive already available.

## Source-backed capability
Wally uses a manifest and lockfile to manage Roblox packages, including shared, server and development dependency distinctions. The inspected primary README explains exact resolved versions in the lockfile and supports inspecting package contents. Wally's own license does not establish the licenses or safety of packages retrieved through it.

## Original SMASH fit assessment
A dependency should remove maintained complexity rather than add a new style to one small function. Before adopting an ability utility, determine its runtime owner, transitive packages, initialization side effects and client/server placement. A package can be technically installable yet inappropriate because it creates a second scheduler, networking layer or global state system beside the existing one.

The archive already records a Wally download. That does not prove it is installed or that its older version matches current docs. Inventory first in a separately authorized implementation pass. Pin the package resolution and record why each runtime dependency is needed. Test tooling belongs outside the shipping runtime unless deliberately required there.

## Exact proposed pilot
In an isolated project, resolve one narrowly useful package and record the manifest, lockfile, source URL and complete dependency list. Re-resolve with the same lockfile in a clean location and compare identities and package contents. Build a disposable Roblox fixture using the existing mapping style. Inspect the resulting server/shared containers and check that development modules did not become accidentally accessible runtime code.

## Failure and acceptance
Fail if the import path works only because of a local cache, if floating versions change the result, or if a server-only configuration enters a replicated container. A registry publication is not a code review. Accept when the package's benefit is measurable in a small real task, the dependency closure is understood, and removing the pilot restores the original workflow. Avoid simultaneously changing Wally, Rojo and the framework; otherwise failures are difficult to attribute.

## Claude task prompt
“Justify one dependency with a concrete maintenance benefit, inspect its resolved source and ownership, and prove a reproducible disposable build before proposing adoption.”

## Source, maintenance and cost receipt

- [UpliftGames/wally pinned README](https://github.com/UpliftGames/wally/blob/009558bc417f0901b1de3015e5c3f89afed1a933/README.md); revision `009558bc417f0901b1de3015e5c3f89afed1a933`, 2026-10-12T17:58:02Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Rojo - preserve ownership before synchronizing](06%20Rojo%20-%20preserve%20ownership%20before%20synchronizing.md) · [pesde - evaluate cross-runtime packages without migrating blindly](08%20pesde%20-%20evaluate%20cross-runtime%20packages%20without%20migrating%20blindly.md) · [Rokit - pin tools before measuring reproducibility](09%20Rokit%20-%20pin%20tools%20before%20measuring%20reproducibility.md) · [Reproducible authoring build and a release that stays gated](../Workflows/W05%20Reproducible%20authoring%20build%20and%20a%20release%20that%20stays%20gated.md) · [Research index](../INDEX.md)
