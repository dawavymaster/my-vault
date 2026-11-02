---
title: "Read the Blender API without mistaking metadata for a working scene"
tags: [blender-api, workflow, validation]
license: GPL-3.0-or-later
---

# Read the Blender API without mistaking metadata for a working scene

[Archive index](INDEX.md) · [Animation and rigging route](Subjects/Animation%20and%20Rigging.md) · [Source and license](LICENSE-AND-PROVENANCE.md)

Use this reference to answer a narrow implementation question, then test that answer in the environment where it must work. A long list of properties does not train an animation model, establish scene quality or prove that an exported R6 animation is physically readable. It makes the actual tool interface retrievable so the author can stop inventing API names and types.

## Start from the object you actually have

Choose the type that owns the data. For example, an [Object](Types/Object.md), its [Mesh](Types/Mesh.md), its [Armature](Types/Armature.md), and a [PoseBone](Types/PoseBone.md) describe different layers of a scene. Follow the referenced-type links rather than assuming that similarly named properties belong to the same object. A collection property also has a collection interface; follow that type before guessing that assignment, append, creation or removal behaves like a Python list.

The `own properties` and `own functions` sections show additional member identifiers compared with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor. The inherited route lists point to the owner of inherited metadata. A missing own member does not mean the member is unavailable, and a missing RNA base does not mean there is no Python base behavior. Python-defined convenience methods and `bpy_struct` details are not fully captured here. Consult the exact source or official page when that layer matters.

Each parameter is listed in RNA order with its flags. Output-marked parameters represent results. The archive deliberately avoids constructing a pretend Python signature from incomplete metadata; a keyword-only convention, omitted default or context requirement must not be invented to make a snippet look complete. If a type or parameter cannot be resolved, the page links an external reference route and states that it was not archived as a standalone note.

## Read ranges and enums conservatively

Hard limits, soft limits, defaults, units and subtype fields are copied as metadata. They are not project-specific recommendations. A very large allowable number is not an animation budget or an appropriate camera value. The meaning of a property remains in its own description and the actual object/context. Preserve that context when converting a record into a prompt.

Static enum items can be incomplete when Blender normally produces items dynamically from a scene or context. This extraction used a factory-startup background process, so add-ons and user data were intentionally absent. The [warning record](Records/introspection-warnings.json) contains 29 distinct unmapped enum warnings from that process. A raw empty result with such a warning is not a known valid choice. The pages flag those returns rather than fabricating a replacement. Inspect the relevant running context in a future authorized implementation task.

Read-only and animatable flags are likewise evidence about the exposed property, not proof that an arbitrary assignment or key insertion will succeed. Linked data, evaluated objects, edit modes, ownership, context and application state can matter. A copied flag should not erase a more specific warning in the source documentation. This archive does not test these conditions.

## Animation-specific retrieval

For an animation automation task, retrieve [Action](Types/Action.md), [ActionSlot](Types/ActionSlot.md), [ActionChannelbag](Types/ActionChannelbag.md), [FCurve](Types/FCurve.md) and [Keyframe](Types/Keyframe.md) as needed. The extracted [ActionFCurves](Types/ActionFCurves.md) description explicitly identifies a legacy interface limited to the action's first slot. Do not take an old single-slot example and silently assume that it covers every 4.4 action arrangement. This warning comes from the installed API metadata; a complete migration recipe is not claimed here.

Separately define what the scene must communicate: support changes, grounded versus airborne phases, contact, recovery, body silhouette and camera readability. The existence of a keyframe interpolation enum does not decide those artistic requirements. An automated curve edit can remain technically valid while making a foot slide or a shoulder twitch. Evaluate the authored source motion, export and actual game result separately under the project's reference-first acceptance workflow.

For SMASH, the rig contract remains rigid R6. Do not create a human knee, ankle, wrist or elbow solution merely because Blender has a richer armature API. The exported target has to support the chosen structure. Preserve approved locomotion and the current UI. All forced opponent movement and equivalent control denial remain G-only; Blender's ability to animate another object is not gameplay authorization.

## A useful validation ladder

First, record the target executable version and the type/member names actually used. Second, state the intended input data, ownership and cleanup conditions. Third, use a disposable isolated fixture to verify the necessary API behavior when implementation is authorized. Fourth, inspect the resulting scene rather than accepting a successful return code as visual proof. Finally, check the exported candidate and the actual destination separately.

For a materials or VFX workflow, Blender nodes can author textures, previews and solid props, but they do not turn into equivalent Roblox effects automatically. The project's current non-mesh spatial VFX requirement remains a Roblox-side design constraint. For export, verify what the selected format and importer actually preserve. No importer compatibility or texture fidelity was tested while building this archive.

Report four statuses explicitly: reference imported, selected source read, fixture behavior tested, and production artifact accepted. This archive supplies the first status broadly and a limited conversion review of representative pages. Its extraction script ran successfully in isolation, which tests the extractor's access to metadata—not an animation, a tool, a game or a finished visual result.
