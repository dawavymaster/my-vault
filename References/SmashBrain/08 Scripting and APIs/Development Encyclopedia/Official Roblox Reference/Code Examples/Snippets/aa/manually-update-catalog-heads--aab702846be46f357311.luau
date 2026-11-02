   local AssetService = game:GetService("AssetService")
   local Players = game:GetService("Players")

   local function createExportFromHeadAssetId(assetId: number)
     local hd = Instance.new("HumanoidDescription")
     hd.Head = assetId

     local char = Players:CreateHumanoidModelFromDescriptionAsync(hd, Enum.HumanoidRigType.R15)
     local headMesh = char.Head :: MeshPart
     headMesh.Size = headMesh.MeshSize
     headMesh.CFrame = CFrame.identity
     headMesh.Locked = false

     local exportModel = Instance.new("Model", workspace)
     exportModel.Name = "ExportThisAsGLTF"
     headMesh.Parent = exportModel
   end

   local function getOutfitId(bundleInfo)
     for _, item in pairs(bundleInfo.Items) do
       if item.Type == "UserOutfit" then
         return item.Id
       end
     end
     error("Could not find outfit ID")
   end
   local function createExportFromBodyBundleId(bundleId: number)
     local bundleInfo = AssetService:GetBundleDetailsAsync(bundleId)
     local outfitId = getOutfitId(bundleInfo)
     local hd = Players:GetHumanoidDescriptionFromOutfitIdAsync(outfitId)
     local char = Players:CreateHumanoidModelFromDescriptionAsync(hd, Enum.HumanoidRigType.R15)
     char:PivotTo(CFrame.identity)
     char.Name = "ExportThisAsGLTF"
     char.Parent = workspace
   end

   -- createExportFromHeadAssetId(your_asset_id)
   -- createExportFromBodyBundleId(your_bundle_id)
   