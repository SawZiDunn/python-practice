"""

Hotel
id, name, 


Booking
id, check_in, check_out,

has_conflict(this, another)



BookingManager
bookings: List[Booking], hotels: List[Hotel], 

create_hotel(), book_hotel(id, check_in, check_out), cancel_booking()
"""
from typing import List
class Hotel:
    hotel_id = 0
    def __init__(self, name):
        
        self.name = name
        Hotel.hotel_id += 1
        self.id = Hotel.hotel_id

    def get_id(self):
        return self.id

    def get_hotel(self):
        print(f"Hotel - {self.id}: {self.name}")


class Booking:
    id = 0
    def __init__(self, hotel_id, check_in, check_out):
        self.hotel_id = hotel_id
        self.check_in = check_in
        self.check_out = check_out

        Booking.id += 1
        self.id = Booking.id

    def get_id(self):
        return self.id

    def has_conflict(self, another: Booking):
        if not (self.check_in > another.check_out or self.check_out < another.check_in):
            return True
        return False

    def print_booking(self):
        print(f"Booking ID: {self.id} | {self.check_in} -> {self.check_out}")


class BookingManager:
    def __init__(self):
        self.bookings: List[Booking] = list()
        self.hotels: List[Hotel] = list()

    def create_hotel(self, hotel_name: str):
        new_hotel = Hotel(hotel_name)
        self.hotels.append(new_hotel)

    def create_booking(self, hotel_id, check_in, check_out):
        if check_in <= 0 or check_in > 365 or check_out <= 0 or check_out > 365:
            print("Check-in and Check-out must be withing 0 to 365.")
            return

        if check_in <= check_out:
            print("Check-out must be greater than Check-in.")
            return

        hotel_index = -1
        for h in range(len(self.hotels)):
            if self.hotels[h].get_id() == hotel_id:
                hotel_index = h
        if hotel_index == -1:
            print(f"Hotel ID: {hotel_id} not found in the hotel list.")
            return
        
        new_booking = Booking(hotel_id, check_in, check_out)

        for b in self.bookings:
            if b.hotel_id == hotel_id and b.has_conflict(new_booking):
                print(f"Date conflict: Hotel {self.hotels[hotel_index].name} is already booked from {b.check_in} to {b.check_out}")
                Booking.id -= 1
                return
        self.bookings.append(new_booking)

    def cancel_booking(self, hotel_id, booking_id):

        hotel_index = -1
        for h in range(len(self.hotels)):
            if self.hotels[h].get_id() == hotel_id:
                hotel_index = h
        if hotel_index == -1:
            print(f"Hotel ID: {hotel_id} not found in the hotel list.")
            return
        
        for i in range(len(self.bookings)):
            if self.bookings[i].get_id == booking_id:
                self.bookings.pop(i)
                Booking.id -= 1
                return

        print(f"Booking ID: {booking_id} not found in hotel {self.hotels[hotel_index].name}")

    def print_list(self):
        for h in self.hotels:
            h.get_hotel()
            for b in self.bookings:
                if h.get_id() == b.hotel_id:
                    b.print_booking()
            print()
            


if __name__ == "__main__":
    x = input().strip()
    n = int(x)

    bookingManager = BookingManager()


    for i in range(n):
        command = input().strip()
        if not command:
            continue
        command = command.split(" ")

        if command[0] == "create":
            bookingManager.create_hotel(command[2])
            
        elif command[0] == "book":
            bookingManager.create_booking(int(command[1]), int(command[2]), int(command[3]))
        elif command[0] == "cancel":
            bookingManager.cancel_booking(int(command[1]), int(command[2]))
        else:
            print("Invalid Command")
    bookingManager.print_list()
        