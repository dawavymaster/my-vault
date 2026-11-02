> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-physics
source: "Google Drive folder 'aihivemind' (brain/physics), imported 2026-10-23, scrubbed"
---
# Constraints: Hinged Door, Ferris Wheel, Elevator
Skills: [[skill_physics]] (+ [[skill_building_parts]])
Source: `roblox-docs/tutorials/building-a-hinged-door`, `roblox-docs/tutorials/building-a-ferris-wheel`, `roblox-docs/tutorials/creating-elevators`, `roblox-docs/tutorials/proximity-prompts`
- Constraints link two Attachments (Attachment0/1), one in each part.
- Hinge door: DoorAttachment on door edge, FrameAttachment on frame; align primary (yellow) axis vertical.
- Enable LimitsEnabled with LowerAngle -90 / UpperAngle 90 so door swings both ways but not fully.
- Ferris wheel: HingeConstraint ActuatorType Motor, AngularVelocity ~0.314, MotorMaxTorque inf; anchor supports, not the wheel.
- Elevator: PrismaticConstraint between TrackAttachment and PlatformAttachment; set UpperLimit/LowerLimit in studs.
- Servo actuator moves platform to target position; trigger with ProximityPrompt on platform.
- ProximityPrompt: ActionText (Interact/Pick Lock), ObjectText (Door), KeyboardKeyCode E, GamepadKeyCode ButtonX, HoldDuration, MaxActivationDistance ~4, RequiresLineOfSight.
- Parent prompt to an Attachment placed at the handle so the prompt appears there.
- HSP: hinged cabin doors + lockable gate with Hold prompt.
Related: [[f_core_scripting_patterns]] · [[lesson_cut_wall_openings]]
Used in: [[lesson_catalog_accessory_as_prop]] · [[lesson_lift_rebuild]] · [[lesson_match_log_rows]] · [[lesson_string_light_cord]]
Linked from: [[j_network_ownership_sleep_units]] · [[n_physics_ownership_rules]]
