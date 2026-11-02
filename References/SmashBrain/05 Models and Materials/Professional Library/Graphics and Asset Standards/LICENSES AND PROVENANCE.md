---
title: "Graphics Library Licenses and Provenance"
tags: ["graphics-reference", "sources", "licenses"]
date: 2026-10-24
type: provenance
---

# Graphics Library Licenses and Provenance

This compilation includes licensed upstream material and separately identified original production guidance. It is an unofficial adaptation; Khronos, the original authors and publishers do not endorse SmashBrain or these conversions.

## Pinned sources

- Vulkan-Docs: [a8b088a3fae12c8575407ea90c7c09bd653db923](https://github.com/KhronosGroup/Vulkan-Docs/commit/a8b088a3fae12c8575407ea90c7c09bd653db923).
- OpenGL-Refpages: [4bdf67a73d040f79bd7b087f5c1e588809e1f329](https://github.com/KhronosGroup/OpenGL-Refpages/commit/4bdf67a73d040f79bd7b087f5c1e588809e1f329).
- glTF: [7cee0fcddd5730e90d488bfb5aa2e52171483dde](https://github.com/KhronosGroup/glTF/commit/7cee0fcddd5730e90d488bfb5aa2e52171483dde).

Vulkan source specification/reference material and glTF2 core source markup are CC-BY-4.0 under the upstream LICENSE and COPYING files. Registry-hosted ratified outputs have different terms; those outputs were not imported. The glTF1 and extension documentation was excluded.

OpenGL reference pages retain their individual copyright notices and were admitted only when the page expressly identifies Open Publication License1.0 or SGI Free SoftwareB with its Khronos-hosted license link. One inconsistent notice was excluded. No optional OPL restriction was identified in the admitted page notices. The compilation acknowledges the original Khronos, SGI, 3Dlabs and Addison-Wesley notices wherever applicable.

## License records

- [CC-BY-4.0.txt](Records/Licenses/CC-BY-4.0.txt)
- [glTF-COPYING.adoc](Records/Licenses/glTF-COPYING.adoc)
- [glTF-LICENSE.adoc](Records/Licenses/glTF-LICENSE.adoc)
- [OpenGL-README.adoc](Records/Licenses/OpenGL-README.adoc)
- [OPUBL-1.0.txt](Records/Licenses/OPUBL-1.0.txt)
- [SGI-B-2.0.txt](Records/Licenses/SGI-B-2.0.txt)
- [Vulkan-COPYING.adoc](Records/Licenses/Vulkan-COPYING.adoc)
- [Vulkan-LICENSE.adoc](Records/Licenses/Vulkan-LICENSE.adoc)

The OPL text is retained from the SPDX license-list mirror after the original opencontent host returned403. The license itself allows its use by reference; upstream page notices remain in each adaptation. Modifications are attributed to Codex for SmashBrain and dated2026-10-24.

## Conversion and scope

Vulkan upstream scripts generated API declarations, implicit validity and reference sources from the pinned registry. Existing Blender-bundled pyparsing was used read-only; a process-local compatibility alias maps DelimitedList to its existing delimitedList function. Nothing was installed. Source files were not patched. A local converter expands includes and tags, selects Vulkan core and documented Vulkan extensions, converts common markup and links available peer entries. This documentation selection does not assert device support. Three entries with unresolved generated synchronization includes were excluded.

OpenGL DocBook entries were converted as whole pages, including parameters, narrative, errors, examples where present, tables and copyright. XInclude version and format tables were expanded where their exact local paths and selectors were understood. Unknown XML symbol names remain explicit rather than guessed. Math and table conversion is mechanical and should be checked against the pinned original for implementation-sensitive details. Older desktop/ES sets were not imported; ES3 scopes already represented by the latest desktop entry were excluded. This reduces duplication and is not a claim that desktop and ES semantics are identical.

glTF core sections retain natural author headings, not per-property fragments. Technical sections below150prose words, credits and a section requiring an unexpanded source include were excluded. Figure locations remain references to the original document; this written corpus does not download an asset pack.

## Quality filters and review boundary

Each admitted reference has at least150parsed prose words. Vulkan entries also require at least60words of authored explanatory text before generated validity, and OpenGL descriptions require at least50words. Flags-only aliases, constants, scalar/macro categories and duplicate bodies are excluded. Counts are post-filter and are not claims about individually mastered topics.

Manual comparison sampled VkSamplerCreateInfo, glBlendFunc, glTexImage2D, glTF Materials and glTF Animations; the original glTF camera/geometry/texture passages and license bodies were also read. Sampling found tag-include, interval-notation and table-expansion issues, which were repaired before final validation. This is not exhaustive semantic validation of every converted page. No new film/video/audio was reviewed, no renderer was executed and no game behavior was tested.

Related: [Library guide](INDEX.md), [Production studies](Production%20Studies/INDEX.md), [Manifest](Records/manifest.json).
