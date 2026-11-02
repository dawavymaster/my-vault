---
title: Moving effect and lifecycle contract fixture
tags: [vfx, experiment, lifecycle, evidence]
date: 2026-10-26
---
# Moving effect and lifecycle contract fixture

Twelve isolated Python test methods passed. This original model uses a16-unit smoothstep carrier over0.4seconds and a particle born at0.1seconds. The exact curve and duration are illustrative, not verified game behavior. There is no rotation, drag, gravity, collision, networking or rendering.

| At0.5seconds | Position |
| --- | ---: |
| Carrier and following point | 16 |
| World residue | 2.5 |
| Inherited birth velocity | 20.5 |

The models agree at birth, and the inherited/following models coincidentally agree again at0.4seconds. Checking only that instant hides their different behavior. Separate ledger tests show disable-versus-clear, hard reset and stale callback rejection. These are declared contract tests, not Roblox or Forge implementations.

[Results](results.json) · [Test output](test-output.txt) · [Reproduction script](experiment.py). No game optimization, animation-quality or engine-render result is claimed.

Related: [Spatial ownership](../50%20Moving%20nonmesh%20VFX%20needs%20a%20spatial%20contract.md), [Trail lifecycle](../51%20A%20trail%20needs%20stop%20clear%20and%20reuse%20rules.md), [Visual index](../INDEX.md).
