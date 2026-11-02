---
title: "TexTools for texel-density and bake diagnostics"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# TexTools for texel-density and bake diagnostics

Related: [Art animation and media index](INDEX.md) · [UVPackmaster for measurable packing constraints](10%20UVPackmaster%20for%20measurable%20packing%20constraints.md) · [Ucupaint for layered materials that can be flattened](12%20Ucupaint%20for%20layered%20materials%20that%20can%20be%20flattened.md) · [Substance Painter when complex material work justifies cost](17%20Substance%20Painter%20when%20complex%20material%20work%20justifies%20cost.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Blender addon |
| Version | Source bl_info 1.6.2; README says 3.2+ |
| Blender 4.4.3 | Broad creator compatibility claim; last push predates4.4, so4.4.3 remains untested |
| License | GPL 3-or-later verified inLICENSE.txt |
| Cost | Free creator repository distribution |
| Maintenance | Repository last push 2024-12-02; not archived |
| Recommendation | Conditional; verify stale compatibility carefully |

TexTools bundles UV layout, texture baking, color-ID and texel-density utilities. Its README calls the addon compatible with Blender 3.2 and later, but the repository's last push predates Blender 4.4. Treat that as a broad declaration, not an executed4.4.3 compatibility result. The inspected source version is 1.6.2 and the license file states GPL 3 or later.

The most useful proposed role is diagnosis: measure whether a hero prop's surfaces receive consistent texture detail, expose mirrored or overlapping islands deliberately, and create controlled bake inputs. Claude should explain the purpose of each diagnostic. A checker pattern is evidence about sampling and distortion, not a finished material and not proof that the final texture reads well in play.

Adoption plan: check the existing addons list before adding anything. If selected later, use the maintainer's repository and record the exact source revision or packaged version. Open a disposable file and verify registration, one texel-density operation and one small bake. Do not follow old menu screenshots literally when the installed Blender interface differs. Keep the existing UV workflow available as a fallback.

Acceptance experiment: prepare two differently sized physical props that should share material detail scale. Measure baseline density, normalize selected surfaces and preserve intentionally enlarged hero regions. Bake a color-ID witness and inspect edges for bleed. Compare against a manual Blender-only result, including time spent repairing mistakes. Pass if the addon makes the intended standard easier to reproduce without changing protected UV regions or material assignments.

Typical failure is treating every surface as equally important. A face emblem may deserve more texels than an unseen underside; consistency is a policy with documented exceptions. Another failure is exporting a diagnostic image as a final map. Keep naming and review states explicit. No registration, bake or texture write was performed here; the candidate remains a cautious trial because of its maintenance evidence.

## Primary evidence

- [TexTools creator-maintained repository](https://github.com/franMarz/TexTools-Blender)
