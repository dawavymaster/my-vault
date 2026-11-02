---
title: "Godot 4.7 - RefCounted"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_refcounted.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_refcounted.rst) · [Unmodified local source](../../Source%20Files/classes/class_refcounted.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RefCounted


**Inherits:** [Object](class_object.md)

**Inherited By:** [AESContext](class_aescontext.md), [AStar2D](class_astar2d.md), [AStar3D](class_astar3d.md), [AStarGrid2D](class_astargrid2d.md), [AudioEffectInstance](https://docs.godotengine.org/en/4.7/classes/class_audioeffectinstance.html), [AudioSample](https://docs.godotengine.org/en/4.7/classes/class_audiosample.html), [AudioSamplePlayback](https://docs.godotengine.org/en/4.7/classes/class_audiosampleplayback.html), [AudioStreamPlayback](class_audiostreamplayback.md), [CameraFeed](class_camerafeed.md), [CharFXTransform](class_charfxtransform.md), [ConfigFile](class_configfile.md), [Crypto](class_crypto.md), [DirAccess](class_diraccess.md), [DTLSServer](class_dtlsserver.md), [EditorContextMenuPlugin](class_editorcontextmenuplugin.md), [EditorDebuggerPlugin](class_editordebuggerplugin.md), [EditorDebuggerSession](class_editordebuggersession.md), [EditorExportPlatform](class_editorexportplatform.md), [EditorExportPlugin](class_editorexportplugin.md), [EditorExportPreset](class_editorexportpreset.md), [EditorFeatureProfile](class_editorfeatureprofile.md), [EditorFileSystemImportFormatSupportQuery](https://docs.godotengine.org/en/4.7/classes/class_editorfilesystemimportformatsupportquery.html), [EditorInspectorPlugin](class_editorinspectorplugin.md), [EditorResourceConversionPlugin](class_editorresourceconversionplugin.md), [EditorResourcePreviewGenerator](class_editorresourcepreviewgenerator.md), [EditorResourceTooltipPlugin](class_editorresourcetooltipplugin.md), [EditorSceneFormatImporter](class_editorsceneformatimporter.md), [EditorScenePostImport](class_editorscenepostimport.md), [EditorScenePostImportPlugin](class_editorscenepostimportplugin.md), [EditorScript](class_editorscript.md), [EditorTranslationParserPlugin](class_editortranslationparserplugin.md), [EncodedObjectAsID](https://docs.godotengine.org/en/4.7/classes/class_encodedobjectasid.html), [ENetConnection](class_enetconnection.md), [EngineProfiler](https://docs.godotengine.org/en/4.7/classes/class_engineprofiler.html), [Expression](class_expression.md), [FileAccess](class_fileaccess.md), [GDScriptTextDocument](class_gdscripttextdocument.md), [GDScriptWorkspace](https://docs.godotengine.org/en/4.7/classes/class_gdscriptworkspace.html), [GLTFObjectModelProperty](class_gltfobjectmodelproperty.md), [HashingContext](class_hashingcontext.md), [HMACContext](class_hmaccontext.md), [HTTPClient](class_httpclient.md), [ImageFormatLoader](https://docs.godotengine.org/en/4.7/classes/class_imageformatloader.html), [JavaClass](https://docs.godotengine.org/en/4.7/classes/class_javaclass.html), [JavaObject](https://docs.godotengine.org/en/4.7/classes/class_javaobject.html), [JavaScriptObject](https://docs.godotengine.org/en/4.7/classes/class_javascriptobject.html), [KinematicCollision2D](class_kinematiccollision2d.md), [KinematicCollision3D](class_kinematiccollision3d.md), [Lightmapper](https://docs.godotengine.org/en/4.7/classes/class_lightmapper.html), [Logger](class_logger.md), [MeshConvexDecompositionSettings](class_meshconvexdecompositionsettings.md), [MeshDataTool](class_meshdatatool.md), [MultiplayerAPI](class_multiplayerapi.md), [Mutex](class_mutex.md), [NavigationPathQueryParameters2D](class_navigationpathqueryparameters2d.md), [NavigationPathQueryParameters3D](class_navigationpathqueryparameters3d.md), [NavigationPathQueryResult2D](class_navigationpathqueryresult2d.md), [NavigationPathQueryResult3D](class_navigationpathqueryresult3d.md), [Node3DGizmo](https://docs.godotengine.org/en/4.7/classes/class_node3dgizmo.html), [OggPacketSequencePlayback](https://docs.godotengine.org/en/4.7/classes/class_oggpacketsequenceplayback.html), [OpenXRAPIExtension](class_openxrapiextension.md), [OpenXRFutureResult](class_openxrfutureresult.md), [OpenXRSpatialCapabilityConfigurationBaseHeader](https://docs.godotengine.org/en/4.7/classes/class_openxrspatialcapabilityconfigurationbaseheader.html), [OpenXRSpatialComponentData](https://docs.godotengine.org/en/4.7/classes/class_openxrspatialcomponentdata.html), [OpenXRStructureBase](https://docs.godotengine.org/en/4.7/classes/class_openxrstructurebase.html), [PackedDataContainerRef](https://docs.godotengine.org/en/4.7/classes/class_packeddatacontainerref.html), [PacketPeer](class_packetpeer.md), [PCKPacker](class_pckpacker.md), [PhysicsPointQueryParameters2D](class_physicspointqueryparameters2d.md), [PhysicsPointQueryParameters3D](class_physicspointqueryparameters3d.md), [PhysicsRayQueryParameters2D](class_physicsrayqueryparameters2d.md), [PhysicsRayQueryParameters3D](class_physicsrayqueryparameters3d.md), [PhysicsShapeQueryParameters2D](class_physicsshapequeryparameters2d.md), [PhysicsShapeQueryParameters3D](class_physicsshapequeryparameters3d.md), [PhysicsTestMotionParameters2D](class_physicstestmotionparameters2d.md), [PhysicsTestMotionParameters3D](class_physicstestmotionparameters3d.md), [PhysicsTestMotionResult2D](class_physicstestmotionresult2d.md), [PhysicsTestMotionResult3D](class_physicstestmotionresult3d.md), [RandomNumberGenerator](class_randomnumbergenerator.md), [RDAccelerationStructureGeometry](class_rdaccelerationstructuregeometry.md), [RDAccelerationStructureInstance](https://docs.godotengine.org/en/4.7/classes/class_rdaccelerationstructureinstance.html), [RDAttachmentFormat](https://docs.godotengine.org/en/4.7/classes/class_rdattachmentformat.html), [RDFramebufferPass](class_rdframebufferpass.md), [RDHitGroup](https://docs.godotengine.org/en/4.7/classes/class_rdhitgroup.html), [RDPipelineColorBlendState](https://docs.godotengine.org/en/4.7/classes/class_rdpipelinecolorblendstate.html), [RDPipelineColorBlendStateAttachment](class_rdpipelinecolorblendstateattachment.md), [RDPipelineDepthStencilState](class_rdpipelinedepthstencilstate.md), [RDPipelineMultisampleState](class_rdpipelinemultisamplestate.md), [RDPipelineRasterizationState](class_rdpipelinerasterizationstate.md), [RDPipelineShader](https://docs.godotengine.org/en/4.7/classes/class_rdpipelineshader.html), [RDPipelineSpecializationConstant](https://docs.godotengine.org/en/4.7/classes/class_rdpipelinespecializationconstant.html), [RDSamplerState](class_rdsamplerstate.md), [RDShaderSource](class_rdshadersource.md), [RDTextureFormat](class_rdtextureformat.md), [RDTextureView](https://docs.godotengine.org/en/4.7/classes/class_rdtextureview.html), [RDUniform](https://docs.godotengine.org/en/4.7/classes/class_rduniform.html), [RDVertexAttribute](class_rdvertexattribute.md), [RegEx](class_regex.md), [RegExMatch](class_regexmatch.md), [RenderSceneBuffers](https://docs.godotengine.org/en/4.7/classes/class_renderscenebuffers.html), [RenderSceneBuffersConfiguration](class_renderscenebuffersconfiguration.md), [Resource](class_resource.md), [ResourceFormatLoader](class_resourceformatloader.md), [ResourceFormatSaver](class_resourceformatsaver.md), [ResourceImporter](class_resourceimporter.md), [SceneState](class_scenestate.md), [SceneTreeTimer](https://docs.godotengine.org/en/4.7/classes/class_scenetreetimer.html), [ScriptBacktrace](class_scriptbacktrace.md), [Semaphore](class_semaphore.md), [SkinReference](class_skinreference.md), [SocketServer](https://docs.godotengine.org/en/4.7/classes/class_socketserver.html), [StreamPeer](class_streampeer.md), [SurfaceTool](class_surfacetool.md), [TextLine](class_textline.md), [TextParagraph](class_textparagraph.md), [TextServer](class_textserver.md), [Thread](class_thread.md), [TLSOptions](class_tlsoptions.md), [TranslationDomain](class_translationdomain.md), [TriangleMesh](class_trianglemesh.md), [Tween](class_tween.md), [Tweener](https://docs.godotengine.org/en/4.7/classes/class_tweener.html), [UDPServer](class_udpserver.md), [UPNP](class_upnp.md), [UPNPDevice](class_upnpdevice.md), [WeakRef](https://docs.godotengine.org/en/4.7/classes/class_weakref.html), [WebRTCPeerConnection](class_webrtcpeerconnection.md), [XMLParser](class_xmlparser.md), [XRInterface](class_xrinterface.md), [XRPose](class_xrpose.md), [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html), [ZIPPacker](class_zippacker.md), [ZIPReader](class_zipreader.md)

Base class for reference-counted objects.



## Description


Base class for any object that keeps a reference count. [Resource](class_resource.md) and many other helper objects inherit this class.

Unlike other [Object](class_object.md) types, **RefCounted**\ s keep an internal reference counter so that they are automatically released when no longer in use, and only then. **RefCounted**\ s therefore do not need to be freed manually with [Object.free()](class_object.md).

**RefCounted** instances caught in a cyclic reference will **not** be freed automatically. For example, if a node holds a reference to instance `A`, which directly or indirectly holds a reference back to `A`, `A`'s reference count will be 2. Destruction of the node will leave `A` dangling with a reference count of 1, and there will be a memory leak. To prevent this, one of the references in the cycle can be made weak with [@GlobalScope.weakref()](class_@globalscope.md).

In the vast majority of use cases, instantiating and using **RefCounted**-derived types is all you need to do. The methods provided in this class are only for advanced users, and can cause issues if misused.

**Note:** In C#, reference-counted objects will not be freed instantly after they are no longer in use. Instead, garbage collection will run periodically and will free reference-counted objects that are no longer in use. This means that unused ones will remain in memory for a while before being removed.



## Tutorials


- [When and how to avoid using nodes for everything](../tutorials/best_practices/node_alternatives.md)



## Methods




```text
+-------------------------+---------------------------------------------------------------------------------------+
| :ref:`int<class_int>`   | :ref:`get_reference_count<class_RefCounted_method_get_reference_count>`\ (\ ) |const| |
+-------------------------+---------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`init_ref<class_RefCounted_method_init_ref>`\ (\ )                               |
+-------------------------+---------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`reference<class_RefCounted_method_reference>`\ (\ )                             |
+-------------------------+---------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`unreference<class_RefCounted_method_unreference>`\ (\ )                         |
+-------------------------+---------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns the current reference count.


----




Initializes the internal reference counter. Use this only if you really know what you are doing.

Returns whether the initialization was successful.


----




Increments the internal reference counter. Use this only if you really know what you are doing.

Returns `true` if the increment was successful, `false` otherwise.


----




Decrements the internal reference counter. Use this only if you really know what you are doing.

Returns `true` if the object should be freed after the decrement, `false` otherwise.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [AESContext](class_aescontext.md) · [AStar2D](class_astar2d.md) · [AStar3D](class_astar3d.md) · [AStarGrid2D](class_astargrid2d.md) · [AudioStreamPlayback](class_audiostreamplayback.md) · [CameraFeed](class_camerafeed.md) · [CharFXTransform](class_charfxtransform.md) · [ConfigFile](class_configfile.md) · [Crypto](class_crypto.md) · [DirAccess](class_diraccess.md) · [DTLSServer](class_dtlsserver.md) · [EditorContextMenuPlugin](class_editorcontextmenuplugin.md) · [EditorDebuggerPlugin](class_editordebuggerplugin.md) · [EditorDebuggerSession](class_editordebuggersession.md) · [EditorExportPlatform](class_editorexportplatform.md) · [EditorExportPlugin](class_editorexportplugin.md) · [EditorExportPreset](class_editorexportpreset.md) · [EditorFeatureProfile](class_editorfeatureprofile.md) · [EditorInspectorPlugin](class_editorinspectorplugin.md) · [EditorResourceConversionPlugin](class_editorresourceconversionplugin.md) · [EditorResourcePreviewGenerator](class_editorresourcepreviewgenerator.md) · [EditorResourceTooltipPlugin](class_editorresourcetooltipplugin.md) · [EditorSceneFormatImporter](class_editorsceneformatimporter.md)
