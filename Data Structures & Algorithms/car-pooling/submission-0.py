class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        changes = {}

        for passengers, start, end in trips:
            changes[start] = changes.get(start, 0) + passengers
            changes[end] = changes.get(end, 0) - passengers

        changes = dict(sorted(changes.items()))
                
        numPassengers = 0
        for location, change in changes.items():
            numPassengers += change
            if numPassengers > capacity:
                return False
        
        return True