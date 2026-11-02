---
title: "Blender API \u2014 Geometry Nodes"
tags: [index, blender-api]
---

# Geometry Nodes

[Archive index](../INDEX.md) · [All subject routes](INDEX.md)

Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.

| Type | Extracted class description | Own properties | Own functions |
|---|---|---|---|
| [GeometryNodeAccumulateField](../Types/GeometryNodeAccumulateField.md) | Add the values of an evaluated field together and output the running total for each element | 2 | 2 |
| [GeometryNodeAttributeDomainSize](../Types/GeometryNodeAttributeDomainSize.md) | Retrieve the number of elements in a geometry for each attribute domain | 1 | 2 |
| [GeometryNodeAttributeStatistic](../Types/GeometryNodeAttributeStatistic.md) | Calculate statistics about a data set from a field evaluated on a geometry | 2 | 2 |
| [GeometryNodeBake](../Types/GeometryNodeBake.md) | Cache the incoming data so that it can be used without recomputation | 3 | 2 |
| [GeometryNodeBlurAttribute](../Types/GeometryNodeBlurAttribute.md) | Mix attribute values of neighboring elements | 1 | 2 |
| [GeometryNodeBoundBox](../Types/GeometryNodeBoundBox.md) | Calculate the limits of a geometry's positions and generate a box mesh with those dimensions | 0 | 2 |
| [GeometryNodeCaptureAttribute](../Types/GeometryNodeCaptureAttribute.md) | Store the result of a field on a geometry and output the data as a node socket. Allows remembering or interpolating data as the geometry changes, such as positions before deformation | 4 | 2 |
| [GeometryNodeCollectionInfo](../Types/GeometryNodeCollectionInfo.md) | Retrieve geometry instances from a collection | 1 | 2 |
| [GeometryNodeConvexHull](../Types/GeometryNodeConvexHull.md) | Create a mesh that encloses all points in the input geometry with the smallest number of points | 0 | 2 |
| [GeometryNodeCornersOfEdge](../Types/GeometryNodeCornersOfEdge.md) | Retrieve face corners connected to edges | 0 | 2 |
| [GeometryNodeCornersOfFace](../Types/GeometryNodeCornersOfFace.md) | Retrieve corners that make up a face | 0 | 2 |
| [GeometryNodeCornersOfVertex](../Types/GeometryNodeCornersOfVertex.md) | Retrieve face corners connected to vertices | 0 | 2 |
| [GeometryNodeCurveArc](../Types/GeometryNodeCurveArc.md) | Generate a poly spline arc | 1 | 2 |
| [GeometryNodeCurveEndpointSelection](../Types/GeometryNodeCurveEndpointSelection.md) | Provide a selection for an arbitrary number of endpoints in each spline | 0 | 2 |
| [GeometryNodeCurveHandleTypeSelection](../Types/GeometryNodeCurveHandleTypeSelection.md) | Provide a selection based on the handle types of Bézier control points | 2 | 2 |
| [GeometryNodeCurveLength](../Types/GeometryNodeCurveLength.md) | Retrieve the length of all splines added together | 0 | 2 |
| [GeometryNodeCurveOfPoint](../Types/GeometryNodeCurveOfPoint.md) | Retrieve the curve a control point is part of | 0 | 2 |
| [GeometryNodeCurvePrimitiveBezierSegment](../Types/GeometryNodeCurvePrimitiveBezierSegment.md) | Generate a 2D Bézier spline from the given control points and handles | 1 | 2 |
| [GeometryNodeCurvePrimitiveCircle](../Types/GeometryNodeCurvePrimitiveCircle.md) | Generate a poly spline circle | 1 | 2 |
| [GeometryNodeCurvePrimitiveLine](../Types/GeometryNodeCurvePrimitiveLine.md) | Generate a poly spline line with two points | 1 | 2 |
| [GeometryNodeCurvePrimitiveQuadrilateral](../Types/GeometryNodeCurvePrimitiveQuadrilateral.md) | Generate a polygon with four points | 1 | 2 |
| [GeometryNodeCurveQuadraticBezier](../Types/GeometryNodeCurveQuadraticBezier.md) | Generate a poly spline in a parabola shape with control points positions | 0 | 2 |
| [GeometryNodeCurveSetHandles](../Types/GeometryNodeCurveSetHandles.md) | Set the handle type for the control points of a Bézier curve | 2 | 2 |
| [GeometryNodeCurveSpiral](../Types/GeometryNodeCurveSpiral.md) | Generate a poly spline in a spiral shape | 0 | 2 |
| [GeometryNodeCurveSplineType](../Types/GeometryNodeCurveSplineType.md) | Change the type of curves | 1 | 2 |
| [GeometryNodeCurveStar](../Types/GeometryNodeCurveStar.md) | Generate a poly spline in a star pattern by connecting alternating points of two circles | 0 | 2 |
| [GeometryNodeCurveToMesh](../Types/GeometryNodeCurveToMesh.md) | Convert curves into a mesh, optionally with a custom profile shape defined by curves | 0 | 2 |
| [GeometryNodeCurveToPoints](../Types/GeometryNodeCurveToPoints.md) | Generate a point cloud by sampling positions along curves | 1 | 2 |
| [GeometryNodeCurvesToGreasePencil](../Types/GeometryNodeCurvesToGreasePencil.md) | Convert the curves in each top-level instance into Grease Pencil layer | 0 | 2 |
| [GeometryNodeCustomGroup](../Types/GeometryNodeCustomGroup.md) | Custom Geometry Group Node for Python nodes | 1 | 0 |
| [GeometryNodeDeformCurvesOnSurface](../Types/GeometryNodeDeformCurvesOnSurface.md) | Translate and rotate curves based on changes between the object's original and evaluated surface mesh | 0 | 2 |
| [GeometryNodeDeleteGeometry](../Types/GeometryNodeDeleteGeometry.md) | Remove selected elements of a geometry | 2 | 2 |
| [GeometryNodeDistributePointsInGrid](../Types/GeometryNodeDistributePointsInGrid.md) | Generate points inside a volume grid | 1 | 2 |
| [GeometryNodeDistributePointsInVolume](../Types/GeometryNodeDistributePointsInVolume.md) | Generate points inside a volume | 1 | 2 |
| [GeometryNodeDistributePointsOnFaces](../Types/GeometryNodeDistributePointsOnFaces.md) | Generate points spread out on the surface of a mesh | 2 | 2 |
| [GeometryNodeDualMesh](../Types/GeometryNodeDualMesh.md) | Convert Faces into vertices and vertices into faces | 0 | 2 |
| [GeometryNodeDuplicateElements](../Types/GeometryNodeDuplicateElements.md) | Generate an arbitrary number copies of each selected input element | 1 | 2 |
| [GeometryNodeEdgePathsToCurves](../Types/GeometryNodeEdgePathsToCurves.md) | Output curves following paths across mesh edges | 0 | 2 |
| [GeometryNodeEdgePathsToSelection](../Types/GeometryNodeEdgePathsToSelection.md) | Output a selection of edges by following paths across mesh edges | 0 | 2 |
| [GeometryNodeEdgesOfCorner](../Types/GeometryNodeEdgesOfCorner.md) | Retrieve the edges on both sides of a face corner | 0 | 2 |
| [GeometryNodeEdgesOfVertex](../Types/GeometryNodeEdgesOfVertex.md) | Retrieve the edges connected to each vertex | 0 | 2 |
| [GeometryNodeEdgesToFaceGroups](../Types/GeometryNodeEdgesToFaceGroups.md) | Group faces into regions surrounded by the selected boundary edges | 0 | 2 |
| [GeometryNodeExtrudeMesh](../Types/GeometryNodeExtrudeMesh.md) | Generate new vertices, edges, or faces from selected elements and move them based on an offset while keeping them connected by their boundary | 1 | 2 |
| [GeometryNodeFaceOfCorner](../Types/GeometryNodeFaceOfCorner.md) | Retrieve the face each face corner is part of | 0 | 2 |
| [GeometryNodeFieldAtIndex](../Types/GeometryNodeFieldAtIndex.md) | Retrieve data of other elements in the context's geometry | 2 | 2 |
| [GeometryNodeFieldOnDomain](../Types/GeometryNodeFieldOnDomain.md) | Retrieve values from a field on a different domain besides the domain from the context | 2 | 2 |
| [GeometryNodeFillCurve](../Types/GeometryNodeFillCurve.md) | Generate a mesh on the XY plane with faces on the inside of input curves | 1 | 2 |
| [GeometryNodeFilletCurve](../Types/GeometryNodeFilletCurve.md) | Round corners by generating circular arcs on each control point | 1 | 2 |
| [GeometryNodeFlipFaces](../Types/GeometryNodeFlipFaces.md) | Reverse the order of the vertices and edges of selected faces, flipping their normal direction | 0 | 2 |
| [GeometryNodeForeachGeometryElementInput](../Types/GeometryNodeForeachGeometryElementInput.md) | No class description exposed; documented members are available. | 1 | 3 |
| [GeometryNodeForeachGeometryElementOutput](../Types/GeometryNodeForeachGeometryElementOutput.md) | No class description exposed; documented members are available. | 8 | 2 |
| [GeometryNodeGeometryToInstance](../Types/GeometryNodeGeometryToInstance.md) | Convert each input geometry into an instance, which can be much faster than the Join Geometry node when the inputs are large | 0 | 2 |
| [GeometryNodeGetNamedGrid](../Types/GeometryNodeGetNamedGrid.md) | Get volume grid from a volume geometry with the specified name | 1 | 2 |
| [GeometryNodeGizmoDial](../Types/GeometryNodeGizmoDial.md) | Show a dial gizmo in the viewport for a value | 1 | 2 |
| [GeometryNodeGizmoLinear](../Types/GeometryNodeGizmoLinear.md) | Show a linear gizmo in the viewport for a value | 2 | 2 |
| [GeometryNodeGizmoTransform](../Types/GeometryNodeGizmoTransform.md) | Show a transform gizmo in the viewport | 9 | 2 |
| [GeometryNodeGreasePencilToCurves](../Types/GeometryNodeGreasePencilToCurves.md) | Convert Grease Pencil layers into curve instances | 0 | 2 |
| [GeometryNodeGridToMesh](../Types/GeometryNodeGridToMesh.md) | Generate a mesh on the "surface" of a volume grid | 0 | 2 |
| [GeometryNodeGroup](../Types/GeometryNodeGroup.md) | No class description exposed; documented members are available. | 1 | 2 |
| [GeometryNodeImageInfo](../Types/GeometryNodeImageInfo.md) | Retrieve information about an image | 0 | 2 |
| [GeometryNodeImageTexture](../Types/GeometryNodeImageTexture.md) | Sample values from an image texture | 2 | 2 |
| [GeometryNodeImportOBJ](../Types/GeometryNodeImportOBJ.md) | Import geometry from an OBJ file | 0 | 2 |
| [GeometryNodeImportPLY](../Types/GeometryNodeImportPLY.md) | Import a point cloud from a PLY file | 0 | 2 |
| [GeometryNodeImportSTL](../Types/GeometryNodeImportSTL.md) | Import a mesh from an STL file | 0 | 2 |
| [GeometryNodeIndexOfNearest](../Types/GeometryNodeIndexOfNearest.md) | Find the nearest element in a group. Similar to the "Sample Nearest" node | 0 | 2 |
| [GeometryNodeIndexSwitch](../Types/GeometryNodeIndexSwitch.md) | Choose between an arbitrary number of values with an index | 2 | 2 |
| [GeometryNodeInputActiveCamera](../Types/GeometryNodeInputActiveCamera.md) | Retrieve the scene's active camera | 0 | 2 |
| [GeometryNodeInputCollection](../Types/GeometryNodeInputCollection.md) | Output a single collection | 1 | 2 |
| [GeometryNodeInputCurveHandlePositions](../Types/GeometryNodeInputCurveHandlePositions.md) | Retrieve the position of each Bézier control point's handles | 0 | 2 |
| [GeometryNodeInputCurveTilt](../Types/GeometryNodeInputCurveTilt.md) | Retrieve the angle at each control point used to twist the curve's normal around its tangent | 0 | 2 |
| [GeometryNodeInputEdgeSmooth](../Types/GeometryNodeInputEdgeSmooth.md) | Retrieve whether each edge is marked for smooth or split normals | 0 | 2 |
| [GeometryNodeInputID](../Types/GeometryNodeInputID.md) | Retrieve a stable random identifier value from the "id" attribute on the point domain, or the index if the attribute does not exist | 0 | 2 |
| [GeometryNodeInputImage](../Types/GeometryNodeInputImage.md) | Input an image data-block | 1 | 2 |
| [GeometryNodeInputIndex](../Types/GeometryNodeInputIndex.md) | Retrieve an integer value indicating the position of each element in the list, starting at zero | 0 | 2 |
| [GeometryNodeInputInstanceRotation](../Types/GeometryNodeInputInstanceRotation.md) | Retrieve the rotation of each instance in the geometry | 0 | 2 |
| [GeometryNodeInputInstanceScale](../Types/GeometryNodeInputInstanceScale.md) | Retrieve the scale of each instance in the geometry | 0 | 2 |
| [GeometryNodeInputMaterial](../Types/GeometryNodeInputMaterial.md) | Output a single material | 1 | 2 |
| [GeometryNodeInputMaterialIndex](../Types/GeometryNodeInputMaterialIndex.md) | Retrieve the index of the material used for each element in the geometry's list of materials | 0 | 2 |
| [GeometryNodeInputMeshEdgeAngle](../Types/GeometryNodeInputMeshEdgeAngle.md) | The angle between the normals of connected manifold faces | 0 | 2 |
| [GeometryNodeInputMeshEdgeNeighbors](../Types/GeometryNodeInputMeshEdgeNeighbors.md) | Retrieve the number of faces that use each edge as one of their sides | 0 | 2 |
| [GeometryNodeInputMeshEdgeVertices](../Types/GeometryNodeInputMeshEdgeVertices.md) | Retrieve topology information relating to each edge of a mesh | 0 | 2 |
| [GeometryNodeInputMeshFaceArea](../Types/GeometryNodeInputMeshFaceArea.md) | Calculate the surface area of a mesh's faces | 0 | 2 |
| [GeometryNodeInputMeshFaceIsPlanar](../Types/GeometryNodeInputMeshFaceIsPlanar.md) | Retrieve whether all triangles in a face are on the same plane, i.e. whether they have the same normal | 0 | 2 |
| [GeometryNodeInputMeshFaceNeighbors](../Types/GeometryNodeInputMeshFaceNeighbors.md) | Retrieve topology information relating to each face of a mesh | 0 | 2 |
| [GeometryNodeInputMeshIsland](../Types/GeometryNodeInputMeshIsland.md) | Retrieve information about separate connected regions in a mesh | 0 | 2 |
| [GeometryNodeInputMeshVertexNeighbors](../Types/GeometryNodeInputMeshVertexNeighbors.md) | Retrieve topology information relating to each vertex of a mesh | 0 | 2 |
| [GeometryNodeInputNamedAttribute](../Types/GeometryNodeInputNamedAttribute.md) | Retrieve the data of a specified attribute | 1 | 2 |
| [GeometryNodeInputNamedLayerSelection](../Types/GeometryNodeInputNamedLayerSelection.md) | Output a selection of a Grease Pencil layer | 0 | 2 |
| [GeometryNodeInputNormal](../Types/GeometryNodeInputNormal.md) | Retrieve a unit length vector indicating the direction pointing away from the geometry at each element | 1 | 2 |
| [GeometryNodeInputObject](../Types/GeometryNodeInputObject.md) | Output a single object | 1 | 2 |
| [GeometryNodeInputPosition](../Types/GeometryNodeInputPosition.md) | Retrieve a vector indicating the location of each element | 0 | 2 |
| [GeometryNodeInputRadius](../Types/GeometryNodeInputRadius.md) | Retrieve the radius at each point on curve or point cloud geometry | 0 | 2 |
| [GeometryNodeInputSceneTime](../Types/GeometryNodeInputSceneTime.md) | Retrieve the current time in the scene's animation in units of seconds or frames | 0 | 2 |
| [GeometryNodeInputShadeSmooth](../Types/GeometryNodeInputShadeSmooth.md) | Retrieve whether each face is marked for smooth or sharp normals | 0 | 2 |
| [GeometryNodeInputShortestEdgePaths](../Types/GeometryNodeInputShortestEdgePaths.md) | Find the shortest paths along mesh edges to selected end vertices, with customizable cost per edge | 0 | 2 |
| [GeometryNodeInputSplineCyclic](../Types/GeometryNodeInputSplineCyclic.md) | Retrieve whether each spline endpoint connects to the beginning | 0 | 2 |
| [GeometryNodeInputSplineResolution](../Types/GeometryNodeInputSplineResolution.md) | Retrieve the number of evaluated points that will be generated for every control point on curves | 0 | 2 |
| [GeometryNodeInputTangent](../Types/GeometryNodeInputTangent.md) | Retrieve the direction of curves at each control point | 0 | 2 |
| [GeometryNodeInstanceOnPoints](../Types/GeometryNodeInstanceOnPoints.md) | Generate a reference to geometry at each of the input points, without duplicating its underlying data | 0 | 2 |
| [GeometryNodeInstanceTransform](../Types/GeometryNodeInstanceTransform.md) | Retrieve the full transformation of each instance in the geometry | 0 | 2 |
| [GeometryNodeInstancesToPoints](../Types/GeometryNodeInstancesToPoints.md) | Generate points at the origins of instances.<br>Note: Nested instances are not affected by this node | 0 | 2 |
| [GeometryNodeInterpolateCurves](../Types/GeometryNodeInterpolateCurves.md) | Generate new curves on points by interpolating between existing curves | 0 | 2 |
| [GeometryNodeIsViewport](../Types/GeometryNodeIsViewport.md) | Retrieve whether the nodes are being evaluated for the viewport rather than the final render | 0 | 2 |
| [GeometryNodeJoinGeometry](../Types/GeometryNodeJoinGeometry.md) | Merge separately generated geometries into a single one | 0 | 2 |
| [GeometryNodeMaterialSelection](../Types/GeometryNodeMaterialSelection.md) | Provide a selection of faces that use the specified material | 0 | 2 |
| [GeometryNodeMenuSwitch](../Types/GeometryNodeMenuSwitch.md) | Select from multiple inputs by name | 5 | 2 |
| [GeometryNodeMergeByDistance](../Types/GeometryNodeMergeByDistance.md) | Merge vertices or points within a given distance | 1 | 2 |
| [GeometryNodeMergeLayers](../Types/GeometryNodeMergeLayers.md) | Join groups of Grease Pencil layers into one | 1 | 2 |
| [GeometryNodeMeshBoolean](../Types/GeometryNodeMeshBoolean.md) | Cut, subtract, or join multiple mesh inputs | 2 | 2 |
| [GeometryNodeMeshCircle](../Types/GeometryNodeMeshCircle.md) | Generate a circular ring of edges | 1 | 2 |
| [GeometryNodeMeshCone](../Types/GeometryNodeMeshCone.md) | Generate a cone mesh | 1 | 2 |
| [GeometryNodeMeshCube](../Types/GeometryNodeMeshCube.md) | Generate a cuboid mesh with variable side lengths and subdivisions | 0 | 2 |
| [GeometryNodeMeshCylinder](../Types/GeometryNodeMeshCylinder.md) | Generate a cylinder mesh | 1 | 2 |
| [GeometryNodeMeshFaceSetBoundaries](../Types/GeometryNodeMeshFaceSetBoundaries.md) | Find edges on the boundaries between groups of faces with the same ID value | 0 | 2 |
| [GeometryNodeMeshGrid](../Types/GeometryNodeMeshGrid.md) | Generate a planar mesh on the XY plane | 0 | 2 |
| [GeometryNodeMeshIcoSphere](../Types/GeometryNodeMeshIcoSphere.md) | Generate a spherical mesh that consists of equally sized triangles | 0 | 2 |
| [GeometryNodeMeshLine](../Types/GeometryNodeMeshLine.md) | Generate vertices in a line and connect them with edges | 2 | 2 |
| [GeometryNodeMeshToCurve](../Types/GeometryNodeMeshToCurve.md) | Generate a curve from a mesh | 0 | 2 |
| [GeometryNodeMeshToDensityGrid](../Types/GeometryNodeMeshToDensityGrid.md) | Create a filled volume grid from a mesh | 0 | 2 |
| [GeometryNodeMeshToPoints](../Types/GeometryNodeMeshToPoints.md) | Generate a point cloud from a mesh's vertices | 1 | 2 |
| [GeometryNodeMeshToSDFGrid](../Types/GeometryNodeMeshToSDFGrid.md) | Create a signed distance volume grid from a mesh | 0 | 2 |
| [GeometryNodeMeshToVolume](../Types/GeometryNodeMeshToVolume.md) | Create a fog volume with the shape of the input mesh's surface | 1 | 2 |
| [GeometryNodeMeshUVSphere](../Types/GeometryNodeMeshUVSphere.md) | Generate a spherical mesh with quads, except for triangles at the top and bottom | 0 | 2 |
| [GeometryNodeObjectInfo](../Types/GeometryNodeObjectInfo.md) | Retrieve information from an object | 1 | 2 |
| [GeometryNodeOffsetCornerInFace](../Types/GeometryNodeOffsetCornerInFace.md) | Retrieve corners in the same face as another | 0 | 2 |
| [GeometryNodeOffsetPointInCurve](../Types/GeometryNodeOffsetPointInCurve.md) | Offset a control point index within its curve | 0 | 2 |
| [GeometryNodePoints](../Types/GeometryNodePoints.md) | Generate a point cloud with positions and radii defined by fields | 0 | 2 |
| [GeometryNodePointsOfCurve](../Types/GeometryNodePointsOfCurve.md) | Retrieve a point index within a curve | 0 | 2 |
| [GeometryNodePointsToCurves](../Types/GeometryNodePointsToCurves.md) | Split all points to curve by its group ID and reorder by weight | 0 | 2 |
| [GeometryNodePointsToSDFGrid](../Types/GeometryNodePointsToSDFGrid.md) | Create a signed distance volume grid from points | 0 | 2 |
| [GeometryNodePointsToVertices](../Types/GeometryNodePointsToVertices.md) | Generate a mesh vertex for each point cloud point | 0 | 2 |
| [GeometryNodePointsToVolume](../Types/GeometryNodePointsToVolume.md) | Generate a fog volume sphere around every point | 1 | 2 |
| [GeometryNodeProximity](../Types/GeometryNodeProximity.md) | Compute the closest location on the target geometry | 1 | 2 |
| [GeometryNodeRaycast](../Types/GeometryNodeRaycast.md) | Cast rays from the context geometry onto a target geometry, and retrieve information from each hit point | 2 | 2 |
| [GeometryNodeRealizeInstances](../Types/GeometryNodeRealizeInstances.md) | Convert instances into real geometry data | 0 | 2 |
| [GeometryNodeRemoveAttribute](../Types/GeometryNodeRemoveAttribute.md) | Delete an attribute with a specified name from a geometry. Typically used to optimize performance | 1 | 2 |
| [GeometryNodeRepeatInput](../Types/GeometryNodeRepeatInput.md) | No class description exposed; documented members are available. | 1 | 3 |
| [GeometryNodeRepeatOutput](../Types/GeometryNodeRepeatOutput.md) | No class description exposed; documented members are available. | 4 | 2 |
| [GeometryNodeReplaceMaterial](../Types/GeometryNodeReplaceMaterial.md) | Swap one material with another | 0 | 2 |
| [GeometryNodeResampleCurve](../Types/GeometryNodeResampleCurve.md) | Generate a poly spline for each input spline | 2 | 2 |
| [GeometryNodeReverseCurve](../Types/GeometryNodeReverseCurve.md) | Change the direction of curves by swapping their start and end data | 0 | 2 |
| [GeometryNodeRotateInstances](../Types/GeometryNodeRotateInstances.md) | Rotate geometry instances in local or global space | 0 | 2 |
| [GeometryNodeSDFGridBoolean](../Types/GeometryNodeSDFGridBoolean.md) | Cut, subtract, or join multiple SDF volume grid inputs | 1 | 2 |
| [GeometryNodeSampleCurve](../Types/GeometryNodeSampleCurve.md) | Retrieve data from a point on a curve at a certain distance from its start | 3 | 2 |
| [GeometryNodeSampleGrid](../Types/GeometryNodeSampleGrid.md) | No class description exposed; documented members are available. | 2 | 2 |
| [GeometryNodeSampleGridIndex](../Types/GeometryNodeSampleGridIndex.md) | Retrieve volume grid values at specific voxels | 1 | 2 |
| [GeometryNodeSampleIndex](../Types/GeometryNodeSampleIndex.md) | Retrieve values from specific geometry elements | 3 | 2 |
| [GeometryNodeSampleNearest](../Types/GeometryNodeSampleNearest.md) | Find the element of a geometry closest to a position. Similar to the "Index of Nearest" node | 1 | 2 |
| [GeometryNodeSampleNearestSurface](../Types/GeometryNodeSampleNearestSurface.md) | Calculate the interpolated value of a mesh attribute on the closest point of its surface | 1 | 2 |
| [GeometryNodeSampleUVSurface](../Types/GeometryNodeSampleUVSurface.md) | Calculate the interpolated values of a mesh attribute at a UV coordinate | 1 | 2 |
| [GeometryNodeScaleElements](../Types/GeometryNodeScaleElements.md) | Scale groups of connected edges and faces | 2 | 2 |
| [GeometryNodeScaleInstances](../Types/GeometryNodeScaleInstances.md) | Scale geometry instances in local or global space | 0 | 2 |
| [GeometryNodeSelfObject](../Types/GeometryNodeSelfObject.md) | Retrieve the object that contains the geometry nodes modifier currently being executed | 0 | 2 |
| [GeometryNodeSeparateComponents](../Types/GeometryNodeSeparateComponents.md) | Split a geometry into a separate output for each type of data in the geometry | 0 | 2 |
| [GeometryNodeSeparateGeometry](../Types/GeometryNodeSeparateGeometry.md) | Split a geometry into two geometry outputs based on a selection | 1 | 2 |
| [GeometryNodeSetCurveHandlePositions](../Types/GeometryNodeSetCurveHandlePositions.md) | Set the positions for the handles of Bézier curves | 1 | 2 |
| [GeometryNodeSetCurveNormal](../Types/GeometryNodeSetCurveNormal.md) | Set the evaluation mode for curve normals | 1 | 2 |
| [GeometryNodeSetCurveRadius](../Types/GeometryNodeSetCurveRadius.md) | Set the radius of the curve at each control point | 0 | 2 |
| [GeometryNodeSetCurveTilt](../Types/GeometryNodeSetCurveTilt.md) | Set the tilt angle at each curve control point | 0 | 2 |
| [GeometryNodeSetGeometryName](../Types/GeometryNodeSetGeometryName.md) | Set the name of a geometry for easier debugging | 0 | 2 |
| [GeometryNodeSetID](../Types/GeometryNodeSetID.md) | Set the id attribute on the input geometry, mainly used internally for randomizing | 0 | 2 |
| [GeometryNodeSetInstanceTransform](../Types/GeometryNodeSetInstanceTransform.md) | Set the transformation matrix of every instance | 0 | 2 |
| [GeometryNodeSetMaterial](../Types/GeometryNodeSetMaterial.md) | Assign a material to geometry elements | 0 | 2 |
| [GeometryNodeSetMaterialIndex](../Types/GeometryNodeSetMaterialIndex.md) | Set the material index for each selected geometry element | 0 | 2 |
| [GeometryNodeSetPointRadius](../Types/GeometryNodeSetPointRadius.md) | Set the display size of point cloud points | 0 | 2 |
| [GeometryNodeSetPosition](../Types/GeometryNodeSetPosition.md) | Set the location of each point | 0 | 2 |
| [GeometryNodeSetShadeSmooth](../Types/GeometryNodeSetShadeSmooth.md) | Control the smoothness of mesh normals around each face by changing the "shade smooth" attribute | 1 | 2 |
| [GeometryNodeSetSplineCyclic](../Types/GeometryNodeSetSplineCyclic.md) | Control whether each spline loops back on itself by changing the "cyclic" attribute | 0 | 2 |
| [GeometryNodeSetSplineResolution](../Types/GeometryNodeSetSplineResolution.md) | Control how many evaluated points should be generated on every curve segment | 0 | 2 |
| [GeometryNodeSimulationInput](../Types/GeometryNodeSimulationInput.md) | Input data for the simulation zone | 1 | 3 |
| [GeometryNodeSimulationOutput](../Types/GeometryNodeSimulationOutput.md) | Output data from the simulation zone | 3 | 2 |
| [GeometryNodeSortElements](../Types/GeometryNodeSortElements.md) | Rearrange geometry elements, changing their indices | 1 | 2 |
| [GeometryNodeSplineLength](../Types/GeometryNodeSplineLength.md) | Retrieve the total length of each spline, as a distance or as a number of points | 0 | 2 |
| [GeometryNodeSplineParameter](../Types/GeometryNodeSplineParameter.md) | Retrieve how far along each spline a control point is | 0 | 2 |
| [GeometryNodeSplitEdges](../Types/GeometryNodeSplitEdges.md) | Duplicate mesh edges and break connections with the surrounding faces | 0 | 2 |
| [GeometryNodeSplitToInstances](../Types/GeometryNodeSplitToInstances.md) | Create separate geometries containing the elements from the same group | 1 | 2 |
| [GeometryNodeStoreNamedAttribute](../Types/GeometryNodeStoreNamedAttribute.md) | Store the result of a field on a geometry as an attribute with the specified name | 2 | 2 |
| [GeometryNodeStoreNamedGrid](../Types/GeometryNodeStoreNamedGrid.md) | Store grid data in a volume geometry with the specified name | 1 | 2 |
| [GeometryNodeStringJoin](../Types/GeometryNodeStringJoin.md) | Combine any number of input strings | 0 | 2 |
| [GeometryNodeStringToCurves](../Types/GeometryNodeStringToCurves.md) | Generate a paragraph of text with a specific font, using a curve instance to store each character | 5 | 2 |
| [GeometryNodeSubdivideCurve](../Types/GeometryNodeSubdivideCurve.md) | Dividing each curve segment into a specified number of pieces | 0 | 2 |
| [GeometryNodeSubdivideMesh](../Types/GeometryNodeSubdivideMesh.md) | Divide mesh faces into smaller ones without changing the shape or volume, using linear interpolation to place the new vertices | 0 | 2 |
| [GeometryNodeSubdivisionSurface](../Types/GeometryNodeSubdivisionSurface.md) | Divide mesh faces to form a smooth surface, using the Catmull-Clark subdivision method | 2 | 2 |
| [GeometryNodeSwitch](../Types/GeometryNodeSwitch.md) | Switch between two inputs | 1 | 2 |
| [GeometryNodeTool3DCursor](../Types/GeometryNodeTool3DCursor.md) | The scene's 3D cursor location and rotation | 0 | 2 |
| [GeometryNodeToolActiveElement](../Types/GeometryNodeToolActiveElement.md) | Active element indices of the edited geometry, for tool execution | 1 | 2 |
| [GeometryNodeToolFaceSet](../Types/GeometryNodeToolFaceSet.md) | Each face's sculpt face set value | 0 | 2 |
| [GeometryNodeToolMousePosition](../Types/GeometryNodeToolMousePosition.md) | Retrieve the position of the mouse cursor | 0 | 2 |
| [GeometryNodeToolSelection](../Types/GeometryNodeToolSelection.md) | User selection of the edited geometry, for tool execution | 0 | 2 |
| [GeometryNodeToolSetFaceSet](../Types/GeometryNodeToolSetFaceSet.md) | Set sculpt face set values for faces | 0 | 2 |
| [GeometryNodeToolSetSelection](../Types/GeometryNodeToolSetSelection.md) | Set selection of the edited geometry, for tool execution | 2 | 2 |
| [GeometryNodeTransform](../Types/GeometryNodeTransform.md) | Translate, rotate or scale the geometry | 1 | 2 |
| [GeometryNodeTranslateInstances](../Types/GeometryNodeTranslateInstances.md) | Move top-level geometry instances in local or global space | 0 | 2 |
| [GeometryNodeTree](../Types/GeometryNodeTree.md) | Node tree consisting of linked nodes used for geometries | 9 | 0 |
| [GeometryNodeTriangulate](../Types/GeometryNodeTriangulate.md) | Convert all faces in a mesh to triangular faces | 2 | 2 |
| [GeometryNodeTrimCurve](../Types/GeometryNodeTrimCurve.md) | Shorten curves by removing portions at the start or end | 1 | 2 |
| [GeometryNodeUVPackIslands](../Types/GeometryNodeUVPackIslands.md) | Scale islands of a UV map and move them so they fill the UV space as much as possible | 0 | 2 |
| [GeometryNodeUVUnwrap](../Types/GeometryNodeUVUnwrap.md) | Generate a UV map based on seam edges | 1 | 2 |
| [GeometryNodeVertexOfCorner](../Types/GeometryNodeVertexOfCorner.md) | Retrieve the vertex each face corner is attached to | 0 | 2 |
| [GeometryNodeViewer](../Types/GeometryNodeViewer.md) | Display the input data in the Spreadsheet Editor | 2 | 2 |
| [GeometryNodeViewportTransform](../Types/GeometryNodeViewportTransform.md) | Retrieve the view direction and location of the 3D viewport | 0 | 2 |
| [GeometryNodeVolumeCube](../Types/GeometryNodeVolumeCube.md) | Generate a dense volume with a field that controls the density at each grid voxel based on its position | 0 | 2 |
| [GeometryNodeVolumeToMesh](../Types/GeometryNodeVolumeToMesh.md) | Generate a mesh on the "surface" of a volume | 1 | 2 |
| [GeometryNodeWarning](../Types/GeometryNodeWarning.md) | Create custom warnings in node groups | 1 | 2 |
