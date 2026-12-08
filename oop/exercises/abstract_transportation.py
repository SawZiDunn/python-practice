from abc import ABC, abstractmethod

class Transportation(ABC):
    def __init__(self, start_place, end_place, distance) -> None:
        if self.__class__ == Transportation:
            raise NotImplementedError
        super().__init__()
        self.start_place = start_place
        self.end_place = end_place
        self.distance = distance

    @abstractmethod
    def find_cost(self):
        """Abstract method; derived classes must override"""
        raise NotImplementedError
        # pass

class Walk(Transportation):
    def __init__(self, start_place, end_place, distance) -> None:
        Transportation.__init__(start_place, end_place, distance)

    def find_cost(self):
        return 0

class Taxi(Transportation):
    def __init__(self, start_place, end_place, distance) -> None:
        super().__init__(start_place, end_place, distance)
    
    def find_cost(self):
        return self.distance * 40

class Train(Transportation):
    def __init__(self, start_place, end_place, distance, station) -> None:
        super().__init__(start_place, end_place, distance)
        self.station = station

    def find_cost(self):
        return self.distance * 5 * self.station

def main():
    walk = Walk("KMITL", "Lawson at KMITL", 0.6)
    taxi = Taxi("Lawson at KMITL", "Ladkrabang Station", 5)
    train = Train("Ladkrabang Station", "Phayathai Station", 40, 6)
    taxi1 = Taxi("Phayathai Station", "The British Council", 3)

    print(f"Total Cost from {walk.start_place} to {walk.end_place}: {walk.find_cost()} Baht")
    print(f"Total Cost from {taxi.start_place} to {taxi.end_place}: {taxi.find_cost()} Baht")
    print(f"Total Cost from {train.start_place} to {train.end_place}: {train.find_cost()} Baht")
    print(f"Total Cost from {taxi1.start_place} to {taxi1.end_place}: {taxi1.find_cost()} Baht")

    
    travel_cost = 0

    trip = [Walk("KMITL", "KMITL SCB Bank", 0.6),
            Taxi("KMITL SCB Bank", "Ladkrabang Station", 5),
            Train("Ladkrabang Station", "Payathai Station", 40, 6),
            Taxi("Payathai Station", "The British Council", 3)]

    for travel in trip:
        travel_cost += travel.find_cost()

    print(travel_cost)
main()


