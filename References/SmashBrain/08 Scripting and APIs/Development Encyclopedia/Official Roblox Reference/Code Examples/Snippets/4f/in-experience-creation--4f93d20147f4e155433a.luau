            local function recolorTexture(
            	meshPart: MeshPart,
            	color: Color3
            )
            	local bodyPartTexture = AssetService:CreateEditableImageAsync(meshPart.TextureID)
            	meshPart.TextureContent = Content.fromObject(bodyPartTexture)

            	bodyPartTexture:DrawRectangle(
            		Vector2.new(0, 0),
            		bodyPartTexture.Size,
            		color,
            		0,
            		Enum.ImageCombineType.Overwrite
            	)
            end

            local function applySticker(
            	meshPart: MeshPart,
            	textureCoordinate: Vector2,
            	stickerId: TextureId
            )
            	local bodyPartTexture = AssetService:CreateEditableImageAsync(meshPart.TextureID)
            	meshPart.TextureContent = Content.fromObject(bodyPartTexture)

            	local stickerTexture = AssetService:CreateEditableImageAsync(stickerId)
            	bodyPartTexture:DrawImage(textureCoordinate, stickerTexture, Enum.ImageCombineType.BlendSourceOver)
            end

            local function applyStickerProjected(
              meshPart: MeshPart,
              targetMesh: EditableMesh,
              stickerId: TextureId,
              raycastHitPos: Vector3
            )
              local bodyPartTexture = AssetService:CreateEditableImageAsync(meshPart.TextureID)

              local relativePos = meshPart.CFrame:PointToWorldSpace(raycastHitPos)
              local direction = (workspace.CurrentCamera.CFrame.Position - relativePos).Unit

              local projectionParams: ProjectionParams = {
                  Direction = meshPart.CFrame:VectorToObjectSpace(direction),
                  Position = meshPart.CFrame:PointToObjectSpace(relativePos),
                  Size = Vector3.new(1, 1, 1),
                  Up = meshPart.CFrame:VectorToObjectSpace(Vector3.new(0, 1, 0)),
              }

              local stickerTexture = AssetService:CreateEditableImageAsync(stickerId)
              local localBrushConfig: BrushConfig = {
                  Decal = stickerTexture,
                  ColorBlendType = Enum.ImageCombineType.BlendSourceOver,
                  AlphaBlendType = Enum.ImageAlphaType.Default,
                  BlendIntensity = 1,
                  FadeAngle = 90.0
              }

              bodyPartTexture:DrawImageProjected(targetMesh, projectionParams, localBrushConfig)
            end
            