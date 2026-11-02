---
title: "Roblox Open Cloud publishing as a gated delivery boundary"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Roblox Open Cloud publishing as a gated delivery boundary

## Evidence and fit

The official [place publishing guide](https://create.roblox.com/docs/cloud/guides/usage-place-publishing) documents updating existing places with scoped API credentials and distinct universe/place IDs. It lists instance types that the API does not update, including EditableImage, EditableMesh, PartOperation, SurfaceAppearance and BaseWrap, directing those changes through Studio. These limits matter for material and modeling work. This task did not publish or create credentials.

## Proposed adoption trial

Treat publishing as a delivery boundary, not a test framework. Before considering automation, prove the artifact represents the intended current place. Record source revision, export method, target universe, target place and relevant content types. A perfectly authenticated upload of the wrong file is still a production failure. The target name alone is insufficient because test and live experiences can look similar.

An eventual trial belongs in a deliberately selected test universe with a known recovery path. Review whether the artifact includes content affected by the documented limitations. For Blender-derived meshes with material changes, do not assume that a successful HTTP response proves the intended surfaces updated. Inspect the actual published result using the supported workflow and compare a small set of decisive objects.

## Acceptance and limits

Pass only when the target and artifact identities are explicit, the supported content path is established and the resulting test place is verified. Fail if the workflow silently substitutes another publishing route, treats an upload response as a visual acceptance test or exposes an API key in a note or log. Production publication remains separate from assembling a reviewable candidate.

SMASH’s standing rule does not authorize automatic save or publish. An integration research note cannot override that boundary. A CI job can prepare artifacts and reports while leaving final publication to the authorized workflow. No cost, quota or current API-client implementation was verified beyond the read guide.

**Pilot prompt:** Audit the proposed artifact and target without publishing. Identify unsupported instance updates, mismatched IDs and stale-export risks. Produce a concrete delivery checklist and stop before credentials or publication unless that exact action is authorized.





Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [GitHub Actions for scoped repeatable checks](C08%20GitHub%20Actions%20for%20scoped%20repeatable%20checks.md), [Figma MCP for bounded design handoff](C12%20Figma%20MCP%20for%20bounded%20design%20handoff.md), [Continuous checks without accidental publishing](W04%20Continuous%20checks%20without%20accidental%20publishing.md)
