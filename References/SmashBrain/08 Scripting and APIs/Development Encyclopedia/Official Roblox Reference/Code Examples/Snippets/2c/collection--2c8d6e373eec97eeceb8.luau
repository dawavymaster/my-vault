  local CollectionService = game:GetService("CollectionService")

  local collection = CollectionService:CreateCollection("Part")

  function collection.OnTouched(part, otherPart)
  	print(part, otherPart)
  end
  