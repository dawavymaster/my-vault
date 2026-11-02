---
title: "Blender API \u2014 Node Infrastructure"
tags: [index, blender-api]
---

# Node Infrastructure

[Archive index](../INDEX.md) · [All subject routes](INDEX.md)

Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.

| Type | Extracted class description | Own properties | Own functions |
|---|---|---|---|
| [BlendDataNodeTrees](../Types/BlendDataNodeTrees.md) | Collection of node trees | 0 | 3 |
| [Node](../Types/Node.md) | Node in a node tree | 33 | 14 |
| [NodeCustomGroup](../Types/NodeCustomGroup.md) | Base node type for custom registered node group types | 1 | 0 |
| [NodeEnumItem](../Types/NodeEnumItem.md) | No class description exposed; documented members are available. | 2 | 0 |
| [NodeFrame](../Types/NodeFrame.md) | Collect related nodes together in a common area. Useful for organization when the re-usability of a node group is not required | 3 | 2 |
| [NodeGeometryBakeItem](../Types/NodeGeometryBakeItem.md) | No class description exposed; documented members are available. | 5 | 0 |
| [NodeGeometryBakeItems](../Types/NodeGeometryBakeItems.md) | Collection of bake items | 0 | 4 |
| [NodeGeometryCaptureAttributeItem](../Types/NodeGeometryCaptureAttributeItem.md) | No class description exposed; documented members are available. | 3 | 0 |
| [NodeGeometryCaptureAttributeItems](../Types/NodeGeometryCaptureAttributeItems.md) | Collection of capture attribute items | 0 | 4 |
| [NodeGeometryForeachGeometryElementGenerationItems](../Types/NodeGeometryForeachGeometryElementGenerationItems.md) | Collection of generation items | 0 | 4 |
| [NodeGeometryForeachGeometryElementInputItems](../Types/NodeGeometryForeachGeometryElementInputItems.md) | Collection of input items | 0 | 4 |
| [NodeGeometryForeachGeometryElementMainItems](../Types/NodeGeometryForeachGeometryElementMainItems.md) | Collection of main items | 0 | 4 |
| [NodeGeometryRepeatOutputItems](../Types/NodeGeometryRepeatOutputItems.md) | Collection of repeat items | 0 | 4 |
| [NodeGeometrySimulationOutputItems](../Types/NodeGeometrySimulationOutputItems.md) | Collection of simulation items | 0 | 4 |
| [NodeGroup](../Types/NodeGroup.md) | No class description exposed; documented members are available. | 1 | 2 |
| [NodeGroupInput](../Types/NodeGroupInput.md) | Expose connected data from inside a node group as inputs to its interface | 0 | 2 |
| [NodeGroupOutput](../Types/NodeGroupOutput.md) | Output data from inside of a node group | 1 | 2 |
| [NodeIndexSwitchItems](../Types/NodeIndexSwitchItems.md) | Collection of index_switch items | 0 | 4 |
| [NodeInputs](../Types/NodeInputs.md) | Collection of Node Sockets | 0 | 4 |
| [NodeInternalSocketTemplate](../Types/NodeInternalSocketTemplate.md) | Type and default value of a node socket | 3 | 0 |
| [NodeLink](../Types/NodeLink.md) | Link between nodes in a node tree | 8 | 1 |
| [NodeLinks](../Types/NodeLinks.md) | Collection of Node Links | 0 | 3 |
| [NodeMenuSwitchItems](../Types/NodeMenuSwitchItems.md) | Collection of items that make up an enum | 0 | 4 |
| [NodeOutputFileSlotFile](../Types/NodeOutputFileSlotFile.md) | Single layer file slot of the file output node | 4 | 0 |
| [NodeOutputFileSlotLayer](../Types/NodeOutputFileSlotLayer.md) | Multilayer slot of the file output node | 1 | 0 |
| [NodeOutputs](../Types/NodeOutputs.md) | Collection of Node Sockets | 0 | 4 |
| [NodeReroute](../Types/NodeReroute.md) | A single-socket organization tool that supports one input and multiple outputs | 1 | 2 |
| [NodeSocket](../Types/NodeSocket.md) | Input or output socket of a node | 20 | 3 |
| [NodeSocketBool](../Types/NodeSocketBool.md) | Boolean value socket of a node | 1 | 0 |
| [NodeSocketCollection](../Types/NodeSocketCollection.md) | Collection socket of a node | 1 | 0 |
| [NodeSocketColor](../Types/NodeSocketColor.md) | RGBA color socket of a node | 1 | 0 |
| [NodeSocketFloat](../Types/NodeSocketFloat.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatAngle](../Types/NodeSocketFloatAngle.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatColorTemperature](../Types/NodeSocketFloatColorTemperature.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatDistance](../Types/NodeSocketFloatDistance.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatFactor](../Types/NodeSocketFloatFactor.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatFrequency](../Types/NodeSocketFloatFrequency.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatPercentage](../Types/NodeSocketFloatPercentage.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatTime](../Types/NodeSocketFloatTime.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatTimeAbsolute](../Types/NodeSocketFloatTimeAbsolute.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatUnsigned](../Types/NodeSocketFloatUnsigned.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketFloatWavelength](../Types/NodeSocketFloatWavelength.md) | Floating-point number socket of a node | 1 | 0 |
| [NodeSocketImage](../Types/NodeSocketImage.md) | Image socket of a node | 1 | 0 |
| [NodeSocketInt](../Types/NodeSocketInt.md) | Integer number socket of a node | 1 | 0 |
| [NodeSocketIntFactor](../Types/NodeSocketIntFactor.md) | Integer number socket of a node | 1 | 0 |
| [NodeSocketIntPercentage](../Types/NodeSocketIntPercentage.md) | Integer number socket of a node | 1 | 0 |
| [NodeSocketIntUnsigned](../Types/NodeSocketIntUnsigned.md) | Integer number socket of a node | 1 | 0 |
| [NodeSocketMaterial](../Types/NodeSocketMaterial.md) | Material socket of a node | 1 | 0 |
| [NodeSocketMenu](../Types/NodeSocketMenu.md) | Menu socket of a node | 1 | 0 |
| [NodeSocketObject](../Types/NodeSocketObject.md) | Object socket of a node | 1 | 0 |
| [NodeSocketRotation](../Types/NodeSocketRotation.md) | Rotation value socket of a node | 1 | 0 |
| [NodeSocketString](../Types/NodeSocketString.md) | String socket of a node | 1 | 0 |
| [NodeSocketStringFilePath](../Types/NodeSocketStringFilePath.md) | String socket of a node | 1 | 0 |
| [NodeSocketTexture](../Types/NodeSocketTexture.md) | Texture socket of a node | 1 | 0 |
| [NodeSocketVector](../Types/NodeSocketVector.md) | 3D vector socket of a node | 1 | 0 |
| [NodeSocketVectorAcceleration](../Types/NodeSocketVectorAcceleration.md) | 3D vector socket of a node | 1 | 0 |
| [NodeSocketVectorDirection](../Types/NodeSocketVectorDirection.md) | 3D vector socket of a node | 1 | 0 |
| [NodeSocketVectorEuler](../Types/NodeSocketVectorEuler.md) | 3D vector socket of a node | 1 | 0 |
| [NodeSocketVectorTranslation](../Types/NodeSocketVectorTranslation.md) | 3D vector socket of a node | 1 | 0 |
| [NodeSocketVectorVelocity](../Types/NodeSocketVectorVelocity.md) | 3D vector socket of a node | 1 | 0 |
| [NodeSocketVectorXYZ](../Types/NodeSocketVectorXYZ.md) | 3D vector socket of a node | 1 | 0 |
| [NodeTree](../Types/NodeTree.md) | Node tree consisting of linked nodes used for shading, textures and compositing | 15 | 7 |
| [NodeTreeInterface](../Types/NodeTreeInterface.md) | Declaration of sockets and ui panels of a node group | 3 | 7 |
| [NodeTreeInterfaceItem](../Types/NodeTreeInterfaceItem.md) | Item in a node tree interface | 4 | 0 |
| [NodeTreeInterfacePanel](../Types/NodeTreeInterfacePanel.md) | Declaration of a node panel | 5 | 0 |
| [NodeTreeInterfaceSocket](../Types/NodeTreeInterfaceSocket.md) | Declaration of a node socket | 14 | 3 |
| [NodeTreeInterfaceSocketBool](../Types/NodeTreeInterfaceSocketBool.md) | Boolean value socket of a node | 1 | 0 |
| [NodeTreeInterfaceSocketCollection](../Types/NodeTreeInterfaceSocketCollection.md) | Collection socket of a node | 1 | 0 |
| [NodeTreeInterfaceSocketColor](../Types/NodeTreeInterfaceSocketColor.md) | RGBA color socket of a node | 1 | 0 |
| [NodeTreeInterfaceSocketFloat](../Types/NodeTreeInterfaceSocketFloat.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatAngle](../Types/NodeTreeInterfaceSocketFloatAngle.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatColorTemperature](../Types/NodeTreeInterfaceSocketFloatColorTemperature.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatDistance](../Types/NodeTreeInterfaceSocketFloatDistance.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatFactor](../Types/NodeTreeInterfaceSocketFloatFactor.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatFrequency](../Types/NodeTreeInterfaceSocketFloatFrequency.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatPercentage](../Types/NodeTreeInterfaceSocketFloatPercentage.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatTime](../Types/NodeTreeInterfaceSocketFloatTime.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatTimeAbsolute](../Types/NodeTreeInterfaceSocketFloatTimeAbsolute.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatUnsigned](../Types/NodeTreeInterfaceSocketFloatUnsigned.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketFloatWavelength](../Types/NodeTreeInterfaceSocketFloatWavelength.md) | Floating-point number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketImage](../Types/NodeTreeInterfaceSocketImage.md) | Image socket of a node | 1 | 0 |
| [NodeTreeInterfaceSocketInt](../Types/NodeTreeInterfaceSocketInt.md) | Integer number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketIntFactor](../Types/NodeTreeInterfaceSocketIntFactor.md) | Integer number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketIntPercentage](../Types/NodeTreeInterfaceSocketIntPercentage.md) | Integer number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketIntUnsigned](../Types/NodeTreeInterfaceSocketIntUnsigned.md) | Integer number socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketMaterial](../Types/NodeTreeInterfaceSocketMaterial.md) | Material socket of a node | 1 | 0 |
| [NodeTreeInterfaceSocketMenu](../Types/NodeTreeInterfaceSocketMenu.md) | Menu socket of a node | 1 | 0 |
| [NodeTreeInterfaceSocketObject](../Types/NodeTreeInterfaceSocketObject.md) | Object socket of a node | 1 | 0 |
| [NodeTreeInterfaceSocketRotation](../Types/NodeTreeInterfaceSocketRotation.md) | Rotation value socket of a node | 1 | 0 |
| [NodeTreeInterfaceSocketString](../Types/NodeTreeInterfaceSocketString.md) | String socket of a node | 2 | 0 |
| [NodeTreeInterfaceSocketStringFilePath](../Types/NodeTreeInterfaceSocketStringFilePath.md) | String socket of a node | 2 | 0 |
| [NodeTreeInterfaceSocketTexture](../Types/NodeTreeInterfaceSocketTexture.md) | Texture socket of a node | 1 | 0 |
| [NodeTreeInterfaceSocketVector](../Types/NodeTreeInterfaceSocketVector.md) | 3D vector socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketVectorAcceleration](../Types/NodeTreeInterfaceSocketVectorAcceleration.md) | 3D vector socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketVectorDirection](../Types/NodeTreeInterfaceSocketVectorDirection.md) | 3D vector socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketVectorEuler](../Types/NodeTreeInterfaceSocketVectorEuler.md) | 3D vector socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketVectorTranslation](../Types/NodeTreeInterfaceSocketVectorTranslation.md) | 3D vector socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketVectorVelocity](../Types/NodeTreeInterfaceSocketVectorVelocity.md) | 3D vector socket of a node | 4 | 0 |
| [NodeTreeInterfaceSocketVectorXYZ](../Types/NodeTreeInterfaceSocketVectorXYZ.md) | 3D vector socket of a node | 4 | 0 |
| [NodeTreePath](../Types/NodeTreePath.md) | Element of the node space tree path | 1 | 0 |
| [Nodes](../Types/Nodes.md) | Collection of Nodes | 1 | 3 |
| [NodesModifier](../Types/NodesModifier.md) | No class description exposed; documented members are available. | 13 | 0 |
| [NodesModifierBake](../Types/NodesModifierBake.md) | No class description exposed; documented members are available. | 10 | 0 |
| [NodesModifierBakeDataBlocks](../Types/NodesModifierBakeDataBlocks.md) | Collection of data-blocks that can be referenced by baked data | 1 | 0 |
| [NodesModifierDataBlock](../Types/NodesModifierDataBlock.md) | No class description exposed; documented members are available. | 4 | 0 |
| [NodesModifierPanel](../Types/NodesModifierPanel.md) | No class description exposed; documented members are available. | 1 | 0 |
| [NodesModifierWarning](../Types/NodesModifierWarning.md) | Warning created during evaluation of a geometry nodes modifier | 2 | 0 |
