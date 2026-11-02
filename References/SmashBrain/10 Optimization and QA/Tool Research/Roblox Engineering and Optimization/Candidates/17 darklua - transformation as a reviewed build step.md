---
title: "darklua - transformation as a reviewed build step"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# darklua - transformation as a reviewed build step

**Type:** CLI source transformer and bundler. **Disposition:** Conditional for a defined packaging need; preserve readable source.

## Source-backed capability
darklua transforms Lua 5.1 and Roblox Luau through configurable rules. Its inspected current revision specifically changes how bundling finds nearby .luaurc files, illustrating why configuration and tool revision matter. Transformation capability does not imply every rule is appropriate for every project or that output is behaviorally equivalent without checking.

## Original SMASH fit assessment
Useful cases include distributing a small standalone developer tool or adapting module paths for a controlled build. Minifying combat code for appearance or supposed security is a poor reason: difficult stack traces slow diagnosis, and code transformation does not create server authority. The authoritative checks must remain on the server regardless of how the code is packaged.

Treat source, configuration and generated output as separate artifacts. Record transformation rules, entry points and dependency resolution. Keep a debug-friendly artifact alongside any transformed distribution so a failure can be traced to authored code. Avoid applying a bundle step to the entire place just because one library needs it.

## Exact proposed pilot
Construct a copied module graph with a shared dependency, a relative import, a side-effectful module and a deliberate failure. Run only the proposed rule set in a disposable directory. Compare expected execution ordering and results in the target runtime, then inspect the error trace. Add a nested .luaurc case to confirm the selected version resolves configuration as documented. Hash inputs and record the complete build configuration.

## Failure and acceptance
Fail on duplicate initialization, dropped required code, ambiguous output ownership or errors that cannot be traced usefully. Accept only if the packaging requirement is met and the runtime behavior remains equivalent for relevant cases. A smaller file is not automatically faster, and a successful parser pass is not a correctness proof. Keep untransformed source as the maintained version and make reversal a build-configuration change, not a reconstruction exercise.

## Claude task prompt
“Justify the exact transformation rules, retain readable provenance and compare meaningful behavior. Do not use minification as an anti-cheat strategy.”

## Source, maintenance and cost receipt

- [seaofvoices/darklua pinned README](https://github.com/seaofvoices/darklua/blob/83a3a9d0a241fb193140807e4e77e81545f6f60d/README.md); revision `83a3a9d0a241fb193140807e4e77e81545f6f60d`, 2026-07-13T15:41:12Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Rojo - preserve ownership before synchronizing](06%20Rojo%20-%20preserve%20ownership%20before%20synchronizing.md) · [Lune - offline authoring automation with honest engine limits](10%20Lune%20-%20offline%20authoring%20automation%20with%20honest%20engine%20limits.md) · [Luau analyzer - catch type contracts before runtime](11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [Reproducible authoring build and a release that stays gated](../Workflows/W05%20Reproducible%20authoring%20build%20and%20a%20release%20that%20stays%20gated.md) · [Research index](../INDEX.md)
