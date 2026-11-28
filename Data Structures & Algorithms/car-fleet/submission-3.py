class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        cars = [(p, s) for p,s in zip(position, speed)]

        cars.sort(key=lambda car: car[0])

        n_fleets=1

        arrival_time = (target - cars[-1][0])/cars[-1][1]
        for i in range(len(cars)-2,-1,-1):
            new_arrival_time = (target - cars[i][0])/cars[i][1]

            if new_arrival_time > arrival_time:
                n_fleets += 1
                arrival_time = new_arrival_time
        return n_fleets
            