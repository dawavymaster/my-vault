---
title: "Visual regression baselines"
tags: [research, claude-campaign, track-f, visual-qa, regression, testing]
date: 2026-10-25
---
# Visual regression baselines

Related: [Track F index](INDEX.md) · [Side-by-side comparison method](25%20Side-by-side%20comparison%20method.md) · [Verification-first prompting](12%20Verification-first%20prompting.md) · [Postmortems and the rejection log](23%20Postmortems%20and%20the%20rejection%20log.md)

## Purpose

To keep owner-approved looks from silently breaking when shared modules change (a UI kit patch restyles every chip; a Skin327 change affects every skin).

## Mechanism

Screenshot or visual regression testing follows one loop: capture, compare with an approved baseline, review the differences, approve. Approved changes become the new baseline. Practical lessons from web tooling guides (community and vendor sources):
- most false positives come from inconsistent captures (animation, late loading);
- small differences need a tolerance threshold;
- dynamic regions can be masked;
- a human still judges whether a difference is a regression or an improvement.

## Application to SMASH

- **Baselines:** for each approved asset or screen, store a capture set made by a fixed script (camera, pose, lighting, resolution) under `References/baselines/<asset>/`, with the date and the owner approval reference.
- **When to re-capture:** after any change to a shared module (Arcade310, Skin327, Skin089, VFX181, Cues135D) or a lighting or post-processing change.
- **Compare:** side-by-side sheet plus an optional pixel-difference image (PIL `ImageChops.difference`). Freeze animations and particles, or mask them.
- **Review:** any visible change to an approved asset that was not intended counts as an S2 or S3 regression.
- **Rejection fixtures:** the images attached to rejection-log entries double as "must not look like this" checks.

## Failure checklist

- [ ] The baseline capture was manual, so captures differ and every diff is noise.
- [ ] A shared kit was patched and approved screens were not re-captured.
- [ ] A pixel diff was auto-approved without looking.

## Sources

- [community lead] Argos CI, "Screenshot testing guide", https://argos-ci.com/blog/screenshot-testing-guide. Read via a search summary.
- [community lead] dev.to, "Visual regression testing: a practical guide for 2026", https://dev.to/grabbit/visual-regression-testing-a-practical-guide-for-2026-48nk. Read via a search summary.

## Evidence limits

These sources describe web testing. Studio capture determinism (lighting, particles, LOD) has not been tested.

## Next exercise

Capture baselines for Yellow Lantern Batman and the Inked Plate hero filter buttons with one script, run it twice without changes, and measure the noise between the two runs.
