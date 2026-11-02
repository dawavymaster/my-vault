---
title: "VFXForge identity and capability evidence matrix"
tags: [research, vfx, authoring-tools, ai-workflow]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# VFXForge identity and capability evidence matrix

Related: [Authoring tools index](INDEX.md) · [VFX Production Specialist](../../../14%20Studio%20Production/Agents/VFX%20Production%20Specialist.md)

## What has actually been identified
The relevant product is zilibobi's Roblox VFX Forge. The publisher's current website links to the same creator's GitHub presence, while the itch listing identifies zilibobi and describes a Roblox Studio plugin. The public runtime repository separately identifies itself as the plugin's Emit module. This chain resolves product identity; it does not collapse the editor plugin, a distribution package and the game's runtime into one version. Sources are listed below, and the matrix distinguishes their evidential roles.

A narrow read-only inspection on October 16, 2026 found `forge-v2.4.0-rc1.rbxm` in the known Roblox Plugins directory. It is 1,309,462 bytes, with modification time October 4 at 00:49:43 UTC. Its SHA-256 is `6787E3DB20E6ACD64447B1AC0566B9F3592DD5EA489F98348C34D5B7F2D2BA17`. These facts identify a local file for later comparison. They do not establish that Studio loaded it, that its filename describes its contents accurately, or that the place uses the matching runtime. No credential files, account storage or broad home directory scan were used.

## Verified capability and missing-evidence matrix
| Question | Evidence obtained | Status and missing evidence |
|---|---|---|
| Product and creator | Publisher site, distribution listing, linked creator repository | Identity corroborated |
| Local package | Exact filename, bytes, UTC modification and hash | File presence verified; active plugin unknown |
| Store package version | Itch page offers a package labeled v2.1.0 | Store listing only; not an installed-version answer |
| Public runtime | Repository package metadata says 2.4.0 at pinned commit f3faf4f | Upstream revision verified; local runtime unknown |
| Effect families | Publisher lists particles, beams, trails, meshes, flipbooks, paths, lightning, debris, spin, camera and screen effects | Advertised scope; each local feature needs confirmation |
| Curve editing | Creator docs describe normalized curves and distinct curve/effect presets | Documented workflow; current UI not operated |
| Runtime lifecycle | Public declarations expose initialization, emission, completion and clearing | Public interface evidence; signatures require local comparison |
| Scaled emission overload | Declaration and implementation differ on forwarding scale | Source discrepancy; do not promise working scale overload |
| Text prompt to finished effect | No such end-to-end feature established in consulted pages | Unverified, not a documented Forge capability |
| Current game compatibility | Historical vault audit describes a different runtime surface | Historical evidence only; current-code inspection still required |

## Why these distinctions matter
The older bootstrap's hardcoded version should not drive an automatic downgrade. A public repository can advance while a licensed editor package and an existing game's copied module remain unchanged. Similarly, a feature named on a sales page may require additional authoring data that a runtime cannot infer. The practical response is to select a concrete intended operation and verify that operation's prerequisites, rather than declaring the whole installation compatible after finding one matching name.

The next probe should be small and specific: in a separately authorized inspection, identify the intended place, its existing Forge startup owner and the module it actually requires; record a source hash and exported method names without initializing or replacing it. Compare that record against the pinned public interface. If toolbar version information is visible, retain it as a separate editor record. A screenshot of the toolbar cannot substitute for runtime source evidence, and a runtime hash cannot prove license activation or editor behavior.

For the owner, the useful conclusion is concrete: Forge is a real, identified authoring system with documented tools, and the local package still exists. Research can now explain its editing concepts accurately. Actual game support remains a per-feature question. This note records progress without pretending that a successful product search is an installed compatibility test.

## Source record

- [Publisher product page](https://zili.dev/forge) — Product identity and advertised effect families; text read.
- [Creator distribution listing](https://zilibobi.itch.io/vfx-forge) — Creator identity and listed v2.1.0 file; text read.
- [Pinned public package metadata](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/package.json) — Runtime version metadata read; not installed state.
- [Public runtime README](https://github.com/zilibobi/forge-vfx/blob/main/README.md) — Official runtime relationship established.

## Connected production questions

- [VFXForge capability verification without invented commands](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/VFXForge%20capability%20verification%20without%20invented%20commands.md) — Extends the earlier unresolved identity audit with dated evidence.
- [VFX bootstrap compatibility](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Tools/VFX%20bootstrap%20compatibility.md) — Preserves the distinction between an old bootstrap and the current package.
- [Forge runtime contracts and the scale overload discrepancy](Forge%20runtime%20contracts%20and%20the%20scale%20overload%20discrepancy.md) — Explains the specific public API mismatch.
- [A practical Forge curve authoring workflow](A%20practical%20Forge%20curve%20authoring%20workflow.md) — Uses verified authoring concepts without claiming an operated UI.

*Research only. No live application changes, installations, purchases, new effect generation or runtime tests were performed in this authoring-tools pass.*
