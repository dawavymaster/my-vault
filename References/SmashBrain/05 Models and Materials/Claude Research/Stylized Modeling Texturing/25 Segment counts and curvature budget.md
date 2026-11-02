---
title: Segment counts and curvature budget
tags: [research, claude-campaign, track-o, modeling, curvature, triangles, owner-rule]
date: 2026-10-25
---
# Segment counts and curvature budget

## Purpose
Reconcile the owner's "never faceted, 24+ segments" rule with triangle budgets, by choosing segment counts per size and camera distance and spending them where the silhouette shows.

## Mechanism
A curve's facets are visible in two places: on the silhouette (the outline shows corners) and in the shading (flat bands across the surface). Smooth shading hides shading facets cheaply, but only extra segments fix the silhouette. So segments matter most where a curved edge forms the outline.

Triangle math for common primitives (closed, no bevels):
| Shape | Formula | 12 seg | 24 seg | 32 seg |
|---|---|---|---|---|
| Cylinder with n-gon caps, triangulated | 2n + 2(n-2) | 44 | 92 | 124 |
| UV sphere (n segments, r = n/2 rings) | 2n(r-1) | 120 | 528 | 960 |
| Torus (n major x m minor) | 2nm | 12x8: 192 | 24x12: 576 | 32x16: 1,024 |

Polycount's "Polygon Density" principle is the general rule: more polygons where there is curvature, fewer where it is straight. Its archive includes a long practitioner thread on how many sides a barrel needs, which concludes it depends on size on screen.

## Application to Smash Universe
Owner rule (2026-10-11): spheres and jars 24+ segments, cylinders 24+, shade smooth, subdivision or sculpt-style forms for foliage. Proposed refinement, keeping the rule's intent:
| Curved part | Segments | Why |
|---|---|---|
| Large silhouette curves (Cap shield rim, jar body, arena arch, lantern barrel) | 32 to 48 | Outline seen close in cutscenes |
| Medium curves (Mjolnir handle, sword grip, belt pouch corners) | 24 | Owner minimum |
| Small curves under about 0.3 stud on screen (rivets, studs, knobs) | 12 to 16, shade smooth | Silhouette corners invisible at this size; still meets "reads round" |
| Curves only seen face-on (a disc's front) | Any, but keep the rim count matched to the outline | Shading is smooth anyway |

Rules:
- Don't drop below 24 on any curve that forms part of a prop's outline at gameplay distance (owner rule).
- Use bevels with 2 segments plus smooth shading on hard props instead of high segment counts everywhere.
- For many small repeated round parts (coins, rivets), model one at 16 segments and reuse it; the reuse makes the cost tolerable ([Draw calls and batching for props](07%20Draw%20calls%20and%20batching%20for%20props.md)).
- Shade smooth with Smooth by Angle around 30 to 35° so caps stay crisp and sides stay round.

If the owner prefers the strict 24 minimum everywhere, follow it; the table's lower row is a proposal for him to approve, recorded here, not a rule change.

## Failure checklist
- [ ] A silhouette-forming curve under 24 segments.
- [ ] 64-segment rivets that nobody can see.
- [ ] Smooth shading on a cylinder without sharp cap edges, so caps look domed and dirty.
- [ ] Icospheres used for foliage clusters (owner rejected faceted foliage).

## Sources
- [vault] Owner preferences, "Model style: smooth and sculpted, never faceted" (2026-10-11). Read.
- [community wiki] Polycount, Topology (Polygon Density, Silhouette), http://wiki.polycount.com/wiki/Topology, and Polygon Count (link to the barrel-sides thread), http://wiki.polycount.com/wiki/Polygon_Count. Read; the thread itself was not opened.
- [original] Triangle formulas computed for this note.

## Evidence limits
The proposed lower segment band for tiny parts has not been shown to the owner and must not override his rule without approval.

## Next exercise
Render a row of rivets at 8, 12, 16 and 24 segments at gameplay distance and close-up; show the owner and record his choice.

Related: [Track O index](INDEX.md) · [Triangle budgets by asset class](26%20Triangle%20budgets%20by%20asset%20class.md) · [Smoothing and custom normals through import](17%20Smoothing%20and%20custom%20normals%20through%20import.md) · [Bevels for stylised hard surface](22%20Bevels%20for%20stylised%20hard%20surface.md)
