---
title: Material interpretation diagnostic - session006
tags: [blender, diagnostic, material, evidence]
date: 2026-10-25
---
# Material interpretation diagnostic

Five synthetic renders executed in a disposable background Blender4.4.3 process. No Studio connection, installation, imported third-party asset or live-game change. The two16×16 PNGs were created locally as test data. Normal input: RGB128,128,255; roughness input: RGB128,128,128. Script, five saved scenes and images are preserved.

The root researcher inspected all five cases in the [comparison](comparison.jpg). The correct neutral-normal interpretation is visually close to the unmapped control. The sRGB normal case changes the plane's lighting. The sRGB roughness case narrows the visible highlight relative to Non-Color. [Metrics](metrics.json) are whole-image display-space8-bit RGB differences, not perceptual quality scores or GPU benchmarks. [Execution record](result.json) includes version, fixed settings and hashes. [Source script](material_lab006.py) reproduces the scene, but refuses to overwrite an existing result.

No normal-map seams, channel-inversion witness, destination material transfer, animation, audio, streaming or device performance were tested. Five renders are one small controlled experiment, not five production assets or general proof of mastery. Data interpretation was deliberately varied; physical geometry remained fixed within each comparison group.

Related: [Normal interpretation study](../07%20Neutral%20normal%20maps%20can%20become%20false%20surface%20direction.md), [Roughness study](../08%20Roughness%20data%20can%20change%20the%20apparent%20finish.md), [Modeling index](../INDEX.md).
