  local CollectionService = game:GetService("CollectionService")

  local collection = CollectionService:CreateCollection("Part")

  function collection.OnPropertyChanged.Color(instance)
  	print(instance)
  end
  