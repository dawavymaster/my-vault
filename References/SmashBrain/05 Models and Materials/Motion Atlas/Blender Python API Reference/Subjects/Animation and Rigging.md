---
title: "Blender API \u2014 Animation and Rigging"
tags: [index, blender-api]
---

# Animation and Rigging

[Archive index](../INDEX.md) · [All subject routes](INDEX.md)

Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.

| Type | Extracted class description | Own properties | Own functions |
|---|---|---|---|
| [Action](../Types/Action.md) | A collection of F-Curves for animation | 15 | 3 |
| [ActionChannelbag](../Types/ActionChannelbag.md) | Collection of animation channels, typically associated with an action slot | 4 | 0 |
| [ActionChannelbagFCurves](../Types/ActionChannelbagFCurves.md) | Collection of F-Curves for a specific action slot, on a specific strip | 0 | 4 |
| [ActionChannelbagGroups](../Types/ActionChannelbagGroups.md) | Collection of f-curve groups | 0 | 2 |
| [ActionChannelbags](../Types/ActionChannelbags.md) | For each action slot, a list of animation channels that are meant for that slot | 0 | 2 |
| [ActionConstraint](../Types/ActionConstraint.md) | Map an action to the transform axes of a bone | 16 | 0 |
| [ActionFCurves](../Types/ActionFCurves.md) | Collection of action F-Curves. Note that this is a legacy API that is unaware of action slots, and will only consider the F-Curves for this action's first slot | 0 | 4 |
| [ActionGroup](../Types/ActionGroup.md) | Groups of F-Curves | 11 | 0 |
| [ActionGroups](../Types/ActionGroups.md) | Collection of action groups | 0 | 2 |
| [ActionKeyframeStrip](../Types/ActionKeyframeStrip.md) | Strip with a set of F-Curves for each action slot | 1 | 2 |
| [ActionLayer](../Types/ActionLayer.md) | No class description exposed; documented members are available. | 2 | 0 |
| [ActionLayers](../Types/ActionLayers.md) | Collection of animation layers | 0 | 2 |
| [ActionPoseMarkers](../Types/ActionPoseMarkers.md) | Collection of timeline markers | 2 | 2 |
| [ActionSlot](../Types/ActionSlot.md) | Identifier for a set of channels in this Action, that can be used by a data-block to specify what it gets animated by | 8 | 2 |
| [ActionSlots](../Types/ActionSlots.md) | Collection of action slots | 1 | 2 |
| [ActionStrip](../Types/ActionStrip.md) | No class description exposed; documented members are available. | 1 | 0 |
| [ActionStrips](../Types/ActionStrips.md) | Collection of animation strips | 0 | 2 |
| [AnimData](../Types/AnimData.md) | Animation data for data-block | 14 | 2 |
| [AnimDataDrivers](../Types/AnimDataDrivers.md) | Collection of Driver F-Curves | 0 | 4 |
| [AnimViz](../Types/AnimViz.md) | Settings for the visualization of motion | 1 | 0 |
| [AnimVizMotionPaths](../Types/AnimVizMotionPaths.md) | Motion Path settings for animation visualization | 14 | 0 |
| [Armature](../Types/Armature.md) | Armature data-block containing a hierarchy of bones, usually used for rigging characters | 15 | 1 |
| [ArmatureBones](../Types/ArmatureBones.md) | Collection of armature bones | 1 | 0 |
| [ArmatureConstraint](../Types/ArmatureConstraint.md) | Applies transformations done by the Armature modifier | 4 | 0 |
| [ArmatureConstraintTargets](../Types/ArmatureConstraintTargets.md) | Collection of target bones and weights | 0 | 3 |
| [ArmatureEditBones](../Types/ArmatureEditBones.md) | Collection of armature edit bones | 1 | 2 |
| [ArmatureModifier](../Types/ArmatureModifier.md) | Armature deformation modifier | 7 | 0 |
| [Bone](../Types/Bone.md) | Bone in an Armature data-block | 54 | 4 |
| [BoneCollection](../Types/BoneCollection.md) | Bone collection in an Armature data-block | 13 | 2 |
| [BoneCollectionMemberships](../Types/BoneCollectionMemberships.md) | The Bone Collections that contain this Bone | 0 | 1 |
| [BoneCollections](../Types/BoneCollections.md) | The Bone Collections of this Armature | 4 | 3 |
| [BoneColor](../Types/BoneColor.md) | Theme color or custom color of a bone | 3 | 0 |
| [CameraSolverConstraint](../Types/CameraSolverConstraint.md) | Lock motion to the reconstructed camera movement | 2 | 0 |
| [ChildOfConstraint](../Types/ChildOfConstraint.md) | Create constraint-based parent-child relationship | 13 | 0 |
| [ClampToConstraint](../Types/ClampToConstraint.md) | Constrain an object's location to the nearest point along the target path | 3 | 0 |
| [Constraint](../Types/Constraint.md) | Constraint modifying the transformation of objects and bones | 15 | 0 |
| [CopyLocationConstraint](../Types/CopyLocationConstraint.md) | Copy the location of the target | 11 | 0 |
| [CopyRotationConstraint](../Types/CopyRotationConstraint.md) | Copy the rotation of the target | 11 | 0 |
| [CopyScaleConstraint](../Types/CopyScaleConstraint.md) | Copy the scale of the target | 9 | 0 |
| [CopyTransformsConstraint](../Types/CopyTransformsConstraint.md) | Copy all the transforms of the target | 6 | 0 |
| [DampedTrackConstraint](../Types/DampedTrackConstraint.md) | Point toward target by taking the shortest rotation path | 5 | 0 |
| [Driver](../Types/Driver.md) | Driver for the value of a setting based on an external value | 6 | 0 |
| [DriverTarget](../Types/DriverTarget.md) | Source of input values for driver variables | 11 | 0 |
| [DriverVariable](../Types/DriverVariable.md) | Variable from some source/target for driver relationship | 4 | 0 |
| [FCurve](../Types/FCurve.md) | F-Curve defining values of a period of time | 17 | 7 |
| [FCurveKeyframePoints](../Types/FCurveKeyframePoints.md) | Collection of keyframe points | 0 | 7 |
| [FCurveModifiers](../Types/FCurveModifiers.md) | Collection of F-Curve Modifiers | 1 | 2 |
| [FCurveSample](../Types/FCurveSample.md) | Sample point for F-Curve | 2 | 0 |
| [FloorConstraint](../Types/FloorConstraint.md) | Use the target object for location limitation | 5 | 0 |
| [FollowPathConstraint](../Types/FollowPathConstraint.md) | Lock motion to the target path | 8 | 0 |
| [FollowTrackConstraint](../Types/FollowTrackConstraint.md) | Lock motion to the target motion track | 9 | 0 |
| [IKParam](../Types/IKParam.md) | Base type for IK solver parameters | 1 | 0 |
| [Itasc](../Types/Itasc.md) | Parameters for the iTaSC IK solver | 14 | 0 |
| [Keyframe](../Types/Keyframe.md) | Bézier curve point with two handles defining a Keyframe on an F-Curve | 15 | 0 |
| [KeyingSet](../Types/KeyingSet.md) | Settings that should be keyframed together | 10 | 1 |
| [KeyingSetInfo](../Types/KeyingSetInfo.md) | Callback function defines for builtin Keying Sets | 4 | 3 |
| [KeyingSetPath](../Types/KeyingSetPath.md) | Path to a setting for use in a Keying Set | 11 | 0 |
| [KeyingSetPaths](../Types/KeyingSetPaths.md) | Collection of keying set paths | 2 | 3 |
| [KeyingSets](../Types/KeyingSets.md) | Scene keying sets | 2 | 1 |
| [KeyingSetsAll](../Types/KeyingSetsAll.md) | All available keying sets | 2 | 0 |
| [KinematicConstraint](../Types/KinematicConstraint.md) | Inverse Kinematics | 23 | 0 |
| [LimitDistanceConstraint](../Types/LimitDistanceConstraint.md) | Limit the distance from target object | 7 | 0 |
| [LimitLocationConstraint](../Types/LimitLocationConstraint.md) | Limit the location of the constrained object | 13 | 0 |
| [LimitRotationConstraint](../Types/LimitRotationConstraint.md) | Limit the rotation of the constrained object | 12 | 0 |
| [LimitScaleConstraint](../Types/LimitScaleConstraint.md) | Limit the scaling of the constrained object | 13 | 0 |
| [LockedTrackConstraint](../Types/LockedTrackConstraint.md) | Point toward the target along the track axis, while locking the other axis | 6 | 0 |
| [MaintainVolumeConstraint](../Types/MaintainVolumeConstraint.md) | Maintain a constant volume along a single scaling axis | 3 | 0 |
| [MotionPath](../Types/MotionPath.md) | Cache of the world-space positions of an element over a frame range | 11 | 0 |
| [MotionPathVert](../Types/MotionPathVert.md) | Cached location on path | 2 | 0 |
| [NlaStrip](../Types/NlaStrip.md) | A container referencing an existing Action | 35 | 0 |
| [NlaStripFCurves](../Types/NlaStripFCurves.md) | Collection of NLA strip F-Curves | 0 | 1 |
| [NlaStrips](../Types/NlaStrips.md) | Collection of NLA Strips | 0 | 2 |
| [NlaTrack](../Types/NlaTrack.md) | An animation layer containing Actions referenced as NLA strips | 8 | 0 |
| [NlaTracks](../Types/NlaTracks.md) | Collection of NLA Tracks | 1 | 2 |
| [ObjectSolverConstraint](../Types/ObjectSolverConstraint.md) | Lock motion to the reconstructed object movement | 5 | 0 |
| [PivotConstraint](../Types/PivotConstraint.md) | Rotate around a different point | 7 | 0 |
| [Pose](../Types/Pose.md) | A collection of pose channels, including settings for animating bones | 7 | 5 |
| [PoseBone](../Types/PoseBone.md) | Channel defining pose data for a bone in a Pose | 64 | 4 |
| [PoseBoneConstraints](../Types/PoseBoneConstraints.md) | Collection of pose bone constraints | 1 | 4 |
| [PythonConstraint](../Types/PythonConstraint.md) | Use Python script for constraint evaluation | 5 | 0 |
| [RigidBodyConstraint](../Types/RigidBodyConstraint.md) | Constraint influencing Objects inside Rigid Body Simulation | 52 | 0 |
| [ShrinkwrapConstraint](../Types/ShrinkwrapConstraint.md) | Create constraint-based shrinkwrap relationship | 12 | 0 |
| [SplineIKConstraint](../Types/SplineIKConstraint.md) | Align 'n' bones along a curve | 15 | 0 |
| [StretchToConstraint](../Types/StretchToConstraint.md) | Stretch to meet the target object | 13 | 0 |
| [TimelineMarker](../Types/TimelineMarker.md) | Marker for noting points in the timeline | 4 | 0 |
| [TimelineMarkers](../Types/TimelineMarkers.md) | Collection of timeline markers | 0 | 3 |
| [TrackToConstraint](../Types/TrackToConstraint.md) | Aim the constrained object toward the target | 7 | 0 |
| [TransformCacheConstraint](../Types/TransformCacheConstraint.md) | Look up transformation from an external file | 2 | 0 |
| [TransformConstraint](../Types/TransformConstraint.md) | Map transformations of the target to the object | 49 | 0 |
