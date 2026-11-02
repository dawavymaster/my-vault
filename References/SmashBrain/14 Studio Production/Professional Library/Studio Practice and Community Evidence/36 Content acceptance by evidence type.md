---
title: Content acceptance by evidence type
date: 2026-10-24
tags: [smash, professional-library, production, qa, quality]
type: applied-study
implementation: false
---

# Content acceptance by evidence type

Evidence context: [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text); [Supergiant Olympic Update account](https://www.supergiantgames.com/blog/hades2-olympic-update/) (previously read primary historical studio account). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A content package can be complete in one sense and incomplete in another. The editable source may exist while the export is wrong; the export may load while the runtime behavior is untested; the behavior may work while the presentation remains weak. Acceptance should name the evidence layer being approved. This avoids the common failure of turning one successful check into a blanket professional-quality claim.

Use a small acceptance table with source integrity, export integrity, integration behavior, perceptual quality, performance, and scope compliance. Each row needs an owner, evidence, result, and limitation. Some tasks do not require every row, but omitted rows should be intentional. A written research note, for example, can pass source and link checks without claiming any game implementation result.

For a hypothetical Eclipse-authored R6 attack, source integrity may mean the project remains editable and references the intended rig. Export integrity may mean timing and transforms survive the chosen path. Integration may include entry, cancellation, and cleanup. Perceptual review may examine contact and character intent. Performance requires relevant measurement. These are proposed categories; the exact checks must match the actual workflow and current project.

Prevent evidence substitution. A screenshot of the export dialog does not prove that playback works. A clean animation preview does not prove correct targeting. A low instance count does not prove acceptable performance. A successful script check does not prove the action looks good. Claude should identify which claim each artifact supports and stop extending it beyond that scope.

Use conditional acceptance when appropriate. An asset may be accepted for a prototype while mobile review remains outstanding. That condition should be visible in the manifest and the production brief. It must not disappear when the file is copied into another folder. Likewise, a rejected version should remain distinguishable from the accepted baseline so future sessions do not retrieve the wrong artifact by filename similarity.

Pass when every completion claim maps to suitable evidence and unresolved rows remain explicit. Fail when a single overall score hides a critical failure, when unsupported tests are marked passed, or when a preview is described as shipped behavior. The record should help the next task start at the correct stage rather than repeat finished checks or skip missing ones.

**Prompt:** Build an acceptance table by evidence layer. Map each artifact to the claim it supports, preserve conditional approvals, and identify missing checks. Do not report runtime, perceptual, or performance success from unrelated evidence. Keep the accepted baseline unambiguous.

Related:
- [[29 Test oracles for visual systems]]
- [[18 Plugin capability demonstrations]]
- [[35 Scope cuts that preserve the intended experience]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
