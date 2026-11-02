{
  RobuxSpent: number
  Items: {
    {
      type: MarketplaceProductType,
      id: string,
      status: MarketplaceItemPurchaseStatus
    },
    ...
  }
}
