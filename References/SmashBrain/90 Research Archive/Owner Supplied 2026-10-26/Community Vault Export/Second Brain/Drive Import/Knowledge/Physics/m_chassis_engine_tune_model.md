> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-physics
source: "Google Drive folder 'aihivemind' (brain/physics), imported 2026-10-23, scrubbed"
---
# Chassis Engine and Steering Tune Model
Skills: [[skill_physics]] (+ [[skill_game_design]])
Source: `lisphm/A-Chassis (Scripts/A-Chassis Tune.luau, Drive.luau)`
- Torque curve from 3 points: idle (1000 rpm, 315), peak (2500, 390), redline (7500, 160) with curve-shape exponents between them. Exponential blend: `clamp(M - ((q-n)/(b^p-b^m)*(b^x-b^m)+n), 0, M)`.
- Extras stack on top: turbo boost (PSI * torque per PSI, spools with lag up 0.3/down 0.06), supercharger (instant, curve to redline), VTEC-like bump at an rpm, optional HP cap.
- Electric mode: flat torque until transition rpm, then decays to redline; no gears feel.
- Inputs are ramped, not instant: throttle +0.05/tick, release -0.2/tick, brake similar. Smooth input = stable physics and nice feel on keyboard.
- Steering speed and max angle decay with speed (e.g. to 25% at 260 km/h) so cars do not flip at high speed. Return-to-center speed is separate.
- Countersteer assist: when sliding sideways past a threshold, auto add opposite steer (CSAmt %).
- Rev limiter: bounce RPM down by ~200 at redline; flywheel value trades response vs stable RPM.
- Suspension tune in real units (kgf/mm, kN*s/m) converted: Roblox stiffness = value * 447.18, damping = value * 45.6.
- Keep a tune file per vehicle; designers edit numbers, never the drive code. Good for HSP ranger truck: low top speed, soft springs, strong brakes.
Related: [[m_vehicle_chassis_architecture]] · [[h_virtual_economy_balancing]]
