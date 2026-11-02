  local CollectionService = game:GetService("CollectionService")

  local collection = CollectionService:CreateCollection("Humanoid")

  function collection.OnAttributeChanged.CharacterHealth(instance)
  	print(instance)
  end
  