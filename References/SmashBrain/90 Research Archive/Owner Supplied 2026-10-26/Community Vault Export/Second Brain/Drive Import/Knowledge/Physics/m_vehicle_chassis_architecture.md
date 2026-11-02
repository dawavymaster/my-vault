> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-physics
source: "Google Drive folder 'aihivemind' (brain/physics), imported 2026-10-23, scrubbed"
---
# Vehicle Chassis Architecture (A-Chassis style)
Skills: [[skill_physics]] (+ [[skill_scripting_luau]] · [[skill_player_movement]])
Source: `lisphm/A-Chassis (Scripts/Initialize, Drive, Units, Plugins/*)`
- Layout: car Model with DriveSeat + Wheels (FL, FR, RL, RR) + Body; a `Tune` ModuleScript holds every number; server `Initialize` builds physics; client `Drive` LocalScript runs the sim.
- On sit (SeatWeld appears in DriveSeat.ChildAdded): `DriveSeat:SetNetworkOwner(player)` and clone the interface (Drive + plugins) into PlayerGui. On leave: zero torques, give parking brake, remove UI.
- Each wheel gets two motor HingeConstraints to the axle: `#AV` drives (AngularVelocity = speed limit * gear sign, MotorMaxTorque = engine torque * diff split), `#BV` brakes (AngularVelocity 0, MotorMaxTorque = brake force).
- Steering: another HingeConstraint with LimitsEnabled, Upper/LowerAngle = max steer, driven by Servo or AlignOrientation. Ackermann: inner wheel steers more (39 vs 36 deg).
- Suspension: SpringConstraint per wheel (Stiffness, Damping, FreeLength, Min/MaxLength = extension/compression limits) on a wishbone arm; sway bar = extra force resisting roll.
- Hidden weight brick sets total mass, weight distribution (front %) and low CG height; set wheel/arm parts light or massless so the brick dominates.
- Units: 1 stud = 0.28 m, 1 RMU = 21.952 kg. Convert real torque/force with these so real car specs feel right.
- Client loop on Heartbeat: read velocity of weight brick, update Inputs -> Steering -> Gear -> Engine -> WheelOutput; publish RPM/Gear/Speed to Value objects so gauge/sound plugins just read them.
- Plugin system: any script dropped in `Plugins` folder is cloned with the UI and reads `Car.Value` -> keeps core untouched.
- Auto-flip: if car up-vector Y < 0.1 for 3 s, enable AlignOrientation (or old BodyGyro) for 1 s.
- Simple alternative: VehicleSeat gives ThrottleFloat/SteerFloat + MaxSpeed/Torque/TurnSpeed; read the floats and drive your own hinges.
Related: [[m_chassis_engine_tune_model]] · [[e_assemblies_constraints_collisions]] · [[g_physics_props_constraints]]
Linked from: [[m_emergency_light_patterns]]
