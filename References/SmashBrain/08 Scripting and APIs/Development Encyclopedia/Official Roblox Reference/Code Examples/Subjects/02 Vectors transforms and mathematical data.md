---
title: "02 Vectors transforms and mathematical data"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 02 Vectors transforms and mathematical data

Read for coordinate spaces, rotations, color/number sequences and value construction. Mathematical examples do not establish the coordinate convention of the live game.

These are imported documentation fragments, not reviewed implementations. Declare units and local/world space; test identity, zero, near-degenerate and discontinuous cases in an authorized fixture.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

## Context groups

93 unique files are reachable through 98 source occurrences in 16 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### reference/engine/datatypes/Axes.md

[Read the containing document](../../Documents/reference/engine/datatypes/Axes.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/da/axes--dafe320eb2347d0fe729.luau) · [all provenance](../Snippets/da/axes--dafe320eb2347d0fe729.provenance.json) — Axes
- [Fence 2 — 9 lines](../Snippets/f6/axes--f67d435e8d8037bcafe5.luau) · [all provenance](../Snippets/f6/axes--f67d435e8d8037bcafe5.provenance.json) — Axes.new

### reference/engine/datatypes/BrickColor.md

[Read the containing document](../../Documents/reference/engine/datatypes/BrickColor.md) before combining or changing these fragments.

- [Fence 1 — 17 lines](../Snippets/83/brickcolor--8398c9811e0a8ecfbab1.luau) · [all provenance](../Snippets/83/brickcolor--8398c9811e0a8ecfbab1.provenance.json) — BrickColor

### reference/engine/datatypes/CFrame.md

[Read the containing document](../../Documents/reference/engine/datatypes/CFrame.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/54/cframe--54e4e6dce4f25488641e.luau) · [all provenance](../Snippets/54/cframe--54e4e6dce4f25488641e.provenance.json) — CFrame
- [Fence 2 — 5 lines](../Snippets/99/cframe--992d5a70c428762e483c.luau) · [all provenance](../Snippets/99/cframe--992d5a70c428762e483c.provenance.json) — CFrame.fromRotationBetweenVectors
- [Fence 3 — 6 lines](../Snippets/41/cframe--41f6c87e5e1c1816f729.luau) · [all provenance](../Snippets/41/cframe--41f6c87e5e1c1816f729.provenance.json) — CFrame.fromEulerAngles
- [Fence 4 — 6 lines](../Snippets/41/cframe--41f6c87e5e1c1816f729.luau) · [all provenance](../Snippets/41/cframe--41f6c87e5e1c1816f729.provenance.json) — CFrame.fromEulerAnglesXYZ
- [Fence 5 — 6 lines](../Snippets/e3/cframe--e348aafdb59783ba5f63.luau) · [all provenance](../Snippets/e3/cframe--e348aafdb59783ba5f63.provenance.json) — CFrame.fromEulerAnglesYXZ
- [Fence 6 — 2 lines](../Snippets/3b/cframe--3bab764703d9669b22c7.luau) · [all provenance](../Snippets/3b/cframe--3bab764703d9669b22c7.provenance.json) — CFrame.fromAxisAngle
- [Fence 7 — 6 lines](../Snippets/2b/cframe--2b23232d277f87a988e7.luau) · [all provenance](../Snippets/2b/cframe--2b23232d277f87a988e7.provenance.json) — CFrame.LookVector
- [Fence 8 — 6 lines](../Snippets/ad/cframe--adad57acc6fa1c973bc3.luau) · [all provenance](../Snippets/ad/cframe--adad57acc6fa1c973bc3.provenance.json) — CFrame.RightVector
- [Fence 9 — 6 lines](../Snippets/66/cframe--66f51f387ecb066008bc.luau) · [all provenance](../Snippets/66/cframe--66f51f387ecb066008bc.provenance.json) — CFrame.UpVector
- [Fence 10 — 6 lines](../Snippets/58/cframe--58e191a60a09fefe7b74.luau) · [all provenance](../Snippets/58/cframe--58e191a60a09fefe7b74.provenance.json) — CFrame.XVector
- [Fence 11 — 6 lines](../Snippets/14/cframe--148bb748c27ae06ab0ec.luau) · [all provenance](../Snippets/14/cframe--148bb748c27ae06ab0ec.provenance.json) — CFrame.YVector
- [Fence 12 — 6 lines](../Snippets/b8/cframe--b8f790fc1b70927422ac.luau) · [all provenance](../Snippets/b8/cframe--b8f790fc1b70927422ac.provenance.json) — CFrame.ZVector
- [Fence 13 — 6 lines](../Snippets/68/cframe--6866489fcdc0a41eeaa3.luau) · [all provenance](../Snippets/68/cframe--6866489fcdc0a41eeaa3.provenance.json) — CFrame:ToWorldSpace
- [Fence 14 — 6 lines](../Snippets/18/cframe--1823f4fc590eb5aff62b.luau) · [all provenance](../Snippets/18/cframe--1823f4fc590eb5aff62b.provenance.json) — CFrame:PointToWorldSpace
- [Fence 15 — 2 lines](../Snippets/c9/cframe--c9966d75c724e3f47f21.luau) · [all provenance](../Snippets/c9/cframe--c9966d75c724e3f47f21.provenance.json) — CFrame:GetComponents

### reference/engine/datatypes/Color3.md

[Read the containing document](../../Documents/reference/engine/datatypes/Color3.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/31/color3--3142bad15a3ce94dd3ae.luau) · [all provenance](../Snippets/31/color3--3142bad15a3ce94dd3ae.provenance.json) — Color3.new
- [Fence 2 — 3 lines](../Snippets/02/color3--02bc1928083ddd68fdd2.luau) · [all provenance](../Snippets/02/color3--02bc1928083ddd68fdd2.provenance.json) — Color3.fromRGB
- [Fence 3 — 3 lines](../Snippets/2a/color3--2a20381ce60ab956ded5.luau) · [all provenance](../Snippets/2a/color3--2a20381ce60ab956ded5.provenance.json) — Color3.fromHSV
- [Fence 4 — 4 lines](../Snippets/7a/color3--7aa3bbb9e1a5f2a71984.luau) · [all provenance](../Snippets/7a/color3--7aa3bbb9e1a5f2a71984.provenance.json) — Color3.fromHex
- [Fence 5 — 11 lines](../Snippets/21/color3--21fdafc2200972875f61.luau) · [all provenance](../Snippets/21/color3--21fdafc2200972875f61.provenance.json) — Color3:Lerp
- [Fence 6 — 8 lines](../Snippets/e7/color3--e7bbdc9556a547f32c8b.luau) · [all provenance](../Snippets/e7/color3--e7bbdc9556a547f32c8b.provenance.json) — Color3:ToHSV
- [Fence 7 — 8 lines](../Snippets/42/color3--42c04d3821d9104f2561.luau) · [all provenance](../Snippets/42/color3--42c04d3821d9104f2561.provenance.json) — Color3:ToHex

### reference/engine/datatypes/ColorSequence.md

[Read the containing document](../../Documents/reference/engine/datatypes/ColorSequence.md) before combining or changing these fragments.

- [Fence 1 — 32 lines](../Snippets/2d/colorsequence--2d3c050525245c863329.luau) · [all provenance](../Snippets/2d/colorsequence--2d3c050525245c863329.provenance.json) — Evaluation
- [Fence 2 — 6 lines](../Snippets/3a/colorsequence--3a0c8641688d9fab886d.luau) · [all provenance](../Snippets/3a/colorsequence--3a0c8641688d9fab886d.provenance.json) — ColorSequence.new
- [Fence 3 — 6 lines](../Snippets/81/colorsequence--816b398c6e23f046b21a.luau) · [all provenance](../Snippets/81/colorsequence--816b398c6e23f046b21a.provenance.json) — ColorSequence.new
- [Fence 4 — 9 lines](../Snippets/37/colorsequence--3752f3d6bf407ad64d74.luau) · [all provenance](../Snippets/37/colorsequence--3752f3d6bf407ad64d74.provenance.json) — ColorSequence.new

### reference/engine/datatypes/ColorSequenceKeypoint.md

[Read the containing document](../../Documents/reference/engine/datatypes/ColorSequenceKeypoint.md) before combining or changing these fragments.

- [Fence 1 — 6 lines](../Snippets/a1/colorsequencekeypoint--a19930275400a6a16e06.luau) · [all provenance](../Snippets/a1/colorsequencekeypoint--a19930275400a6a16e06.provenance.json) — ColorSequenceKeypoint

### reference/engine/datatypes/DateTime.md

[Read the containing document](../../Documents/reference/engine/datatypes/DateTime.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/5b/datetime--5b88d5e7871b9c4c5d43.luau) · [all provenance](../Snippets/5b/datetime--5b88d5e7871b9c4c5d43.provenance.json) — String Format
- [Fence 2 — 4 lines](../Snippets/f4/datetime--f4ee2593ef5a654893c7.luau) · [all provenance](../Snippets/f4/datetime--f4ee2593ef5a654893c7.provenance.json) — DateTime:FormatUniversalTime
- [Fence 3 — 4 lines](../Snippets/3b/datetime--3b319d6c601c0dcbd12b.luau) · [all provenance](../Snippets/3b/datetime--3b319d6c601c0dcbd12b.provenance.json) — DateTime:FormatLocalTime

### reference/engine/datatypes/Faces.md

[Read the containing document](../../Documents/reference/engine/datatypes/Faces.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/09/faces--09c3b4c4600a20971d90.luau) · [all provenance](../Snippets/09/faces--09c3b4c4600a20971d90.provenance.json) — Faces

### reference/engine/datatypes/NumberSequence.md

[Read the containing document](../../Documents/reference/engine/datatypes/NumberSequence.md) before combining or changing these fragments.

- [Fence 1 — 28 lines](../Snippets/e4/numbersequence--e426e3ede4afdefc89db.luau) · [all provenance](../Snippets/e4/numbersequence--e426e3ede4afdefc89db.provenance.json) — Evaluation
- [Fence 2 — 6 lines](../Snippets/3e/numbersequence--3e8588f087a747e965dc.luau) · [all provenance](../Snippets/3e/numbersequence--3e8588f087a747e965dc.provenance.json) — NumberSequence.new
- [Fence 3 — 6 lines](../Snippets/18/numbersequence--185b146a5fc33b1ab44f.luau) · [all provenance](../Snippets/18/numbersequence--185b146a5fc33b1ab44f.provenance.json) — NumberSequence.new
- [Fence 4 — 5 lines](../Snippets/68/numbersequence--689d2222595a48c00b01.luau) · [all provenance](../Snippets/68/numbersequence--689d2222595a48c00b01.provenance.json) — NumberSequence.new

### reference/engine/datatypes/Region3int16.md

[Read the containing document](../../Documents/reference/engine/datatypes/Region3int16.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/ec/region3int16--ec0175f0e63a67c1e35a.luau) · [all provenance](../Snippets/ec/region3int16--ec0175f0e63a67c1e35a.provenance.json) — Calculating Center and Size
- [Fence 2 — 6 lines](../Snippets/4f/region3int16--4f3831626a328804fe9d.luau) · [all provenance](../Snippets/4f/region3int16--4f3831626a328804fe9d.provenance.json) — Conversion to Region3

### reference/engine/datatypes/Vector2.md

[Read the containing document](../../Documents/reference/engine/datatypes/Vector2.md) before combining or changing these fragments.

- [Fence 1 — 6 lines](../Snippets/19/vector2--19e547c17d984f6f1511.luau) · [all provenance](../Snippets/19/vector2--19e547c17d984f6f1511.provenance.json) — Vector2.new
- [Fence 2 — 1 lines](../Snippets/8c/vector2--8c949cb3b2c330a3d98a.luau) · [all provenance](../Snippets/8c/vector2--8c949cb3b2c330a3d98a.provenance.json) — Vector2.zero
- [Fence 3 — 1 lines](../Snippets/56/vector2--56f7a2b597811031e5e4.luau) · [all provenance](../Snippets/56/vector2--56f7a2b597811031e5e4.provenance.json) — Vector2.one
- [Fence 4 — 1 lines](../Snippets/cf/vector2--cf050ba928c0925acc59.luau) · [all provenance](../Snippets/cf/vector2--cf050ba928c0925acc59.provenance.json) — Vector2.xAxis
- [Fence 5 — 1 lines](../Snippets/82/vector2--820ce4775532a8583807.luau) · [all provenance](../Snippets/82/vector2--820ce4775532a8583807.provenance.json) — Vector2.yAxis
- [Fence 6 — 2 lines](../Snippets/d4/vector2--d46e93c12c3a766be681.luau) · [all provenance](../Snippets/d4/vector2--d46e93c12c3a766be681.provenance.json) — Vector2.X
- [Fence 7 — 2 lines](../Snippets/05/vector2--05da9e0159f404f97501.luau) · [all provenance](../Snippets/05/vector2--05da9e0159f404f97501.provenance.json) — Vector2.Y
- [Fence 8 — 2 lines](../Snippets/a0/vector2--a0439ca5a4a86b689f83.luau) · [all provenance](../Snippets/a0/vector2--a0439ca5a4a86b689f83.provenance.json) — Vector2.Magnitude
- [Fence 9 — 3 lines](../Snippets/e1/vector2--e16ec8737d843bb02fa4.luau) · [all provenance](../Snippets/e1/vector2--e16ec8737d843bb02fa4.provenance.json) — Vector2.Unit
- [Fence 10 — 4 lines](../Snippets/2e/vector2--2e7ce54d99784df4a9ef.luau) · [all provenance](../Snippets/2e/vector2--2e7ce54d99784df4a9ef.provenance.json) — Vector2:Cross
- [Fence 11 — 4 lines](../Snippets/74/vector2--747054d80ea08d27d2de.luau) · [all provenance](../Snippets/74/vector2--747054d80ea08d27d2de.provenance.json) — Vector2:Dot
- [Fence 12 — 3 lines](../Snippets/0e/vector2--0eae46605a918a092fe5.luau) · [all provenance](../Snippets/0e/vector2--0eae46605a918a092fe5.provenance.json) — Vector2:Lerp
- [Fence 13 — 4 lines](../Snippets/f4/vector2--f45d22867a06a34e17d0.luau) · [all provenance](../Snippets/f4/vector2--f45d22867a06a34e17d0.provenance.json) — Vector2:Max
- [Fence 14 — 4 lines](../Snippets/6b/vector2--6bffbb25e36ca0ebf0f5.luau) · [all provenance](../Snippets/6b/vector2--6bffbb25e36ca0ebf0f5.provenance.json) — Vector2:Min
- [Fence 15 — 4 lines](../Snippets/ce/vector2--ce8a48706774e9ae5c78.luau) · [all provenance](../Snippets/ce/vector2--ce8a48706774e9ae5c78.provenance.json) — Vector2:FuzzyEq
- [Fence 16 — 1 lines](../Snippets/50/vector2--50200f926cbed3f102b2.luau) · [all provenance](../Snippets/50/vector2--50200f926cbed3f102b2.provenance.json) — +
- [Fence 17 — 1 lines](../Snippets/76/vector2--76ef3c79482aa0af14fe.luau) · [all provenance](../Snippets/76/vector2--76ef3c79482aa0af14fe.provenance.json) — -
- [Fence 18 — 1 lines](../Snippets/a2/vector2--a2f3f2840ef32b011d70.luau) · [all provenance](../Snippets/a2/vector2--a2f3f2840ef32b011d70.provenance.json) — *
- [Fence 19 — 1 lines](../Snippets/94/vector2--9407059b6168541ddd10.luau) · [all provenance](../Snippets/94/vector2--9407059b6168541ddd10.provenance.json) — /
- [Fence 20 — 1 lines](../Snippets/32/vector2--32a4c0035387122f5865.luau) · [all provenance](../Snippets/32/vector2--32a4c0035387122f5865.provenance.json) — *
- [Fence 21 — 1 lines](../Snippets/65/vector2--65e757362d077a33ff4e.luau) · [all provenance](../Snippets/65/vector2--65e757362d077a33ff4e.provenance.json) — /

### reference/engine/datatypes/Vector2int16.md

[Read the containing document](../../Documents/reference/engine/datatypes/Vector2int16.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/51/vector2int16--51ac569d8c394de51e0f.luau) · [all provenance](../Snippets/51/vector2int16--51ac569d8c394de51e0f.provenance.json) — Converting to Vector2
- [Fence 2 — 3 lines](../Snippets/ff/vector2int16--ff4d25ed211cdf38b706.luau) · [all provenance](../Snippets/ff/vector2int16--ff4d25ed211cdf38b706.provenance.json) — Converting to Vector2

### reference/engine/datatypes/Vector3.md

[Read the containing document](../../Documents/reference/engine/datatypes/Vector3.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/b1/vector3--b12f97a1725d56e85a33.luau) · [all provenance](../Snippets/b1/vector3--b12f97a1725d56e85a33.provenance.json) — Vector3
- [Fence 2 — 2 lines](../Snippets/10/vector3--107856aa408717a267ef.luau) · [all provenance](../Snippets/10/vector3--107856aa408717a267ef.provenance.json) — Vector3.FromNormalId
- [Fence 3 — 2 lines](../Snippets/f4/vector3--f4cfa40054336a9e6b28.luau) · [all provenance](../Snippets/f4/vector3--f4cfa40054336a9e6b28.provenance.json) — Vector3.FromAxis
- [Fence 4 — 1 lines](../Snippets/9f/vector3--9f2da629ed925e36a723.luau) · [all provenance](../Snippets/9f/vector3--9f2da629ed925e36a723.provenance.json) — Vector3.zero
- [Fence 5 — 1 lines](../Snippets/1c/vector3--1c73ba8e5f79a081f21c.luau) · [all provenance](../Snippets/1c/vector3--1c73ba8e5f79a081f21c.provenance.json) — Vector3.one
- [Fence 6 — 1 lines](../Snippets/e8/vector3--e81e377f45e06393cfd1.luau) · [all provenance](../Snippets/e8/vector3--e81e377f45e06393cfd1.provenance.json) — Vector3.xAxis
- [Fence 7 — 1 lines](../Snippets/99/vector3--99466b5cf33199e66625.luau) · [all provenance](../Snippets/99/vector3--99466b5cf33199e66625.provenance.json) — Vector3.yAxis
- [Fence 8 — 1 lines](../Snippets/7c/vector3--7cac647642fc198b7515.luau) · [all provenance](../Snippets/7c/vector3--7cac647642fc198b7515.provenance.json) — Vector3.zAxis
- [Fence 9 — 1 lines](../Snippets/7d/vector3--7da1ab2681c09bada8f6.luau) · [all provenance](../Snippets/7d/vector3--7da1ab2681c09bada8f6.provenance.json) — Vector3.zero
- [Fence 10 — 1 lines](../Snippets/1c/vector3--1c73ba8e5f79a081f21c.luau) · [all provenance](../Snippets/1c/vector3--1c73ba8e5f79a081f21c.provenance.json) — Vector3.one
- [Fence 11 — 1 lines](../Snippets/e8/vector3--e81e377f45e06393cfd1.luau) · [all provenance](../Snippets/e8/vector3--e81e377f45e06393cfd1.provenance.json) — Vector3.xAxis
- [Fence 12 — 1 lines](../Snippets/99/vector3--99466b5cf33199e66625.luau) · [all provenance](../Snippets/99/vector3--99466b5cf33199e66625.provenance.json) — Vector3.yAxis
- [Fence 13 — 1 lines](../Snippets/7c/vector3--7cac647642fc198b7515.luau) · [all provenance](../Snippets/7c/vector3--7cac647642fc198b7515.provenance.json) — Vector3.zAxis
- [Fence 14 — 2 lines](../Snippets/a6/vector3--a6cc55befe468bbad69b.luau) · [all provenance](../Snippets/a6/vector3--a6cc55befe468bbad69b.provenance.json) — Vector3.Magnitude
- [Fence 15 — 3 lines](../Snippets/db/vector3--db64a032b6af5686bd86.luau) · [all provenance](../Snippets/db/vector3--db64a032b6af5686bd86.provenance.json) — Vector3.Unit
- [Fence 16 — 4 lines](../Snippets/79/vector3--79eb97bda2a6c0d814f1.luau) · [all provenance](../Snippets/79/vector3--79eb97bda2a6c0d814f1.provenance.json) — Vector3:Cross
- [Fence 17 — 5 lines](../Snippets/c3/vector3--c3c7abefb35b5396681c.luau) · [all provenance](../Snippets/c3/vector3--c3c7abefb35b5396681c.provenance.json) — Vector3:Angle
- [Fence 18 — 7 lines](../Snippets/7e/vector3--7e025c8b75908e19bc37.luau) · [all provenance](../Snippets/7e/vector3--7e025c8b75908e19bc37.provenance.json) — Vector3:Dot
- [Fence 19 — 4 lines](../Snippets/1f/vector3--1f1a59f3a25d88c7726c.luau) · [all provenance](../Snippets/1f/vector3--1f1a59f3a25d88c7726c.provenance.json) — Vector3:FuzzyEq
- [Fence 20 — 4 lines](../Snippets/1e/vector3--1eb2e97f30b0b53ad3ef.luau) · [all provenance](../Snippets/1e/vector3--1eb2e97f30b0b53ad3ef.provenance.json) — Vector3:Max
- [Fence 21 — 4 lines](../Snippets/c5/vector3--c516f56483a7e16cd095.luau) · [all provenance](../Snippets/c5/vector3--c516f56483a7e16cd095.provenance.json) — Vector3:Min

### reference/engine/datatypes/Vector3int16.md

[Read the containing document](../../Documents/reference/engine/datatypes/Vector3int16.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/d1/vector3int16--d11d99821cb1fe293ae6.luau) · [all provenance](../Snippets/d1/vector3int16--d11d99821cb1fe293ae6.provenance.json) — Converting to Vector3
- [Fence 2 — 3 lines](../Snippets/91/vector3int16--9127477400750646e2c1.luau) · [all provenance](../Snippets/91/vector3int16--9127477400750646e2c1.provenance.json) — Converting to Vector3

### reference/engine/enums/RotationOrder.md

[Read the containing document](../../Documents/reference/engine/enums/RotationOrder.md) before combining or changing these fragments.

- [Fence 1 — 10 lines](../Snippets/17/rotationorder--17d658d0d223c6b946b0.luau) · [all provenance](../Snippets/17/rotationorder--17d658d0d223c6b946b0.provenance.json) — RotationOrder
- [Fence 2 — 5 lines](../Snippets/42/rotationorder--4293b0476b1042dcd9b0.luau) · [all provenance](../Snippets/42/rotationorder--4293b0476b1042dcd9b0.provenance.json) — RotationOrder

### workspace/cframes.md

[Read the containing document](../../Documents/workspace/cframes.md) before combining or changing these fragments.

- [Fence 1 — 9 lines](../Snippets/6a/cframes--6a8bb122ce3ce1a24fc7.luau) · [all provenance](../Snippets/6a/cframes--6a8bb122ce3ce1a24fc7.provenance.json) — Position a CFrame
- [Fence 2 — 10 lines](../Snippets/f5/cframes--f53da7445758c7b3bf83.luau) · [all provenance](../Snippets/f5/cframes--f53da7445758c7b3bf83.provenance.json) — Position a CFrame
- [Fence 3 — 9 lines](../Snippets/89/cframes--89f92c68a04131c4e2b6.luau) · [all provenance](../Snippets/89/cframes--89f92c68a04131c4e2b6.provenance.json) — Rotate a CFrame
- [Fence 4 — 9 lines](../Snippets/a5/cframes--a52b1e071f190508b090.luau) · [all provenance](../Snippets/a5/cframes--a52b1e071f190508b090.provenance.json) — Face a CFrame toward a point
- [Fence 5 — 5 lines](../Snippets/ea/cframes--eaf8a5d7c7864a0681b6.luau) · [all provenance](../Snippets/ea/cframes--eaf8a5d7c7864a0681b6.provenance.json) — Offset a CFrame
- [Fence 6 — 6 lines](../Snippets/de/cframes--deaced1dd7f9fbab04f0.luau) · [all provenance](../Snippets/de/cframes--deaced1dd7f9fbab04f0.provenance.json) — Offset a CFrame
- [Fence 7 — 7 lines](../Snippets/8a/cframes--8a0fbaa6f86f1186095f.luau) · [all provenance](../Snippets/8a/cframes--8a0fbaa6f86f1186095f.provenance.json) — Relative position
- [Fence 8 — 6 lines](../Snippets/62/cframes--6243123015aa421bfb3c.luau) · [all provenance](../Snippets/62/cframes--6243123015aa421bfb3c.provenance.json) — Relative rotation
- [Fence 9 — 11 lines](../Snippets/06/cframes--06a38da9c6d335309ec3.luau) · [all provenance](../Snippets/06/cframes--06a38da9c6d335309ec3.provenance.json) — Face a specific surface toward a point
- [Fence 10 — 7 lines](../Snippets/b7/cframes--b7221d492d4ad60c20f5.luau) · [all provenance](../Snippets/b7/cframes--b7221d492d4ad60c20f5.provenance.json) — Find a point between points

## Related responsibilities

[All subjects](../README.md) · [Animation rigs and character presentation](04%20Animation%20rigs%20and%20character%20presentation.md) · [Camera viewports and cinematic framing](05%20Camera%20viewports%20and%20cinematic%20framing.md) · [Physics movement and spatial contact](11%20Physics%20movement%20and%20spatial%20contact.md)

