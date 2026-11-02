---
title: "pesde - evaluate cross-runtime packages without migrating blindly"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# pesde - evaluate cross-runtime packages without migrating blindly

**Type:** CLI package manager. **Disposition:** Conditional experiment for a real Roblox plus offline-Luau need.

## Source-backed capability
pesde targets multiple Luau runtimes. Its Roblox guide requires a synchronization configuration generator and describes a package layout different from Wally. Wally dependencies need suitable target use and source-map support. The documentation's package-building rules are not an assertion that every Wally project can be replaced without changes.

## Original SMASH fit assessment
The interesting use case is a small validation or data-transformation module shared between Roblox and an offline authoring process. Do not mistake cross-runtime packaging for engine emulation: a module that touches Workspace physics is not portable merely because a manifest names two environments.

Start by classifying dependencies into pure algorithms, filesystem/network tooling and Roblox-engine adapters. Only the first category is a straightforward sharing candidate. Preserve explicit adapters at the boundary. Keep existing Wally resolution unchanged unless a separately approved comparison demonstrates a useful improvement. Two package managers should not write competing versions of the same generated folder.

## Exact proposed pilot
Select a pure ability-schema validator with no Roblox globals, file access or hidden initialization. Define a valid fixture, a malformed fixture and one schema version transition. Run the same logical cases in an offline runner and an authorized Studio fixture, recording runtime and package resolution separately. Inspect generated synchronization paths and LSP resolution. Verify that a missing generator fails clearly rather than producing an apparently empty successful build.

## Failure and acceptance
Fail if editor type resolution disagrees with the built DataModel, if server-private settings reach shared code, or if package scripts unexpectedly perform network or filesystem actions. Accept only when both runtimes return the same intended results and the additional package structure is simpler to maintain than two small explicit adapters. A current upstream commit is evidence of activity, not a guarantee of release stability or migration support.

## Claude task prompt
“Identify the genuinely portable module, keep engine adapters separate, and compare the package/layout consequences in a disposable pilot. Do not migrate the main game to satisfy a tooling preference.”

## Source, maintenance and cost receipt

- [pesde-pkg/pesde pinned README](https://github.com/pesde-pkg/pesde/blob/d0f910c629b5d5e0359cf10e740f02b0d32a16cf/README.md); revision `d0f910c629b5d5e0359cf10e740f02b0d32a16cf`, 2026-08-07T14:30:22Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.
- [pesde maintainers primary documentation](https://docs.pesde.dev/guides/roblox/); checked 2026-10-24. Living docs; repo snapshot in pesde entry is separate from documentation version.
- [pesde maintainers primary documentation](https://docs.pesde.dev/guides/dependencies/); checked 2026-10-24. Living documentation checked on research date.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Wally - review dependency closure not just a package name](07%20Wally%20-%20review%20dependency%20closure%20not%20just%20a%20package%20name.md) · [Lune - offline authoring automation with honest engine limits](10%20Lune%20-%20offline%20authoring%20automation%20with%20honest%20engine%20limits.md) · [Luau Language Server - editor intelligence tied to the real tree](18%20Luau%20Language%20Server%20-%20editor%20intelligence%20tied%20to%20the%20real%20tree.md) · [Reproducible authoring build and a release that stays gated](../Workflows/W05%20Reproducible%20authoring%20build%20and%20a%20release%20that%20stays%20gated.md) · [Research index](../INDEX.md)
