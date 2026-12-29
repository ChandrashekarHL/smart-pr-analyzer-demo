// Cheapest prices first, for the "lowest price" filter.
export function sortPrices(pricesCents: number[]): number[] {
  return pricesCents.sort();
}
