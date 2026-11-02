---
title: "Alpha and gutter checks that reject bad exports"
date: 2026-10-16
tags: [vfx, non-mesh, offline-experiment, evidence]
status: offline-tested-runtime-untested
---

# Alpha and gutter checks that reject bad exports

A transparent border is useful evidence only when the test can fail for the defect it claims to detect. The initial renderer produced fourteen checks spanning motion, alpha, atlas layout and cleanup. To avoid relying solely on the exporter to approve its own output, a separate script opens the saved PNG files and checks their arrays. It knows the declared dimensions and cell geometry, but it does not reuse the exporter's packing operation. This creates a second route from files to the conclusion that each payload occupies its intended cell.

For each of the two color variants, the reader accepts the original atlas, rejects a copy with cells one and four exchanged, rejects a copy with an opaque pixel in the first gutter, and rejects a copy truncated to one thousand rows. The damaged copies exist only in memory during these probes; the useful originals remain unchanged. Error messages identify payload order, gutter contamination or invalid dimensions. These negative cases matter because a validator that simply reports a boolean for an untouched image could still be checking the wrong region or ignoring the channels that carry the defect.

The alpha checks have a narrower purpose than visual approval. They establish that the native frame edges and cell gutters contain no alpha, that active images include partially covered edges, and that the final three samples contain no residual output. They do not establish that the gradient looks smooth on every display. Eight-bit quantization, texture compression, filtering and scene contrast can reveal artifacts that are absent from these exact-array checks. The script also sets RGB to zero where exported alpha rounds to zero. That is a consistent storage policy, not a universal anti-fringe solution.

The independent audit includes a two-texel mathematical demonstration of that distinction. Interpolating a transparent black texel and a colored half-alpha texel as straight RGB, then multiplying by the interpolated alpha, gives a darker contribution than interpolating premultiplied color. In the recorded example the naive contribution is half the premultiplied result. This is an intentionally tiny numerical counterexample. It does not measure Roblox's shader or assert which sampling path a particular device uses. Its value is showing why zero-alpha borders alone cannot prove visually correct filtered edges.

The official [particle guide](https://create.roblox.com/docs/effects/particle-emitters) recommends space around flipbook frames and warns that mip filtering can require more spacing. Accordingly, the eight-pixel gutter passes this base-level file audit without earning a no-bleed claim for all camera distances. A later runtime comparison should isolate texture filtering at several projected sizes and inspect neighboring-cell contamination, dark fringes and disappearance of thin sparks. The artifact package records nine independent checks in addition to the renderer's fourteen checks; these counts describe different test groups, not twenty-three proofs of production readiness. Every claimed result stays tied to the input it exercised and the observable failure it could detect.

Evidence: [Independent reader](Artifacts/independent_atlas_audit.py) · [Negative-case results](Artifacts/independent-atlas-audit.json) · [Initial checks](Artifacts/validation-v1.json)

Related: [Analytic pulse construction with straight alpha](Analytic%20pulse%20construction%20with%20straight%20alpha.md) · [Sixteen atlas cells and the duration they actually encode](Sixteen%20atlas%20cells%20and%20the%20duration%20they%20actually%20encode.md) · [Existing production context](../VFX%20and%20AI/Regression%20galleries%20and%20evidence-based%20promotion.md)
