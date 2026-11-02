---
title: "Reproducible authoring build and a release that stays gated"
tags: [research, roblox, engineering, tools, integration, workflow]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Reproducible authoring build and a release that stays gated

**Type:** Original integration and optimization workflow. **Disposition:** Proposed; not executed.

## Start with the current pipeline
This original workflow joins tool pinning, dependency review, source transformation and build receipts without replacing the existing project. Every added stage must solve a named problem. If the current project builds and validates reproducibly, adding a second package manager or language compiler is not inherently an improvement.

Separate four artifacts: authored source, resolved dependencies, generated output and the final candidate place/package. Record the exact relationships. An animation export, a script bundle and a place file may each be generated, but their approval checks differ. This lane covers engineering provenance; animation and modeling still need the project's reference-first visual workflow.

## Proposed manifest
A useful local manifest records the source revision, input file hashes, tool versions, configuration hashes, dependency lockfile hash, output hash, target runtime, evidence receipts and intended destination. Give each field a clear unknown state. Do not fill a missing hash with a filename or claim an upstream default-branch commit is a tested release binary.

Package review should inspect transitive source and placement. Keep server-only data outside client-visible containers. If evaluating pesde alongside an existing Wally project, isolate the comparison so neither manager overwrites the other's generated files. If darklua is used, preserve its rule configuration and readable source; bundling is not security and can complicate error attribution.

## Clean-room reproducibility trial
In a disposable working directory, resolve the pinned tools and packages needed by an approved pilot. Build from the same source twice, once after removing only the disposable generated output. Compare semantic structure or normalized output when metadata prevents byte equality; state the normalization rather than hiding it. A byte mismatch does not automatically prove a gameplay difference, but it must be explained.

Inspect a known sentinel script, an attribute and a representative dependency in the built artifact. Confirm that unrelated Studio-owned data has not been replaced. Test a missing dependency, a malformed configuration and a changed lockfile. Each should produce a clear failure or a deliberate review requirement, not reuse a stale previous artifact as if it were new.

## CI boundary
Design the first CI stage without publication secrets. It can run static checks, pure logic tests and supported build steps, then retain concise logs and hashes. Tie each result to the exact commit. Check that untrusted inputs cannot become shell source and that third-party actions have reviewed provenance. Use the current GitHub guidance for workflow dependency locking or full-commit pinning as appropriate to the repository, rather than copying an old unverified action tag.

Budget artifacts deliberately. Keep a failing capture and a representative passing receipt long enough for diagnosis; do not duplicate the multi-gigabyte vault on every run. Account-specific usage and billing must be checked before adopting a costly workflow. This research did not inspect or modify the user's billing settings.

## Publishing remains a separate decision
Current SMASH rules prohibit automatic publication. The useful output here is a dry-run release manifest. A future explicitly authorized release must verify destination identity, changed instance types, credentials, current API limitations and the known-good recovery artifact. The inspected publishing documentation includes unsupported instance categories, so an upload response cannot be treated as universal content parity.

Rollback must consider persistent data and compatibility, not only old code. A new schema may make an older build unsafe. State whether the recovery plan is a code rollback, a forward repair or a staging reset; never invent a reversible path after the fact.

## Claude prompt
“Prepare a reproducible candidate and a dry-run release receipt using the existing pipeline. Prove input/output identity, dependency placement and failure handling. Keep secrets and publishing out of the validation stage, and report actual checks separately from proposed future tests.”

## Source, maintenance and cost receipt

- [rojo-rbx/rokit pinned README](https://github.com/rojo-rbx/rokit/blob/c8f279983046739d3a80a2d5fe976da08d26add7/README.md); revision `c8f279983046739d3a80a2d5fe976da08d26add7`, 2026-09-27T21:21:34Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.
- [UpliftGames/wally pinned README](https://github.com/UpliftGames/wally/blob/009558bc417f0901b1de3015e5c3f89afed1a933/README.md); revision `009558bc417f0901b1de3015e5c3f89afed1a933`, 2026-10-12T17:58:02Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.
- [pesde-pkg/pesde pinned README](https://github.com/pesde-pkg/pesde/blob/d0f910c629b5d5e0359cf10e740f02b0d32a16cf/README.md); revision `d0f910c629b5d5e0359cf10e740f02b0d32a16cf`, 2026-08-07T14:30:22Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.
- [seaofvoices/darklua pinned README](https://github.com/seaofvoices/darklua/blob/83a3a9d0a241fb193140807e4e77e81545f6f60d/README.md); revision `83a3a9d0a241fb193140807e4e77e81545f6f60d`, 2026-07-13T15:41:12Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.
- [Roblox primary documentation](https://create.roblox.com/docs/cloud/guides/usage-place-publishing); checked 2026-10-24. Creator-docs path history 676329b3e2564915f058d3e59854b6b488fbddff, 2026-07-30; live page checked 2026-10-24.
- [GitHub primary documentation](https://docs.github.com/en/actions/reference/security/secure-use); checked 2026-10-24. Living service documentation; exact revision not supplied by fetched page.
- [GitHub primary documentation](https://docs.github.com/en/billing/concepts/product-billing/github-actions); checked 2026-10-24. Living service documentation; exact revision not supplied by fetched page.

This is a proposed workflow; no tools were installed, commands executed against the game, CI configured or content published.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Rojo - preserve ownership before synchronizing](../Candidates/06%20Rojo%20-%20preserve%20ownership%20before%20synchronizing.md) · [Wally - review dependency closure not just a package name](../Candidates/07%20Wally%20-%20review%20dependency%20closure%20not%20just%20a%20package%20name.md) · [pesde - evaluate cross-runtime packages without migrating blindly](../Candidates/08%20pesde%20-%20evaluate%20cross-runtime%20packages%20without%20migrating%20blindly.md) · [Rokit - pin tools before measuring reproducibility](../Candidates/09%20Rokit%20-%20pin%20tools%20before%20measuring%20reproducibility.md) · [darklua - transformation as a reviewed build step](../Candidates/17%20darklua%20-%20transformation%20as%20a%20reviewed%20build%20step.md) · [Open Cloud place publishing - gated release integration](../Candidates/19%20Open%20Cloud%20place%20publishing%20-%20gated%20release%20integration.md) · [GitHub Actions - reproducible checks separated from deployment](../Candidates/20%20GitHub%20Actions%20-%20reproducible%20checks%20separated%20from%20deployment.md) · [Research index](../INDEX.md)
