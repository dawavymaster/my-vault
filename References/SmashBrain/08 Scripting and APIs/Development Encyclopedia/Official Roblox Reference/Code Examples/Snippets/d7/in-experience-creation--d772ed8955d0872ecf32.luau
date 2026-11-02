        local AssetService = game:GetService("AssetService")

        local function setupBodyPart(meshPart, wrapTarget)
        	-- Create and attach a WrapDeformer to the MeshPart
        	local wrapDeformer = Instance.new("WrapDeformer")
        	wrapDeformer.Parent = meshPart

        	-- Create an editable mesh for the wrap target's cage mesh
        	local cageEditableMesh: EditableMesh =
        		AssetService:CreateEditableMeshAsync(Content.fromUri(wrapTarget.CageMeshId), {
        			FixedSize = true,
        		})

        	-- Assign the cage mesh to the WrapDeformer
        	wrapDeformer:SetCageMeshContent(Content.fromObject(cageEditableMesh))
        end

        local function setupRigidMesh(meshPart)
        	-- Create an editable mesh from the original MeshPart
        	local editableMesh = AssetService:CreateEditableMeshAsync(Content.fromUri(meshPart.MeshId), {
        		FixedSize = true,
        	})

        	-- Generate a new MeshPart from the editable mesh
        	local newMeshPart = AssetService:CreateMeshPartAsync(Content.fromObject(editableMesh))

        	-- Copy size, position, and texture from the original MeshPart
        	newMeshPart.Size = meshPart.Size
        	newMeshPart.CFrame = meshPart.CFrame
        	newMeshPart.TextureContent = meshPart.TextureContent

        	-- Apply the new MeshPart back to the original
        	meshPart:ApplyMesh(newMeshPart)
        end

        local function setupMeshTexture(meshPart, textureIdToEditableImageMap)
        	-- If EditableImage already exists for this TextureID, resuse it rather than making a new one
        	if textureIdToEditableImageMap[meshPart.TextureID] then
        		meshPart.TextureContent =
        			Content.fromObject(textureIdToEditableImageMap[meshPart.TextureID])
        		return
        	end

        	-- Create a new EditableImage and apply it as the texture content
        	local editableImage = AssetService:CreateEditableImageAsync(Content.fromUri(meshPart.TextureID))
        	textureIdToEditableImageMap[meshPart.TextureID] = editableImage
        	meshPart.TextureContent = Content.fromObject(editableImage)
        end

        local function setupModel(model)
        	-- Map for reusing EditableImage instances by texture ID
        	local textureIdToEditableImageMap = {}
        	for _, descendant in model:GetDescendants() do
        		if not descendant:IsA("MeshPart") then
        			continue
        		end

        		-- Configure MeshPart based on WrapTarget presence
        		-- If WrapTarget is present, add a WrapDeformer child with an EditableMesh
        		-- Otherwise, apply EditableMesh to the MeshPart directly
        		local wrapTarget = descendant:FindFirstChildOfClass("WrapTarget")
        		if wrapTarget then
        			setupBodyPart(descendant, wrapTarget)
        		else
        			setupRigidMesh(descendant)
        		end

        		-- Configure the EditableImage for the MeshPart
        		setupMeshTexture(descendant, textureIdToEditableImageMap)
        	end
        end
        