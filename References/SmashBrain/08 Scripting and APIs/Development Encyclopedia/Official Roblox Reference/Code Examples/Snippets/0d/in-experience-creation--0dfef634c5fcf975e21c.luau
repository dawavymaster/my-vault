        local function deformBodyPart(
        	meshPart: MeshPart,
        	controlPointCenter: Vector3,
        	controlPointRadius: number,
        	controlPointDeformation: Vector3
        )
        	local wrapTarget = meshPart:FindFirstChildWhichIsA("WrapTarget")
        	local cageMeshId = wrapTarget.CageMeshId
        	local wrapDeformer = Instance.new("WrapDeformer")
        	wrapDeformer.Parent = meshPart

        	local cageEditableMesh = AssetService:CreateEditableMeshAsync(cageMeshId)
        	local verticesWithinSphere =
        		cageEditableMesh:FindVerticesWithinSphere(controlPointCenter, controlPointRadius)
        	for _, vertexId in verticesWithinSphere do
        		local vertexPosition = cageEditableMesh:GetPosition(vertexId)
        		cageEditableMesh:SetPosition(vertexId, vertexPosition + controlPointDeformation)
        	end

        	wrapDeformer:SetCageMeshContent(Content.fromObject(cageEditableMesh))
        end
        