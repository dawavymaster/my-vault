local success, result = pcall(function()
    return AdService:GetCampaignEligibilityAsync("your-campaign-id")
end)

if success and result.IsEligible then
    print("The local player is eligible to see your campaign!")
else
    print("The local player is not eligible— your campaign may not be shown to this player.")
end
