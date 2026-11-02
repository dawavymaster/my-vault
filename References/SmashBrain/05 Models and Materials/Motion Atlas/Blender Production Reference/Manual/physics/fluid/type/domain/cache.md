---
title: "Cache"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/domain/cache.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/cache.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/cache.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Cache

Section anchor. ^rst-009bc64b4e35e408

**UI reference**
:Panel:     **Physics → Fluid → Cache**
:Type:      Domain
The *Cache* panel is used to [Bake](../../../../glossary/index.md#^rst-0770d7490cacf460) the fluid simulation and stores the outcome of
a simulation so it does not need to be recalculated.

Baking takes a **lot** of compute power (hence time). Depending on the scene, it is recommended
to allocate enough time for the baking process.

If the mesh has modifiers, the rendering settings are used for exporting the mesh to the fluid solver.
Depending on the setting, calculation times and memory use might exponentially increase. For example,
when using a moving mesh with *Subdivision Surface* as an obstacle, it might help to decrease simulation
time by switching it off, or to a low subdivision level. When the setup/rig is correct, you can always
increase settings to yield a more realistic result.

**Note**
Fluid simulations use their own cache. All other physics simulations make use of
the [General Baking](../../../baking.md) operators.

Reference anchor: `bpy.types.FluidDomainSettings.cache_directory`. ^rst-6604584337b9c27b

**Cache Directory**
Directory to store baked simulation files in. Inside this directory each simulation type
(i.e. mesh, particles, noise) will have its own directory containing the simulation data.

Reference anchor: `bpy.types.FluidDomainSettings.cache_frame_start`. ^rst-38aa6ee285f8402a

**Frame Start**
The simulation starts on this frame, and this is the first one that is baked.

Reference anchor: `bpy.types.FluidDomainSettings.cache_frame_end`. ^rst-0846d35521e4de5f

**End**
The simulation ends on this frame, and this is the last one to be baked.

**Note**
The simulation is only calculated for positive frames between the *Start* and *End* frames
of the *Cache* panel. So if you want a simulation that is longer than the default frame range
you have to change the *End* frame.

Reference anchor: `bpy.types.FluidDomainSettings.cache_frame_offset`. ^rst-77486c489aef0f82

**Offset**
Frame offset that is used when loading the simulation from the cache.
It is not considered when baking the simulation, only when loading it.

Reference anchor: `bpy.types.FluidDomainSettings.cache_type`. ^rst-6b6a935cb36643e4

**Type**
The type of the cache determines how the cache can be baked.

**:Replay:**
The cache will be baked as the simulation is being played in the viewport.
**:Modular:**
The cache will be baked step by step: The bake operators for this type are spread across various panels within
the domain settings (e.g. the bake tool for the mesh can be found in the Mesh panel).
**:All:**
The cache will be baked with a single tool. All selected settings will be considered during this bake.
The bake tool for this type can be found in the Cache panel.

**Important**
"Replay" only works when the [Playback Sync mode](../../../../animation/animation_editors.md#^rst-80f83de06e5034e0) is set to "Play Every Frame".
If you need to use "Frame Dropping" or "Sync to Audio", consider using the "Modular" or "All" options below.

Reference anchor: `bpy.types.FluidDomainSettings.cache_resumable`. ^rst-ce12d668e169ec75

**Resumable**
Extra data will be saved so that you can resumed baking after pausing. Since more data will be written
to drive it is recommended to avoid enabling this option when baking at high resolutions.

Reference anchor: `bpy.ops.fluid.bake_all`. ^rst-c2b8cb6367386377

Reference anchor: `bpy.ops.fluid.free_all`. ^rst-af1c42620bdbbeb1

**Bake All, Free All**
This option is only available when using the [Final](cache.md#^rst-6b6a935cb36643e4) cache type.
*Bake All* will run the simulation considering all parameters from
the settings (i.e. it will bake all steps that can be baked individually with
the [Modular](cache.md#^rst-6b6a935cb36643e4) cache type at once).

The progress will be displayed in the status bar. Pressing **Esc** will abort the simulation.

Once the simulation has been baked, the cache can be deleted by pressing *Free All*.
It is not possible to pause or resume a *Bake All* process as
only the most essential cache files are stored on drive.

## Volumetric Data

Section anchor. ^rst-2ce6729898bdec77

Reference anchor: `bpy.types.FluidDomainSettings.cache_data_format`. ^rst-6d43bc5ad5b65cae

**Format**
File format for volume based simulation data (i.e. grids and particles).

**:Uni Cache:**
Blender's own caching format with some compression.
Each simulation object is stored in its own `.uni` cache file.
**:OpenVDB:**
Advanced and efficient storage format.
All simulation objects (i.e. grids and particles) are stored in a single `.vdb` file per frame.

Reference anchor: `bpy.types.FluidDomainSettings.openvdb_cache_compress_type`. ^rst-9bf811243815cb8f

**Compression **OpenVDB Only****
Compression method that is used when writing OpenVDB cache files.

**:Zip:**
Cache files will be written with `Zip` compression. Effective but slower than `Blosc`.
**:Blosc:**
Cache files will be written with `Blosc` compression. Multi-threaded compression,
similar in size and quality to `Zip` compression.
**:None:**
Cache files will be written without any compression.

Reference anchor: `bpy.types.FluidDomainSettings.openvdb_data_depth`. ^rst-5da8adcedd3aba12

**Precision **OpenVDB Only****
Precision level that is used when writing OpenVDB cache files.

**:Full:**
Volumetric data (e.g. grids, particles) will be written with full precision (32-bit).
**:Half:**
Volumetric data (e.g. grids, particles) will be written with half precision (16-bit).
**:Mini:**
Volumetric data (e.g. grids, particles) will be written with mini float precision (8-bit) where possible.
For cache data where this is not possible, 16-bit floats will be used instead.

Reference anchor: `bpy.types.FluidDomainSettings.cache_mesh_format`. ^rst-1369695cbf61c624

**Meshes **Liquids Only****
File format for the mesh cache files.

Binary Object: Mesh data files with some compression.
Object: Simple, standard data format for mesh data.

Reference anchor: `bpy.types.FluidDomainSettings.export_manta_script`. ^rst-e1a2acfa8e3109cb

**Export Mantaflow Script**
Export the simulation as a standalone Mantaflow script when baking the scene (exported on "Bake Data").
Usually, only developers and advanced users who know how to use the Mantaflow GUI will
make use of this functionality. Use a [Debug Value](../../../../advanced/operators.md#^rst-52ece85c7aaf4a4a) of `3001` to enable.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/cache.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/domain/cache.html)
