---
title: "GitHub Actions - reproducible checks separated from deployment"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# GitHub Actions - reproducible checks separated from deployment

**Type:** Hosted CI workflow service. **Disposition:** Potential fit for source checks; current account and repository setup unverified.

## Source-backed capability
GitHub Actions can run automated jobs. Its security documentation emphasizes least-privilege tokens, untrusted-input handling and dependency provenance. Current guidance discusses workflow dependency lockfiles and full-commit pinning where lockfiles are unavailable. Billing varies with repository visibility, plan, runner and retained artifacts; this note does not assume the owner's allowance.

## Original SMASH fit assessment
Begin with deterministic checks that require neither an authenticated Studio session nor publishing credentials: formatting, static analysis, data validation and a reproducible build where supported. Do not claim a hosted worker can run the full graphical Studio workflow just because it can execute command-line tools. Studio behavior and actual visual evidence remain distinct stages.

A useful pipeline makes failure specific. Distinguish missing tools, dependency resolution failure, parse/type failure, behavior-test failure and evidence not produced. Store enough logs and hashes to reproduce a failure, but avoid uploading the whole media vault every run. Capture retention should serve diagnosis; a permanent pile of duplicate artifacts adds cost without improving quality.

## Exact proposed pilot
Design a no-secret pull-request workflow for one copied subsystem. Seed a formatting violation, type error and intentionally failing contract case, then verify that each blocks the expected job and gives a useful reason. Check that untrusted branch text is treated as data rather than interpolated shell code. Pin the workflow's dependencies and executable versions. Compare local and worker output using the same source and lockfiles.

## Failure and acceptance
Fail if a skipped job is reported as a passed test, if results refer to a different commit, or if an untrusted change can access release credentials. Accept when a clean run is reproducible and each seeded failure is surfaced. Keep any future deployment job separate and gated by the project's explicit publishing decision. Workflow success is evidence of the checks run, not a guarantee of fun, animation quality or zero bugs.

## Claude task prompt
“Design the smallest useful no-secret validation pipeline. Tie outputs to the exact revision, prove failure detection, and state which Studio and visual checks remain outside CI.”

## Source, maintenance and cost receipt

- [GitHub primary documentation](https://docs.github.com/en/actions/reference/security/secure-use); checked 2026-10-24. Living service documentation; exact revision not supplied by fetched page.
- [GitHub primary documentation](https://docs.github.com/en/billing/concepts/product-billing/github-actions); checked 2026-10-24. Living service documentation; exact revision not supplied by fetched page.

Service usage can incur runner/storage charges depending on the account and configuration. Current account allowances were not inspected; no purchase or workflow activation performed.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Rokit - pin tools before measuring reproducibility](09%20Rokit%20-%20pin%20tools%20before%20measuring%20reproducibility.md) · [Luau analyzer - catch type contracts before runtime](11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [Open Cloud place publishing - gated release integration](19%20Open%20Cloud%20place%20publishing%20-%20gated%20release%20integration.md) · [Reproducible authoring build and a release that stays gated](../Workflows/W05%20Reproducible%20authoring%20build%20and%20a%20release%20that%20stays%20gated.md) · [Research index](../INDEX.md)
