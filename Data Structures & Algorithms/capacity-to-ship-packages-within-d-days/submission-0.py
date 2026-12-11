class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # Packages must to divliered in order
        # Need to find the min weight capacity of the ship

        def canShip(capacity: int) -> bool:
            d = days
            shipment = 0
            for w in weights:
                shipment += w
                if shipment > capacity:
                    shipment = w
                    d -= 1
            return True if d >= 1 else False

        low, high = max(weights), sum(weights)

        while low < high:
            mid = low + (high - low) // 2
            ship = canShip(mid)

            if ship:
                high = mid
            else:
                low = mid + 1
        
        return low