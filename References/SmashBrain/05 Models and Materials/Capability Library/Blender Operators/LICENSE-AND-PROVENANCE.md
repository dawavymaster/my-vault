---
title: "Blender operators — license and provenance"
date: 2026-10-17
tags: [blender-operators, provenance, licensing]
implementation: false
license: GPL-3.0-or-later
---

# License and provenance

Related: [Archive](INDEX.md) · [Method](METHOD.md)

Metadata was obtained from installed Blender 4.4.3 build `802179c51ccc`, matching pinned upstream commit `802179c51ccc68b776e7a2fad23503b961577013`. The corresponding [official source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) is the version route. This is an independently rearranged reference archive, not an official Blender publication or endorsement.

Blender as a whole uses GPL version 3, with individual compatible source notices retained. The existing API archive preserves the matching source acquisition and license basis. This conversion and original wrapper/recipe are offered under GPL-3.0-or-later; original files retain their own notices. Do not relabel all component code as GPL. In particular, the bundled glTF importer/exporter source carries Apache-2.0 attribution to the glTF-Blender-IO authors. Its installed `__init__.py` matches the pinned official Blender source after CRLF-to-LF normalization only; raw byte hashes differ and both are recorded. The installed bytes and notice are preserved. The Apache license text is included alongside the GPL texts.

Attribution belongs to Blender Authors and the contributors named in upstream AUTHORS and each copied source file. Installed Python declaration files are copied byte-for-byte; most have expected pinned source URLs and local hashes, not individual remote verification. The source record distinguishes this from the glTF comparison. This subset is not a complete buildable Blender distribution. No Blender Manual Creative Commons license is applied to API implementation metadata.

- [GNU GPL version 3](Licenses/GPL3-license.txt)
- [GNU GPL version 2](Licenses/GPL-license.txt)
- [Apache License 2.0](Licenses/Apache-2.0.txt)
- [AUTHORS](Licenses/AUTHORS)
- [COPYING](Licenses/COPYING)
- [Upstream README](Licenses/README.md.txt)
- [Source provenance and hashes](Records/source-provenance.json)
- [Python declaration matches](Records/python-source-matches.json)
- [Exact installed snapshot](Records/operator-snapshot.json)

Descriptions and parameter metadata were preserved without claiming original authorship. Namespace routing, evidence labels and limitations are this conversion's additions. Source files were never executed by the converter. Individual expected documentation endpoints were not HTTP-verified; installed introspection is the evidence source.
