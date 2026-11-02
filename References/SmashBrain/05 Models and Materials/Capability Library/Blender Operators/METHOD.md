---
title: "Blender operator archive — method and limitations"
date: 2026-10-17
tags: [blender-operators, method]
evidence: imported-unreviewed
implementation: false
---

# Method and limitations

Related: [Archive](INDEX.md) · [Provenance](LICENSE-AND-PROVENANCE.md)

The extraction ran the installed executable with `--background --factory-startup --disable-autoexec` and an original metadata reader. It enumerated `dir(bpy.ops)`, enumerated each namespace, obtained each operator's `get_rna_type()`, and read RNA identity and property metadata. It did not call any operator or `poll()`, load a user file, save a scene, create an authored object or contact the live Blender MCP session. Factory startup uses a separate process; its registered inventory can differ from a customized interactive session or another Blender version.

Eligibility is deliberately conservative. Explicitly undocumented descriptions are excluded from standalone cards. Descriptions shorter than four words are also excluded unless at least one parameter has a description of four words or more. Exclusions remain visible with actual descriptions and reasons. This is a retrieval-quality filter, not a claim that excluded operators are useless or unavailable. No target count overrides it.

The cards preserve exact descriptions, labels, numeric bounds, defaults, array dimensions, static enums and property flags where exposed. A blank description stays blank. `is_required`, `is_hidden`, `is_skip_save` and other property flags are captured properties; they are not a substitute for operator `bl_options`, undo behavior or context predicates. Numeric ranges are RNA constraints, not recommended settings. Pointer and collection properties link to genuine fixed types or macro operator properties when a corresponding local record exists.

Enum defaults are especially limited. Dynamic choices are not evaluated. Empty static lists and defaults that cannot be matched to preserved identifiers are flagged. `default_flag` is captured separately for enum flags. Native warnings are preserved in the log and warning record. A displayed empty string or set with unresolved metadata must not be copied into a script as a proven valid argument.

Every operator still needs an actual-context check before execution in an authorized task. Editor area, region, mode, active object, selection, editability and version can matter; this converter did not determine the full predicate for each operation. No cards claim that `poll()` passed, that invoking differs from executing in a tested way, or that an undo path works. Existing type/member references explain exposed interface contracts separately. Normal-speed visual review and Roblox import tests remain distinct evidence requirements.

Python declaration matches are found by parsing installed files without importing them. A literal `bl_idname` or matching `_OT_` class name locates a declaration candidate; it is not an audited inheritance or runtime dispatch map. Matched source files retain exact bytes and license notices. Native C/C++ declarations were not individually resolved in this pass. The pinned Blender source tree and prior provenance archive remain the source route.

The manifest records hashes, link checks and representative conversion comparisons. These checks establish conversion consistency only. No media was viewed, no production behavior was tested, and no new authored lessons about every listed operation were claimed.
