---
title: "Open Cloud place publishing - gated release integration"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Open Cloud place publishing - gated release integration

**Type:** Hosted Roblox API. **Disposition:** Document only; no automatic publishing authorization.

## Source-backed capability
Roblox's place-publishing API updates an existing place version using scoped credentials and explicit universe/place identifiers. The current guide lists instance types whose modifications require Studio publishing, including SurfaceAppearance and EditableMesh. An API upload response is a version receipt; it is not proof that all edited visual content was published correctly.

## Original SMASH fit assessment
This could eventually support a controlled release pipeline, but current project rules prohibit automatic save/publish. The immediate useful artifact is a release checklist and a dry-run target manifest, not a credential request. Keep build verification separate from external publication so ordinary research or pull-request validation cannot accidentally become a release.

Before any future authorized pilot, identify the target universe and place independently, record the source revision and built file hash, and inventory changed instance categories. If the change touches an unsupported category, choose the documented publishing route instead of assuming a successful HTTP response covered it. Treat staging and production as different resources with separate identities and permissions.

## Exact proposed pilot
Prepare a local release manifest containing target identifiers, expected owner, artifact hash, source revision, changed instance types and required verification steps. Validate a mismatched target and an unsupported-instance case locally without sending a request. If publication is separately authorized later, use a disposable staging place, retain the returned version, inspect actual assets and behavior, and demonstrate the known-good restore route before considering production use.

## Failure and acceptance
Fail on implicit target selection, credential leakage, an unreviewed generated artifact or confusing upload success with player readiness. A rollback must restore a known-good artifact and also account for any data/schema changes; uploading older code alone may not reverse persistent-state effects. No API keys were created, no requests published content, and account-specific pricing/quotas were not inspected in this research pass.

## Claude task prompt
“Produce a dry-run release manifest and identify unsupported content. Do not publish; the final release needs an explicitly authorized target and a verified artifact.”

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/cloud/guides/usage-place-publishing); checked 2026-10-24. Creator-docs path history 676329b3e2564915f058d3e59854b6b488fbddff, 2026-07-30; live page checked 2026-10-24.

Hosted API with account permissions and quotas. No separate tool purchase was identified from the guide; account-specific charges or limits were not audited.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Rojo - preserve ownership before synchronizing](06%20Rojo%20-%20preserve%20ownership%20before%20synchronizing.md) · [GitHub Actions - reproducible checks separated from deployment](20%20GitHub%20Actions%20-%20reproducible%20checks%20separated%20from%20deployment.md) · [Reproducible authoring build and a release that stays gated](../Workflows/W05%20Reproducible%20authoring%20build%20and%20a%20release%20that%20stays%20gated.md) · [Research index](../INDEX.md)
