---
title: "Blender API archive — license and provenance"
tags: [blender-api, provenance, licensing]
license: GPL-3.0-or-later
---

# Blender API archive — license and provenance

[Archive index](INDEX.md) · [Generation recipe](Recipe/README.md)

This archive does **not** assume that the Blender Manual's Creative Commons license covers Blender's Python API implementation. The source revision and its own notices were inspected before substantial conversion.

## Exact source and permission basis

The installed executable reports Blender 4.4.3, build `802179c51ccc`. The official `v4.4.3` tag resolves to full commit **`802179c51ccc68b776e7a2fad23503b961577013`**, matching that build. The [pinned official source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) is the corresponding upstream version.

The revision's [README](Sources/README.md.txt) states that Blender as a whole is GPL version 3 and that individual files can carry compatible licenses. Its [COPYING](Licenses/COPYING) points to the GPL license text. Relevant individual files, including [RNA object definitions](Sources/source/blender/makesrna/intern/rna_object.cc), [RNA action definitions](Sources/source/blender/makesrna/intern/rna_action.cc), and the [official API documentation generator](Sources/doc/python_api/sphinx_doc_gen.py), carry **GPL-2.0-or-later** SPDX notices. Those are the basis for reusing their exposed documentation under a later GPL version; the manual license was not used.

The rearranged RNA reference and this conversion's original wrapper text/recipe are offered under **GPL-3.0-or-later**. Attribution remains **Blender Authors and the contributors identified in the preserved source files and upstream AUTHORS**. This conversion is an independently generated local archive, not an official Blender publication or an endorsement.

Full license texts and attribution are preserved:

- [GNU GPL version 3](Licenses/GPL3-license.txt)
- [GNU GPL version 2](Licenses/GPL-license.txt), retained for the upstream file notices
- [Upstream AUTHORS](Licenses/AUTHORS)
- [Upstream COPYING](Licenses/COPYING)
- [Upstream README](Licenses/README.md.txt)

Do not relabel the preserved original source files. Their exact notices remain authoritative for those files. For example, the [mathutils noise source](Sources/source/blender/python/mathutils/mathutils_noise.cc) contains a GPL header and a BSD-3-Clause notice for its embedded random-number implementation; both remain intact. That source file is retained as provenance, not presented as a newly authored code sample or a tested SMASH component.

## What changed

The type references are a format conversion and structural reorganization. An original script reads the installed type's RNA identity, description, properties, static enums, function descriptions and parameter metadata. Another original script renders that data to Markdown, adds version/status fields and creates links from actual base-type and typed-member relationships. Source prose is not silently rewritten into claimed personal research. Inherited member bodies are routed to their defining type instead of copied into every child.

Class pages with no own properties or functions were excluded from standalone rendering. Blank descriptions remain blank with an explicit notice. No missing descriptions, behavior promises or generic filler were invented. Ambiguous metadata warnings remain recorded. The type-level `source_url` points to the expected official 4.4 API route, while the evidence field correctly identifies installed metadata extraction rather than web-page reading.

## Corresponding materials retained

The complete raw metadata used by the renderer is in [rna-snapshot.json](Records/rna-snapshot.json). The [recipe directory](Recipe/README.md) contains the actual extraction, source acquisition, rendering and auditing scripts. The [source acquisition record](Records/source-acquisition.json) gives every retrieved file's original URL, upstream Git blob hash, SHA-256 and local path.

The source subset includes textual files from `source/blender/makesrna`, `source/blender/python`, `doc/python_api`, the `bpy_types.py` and `rna_info.py` helpers, plus attribution and licenses. Raw upstream Markdown files retain identical bytes under `.md.txt` names so their repository-relative links are not misinterpreted as vault notes. Original filenames and paths remain in the acquisition receipt. This is not the complete Blender source tree or a buildable Blender distribution. The exact complete upstream revision remains linked above. No logo, texture pack, model pack or executable installation was added.

Every source file's Git blob hash was checked against the official repository tree, and every copied license file is checked byte-for-byte against its source copy by the archive audit. These checks establish acquisition consistency. They do not determine whether every function is correctly used in a future script, and they do not change any licenses on existing unrelated vault content.
