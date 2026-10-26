# 4080: Design Bus Booking System
# https://leetcode.com/problems/design-bus-seat-booking-system/description/

class BusBooking:
    def __init__(self, n: int):
        self.n = n
        self.total_time = 0
        self.min_time = 0
        self.seats_matrix = [[0 for _ in range(6)] for _ in range(self.n + 1)]

    def toggle(self, seat: str) -> None:
        seat_row = int(seat[1:])
        seat_col = self.convert_seat_letter(seat)
        if self.seats_matrix[seat_row][seat_col] > 0:
            self.freeSeat(seat_row, seat_col)
        else:
            self.bookSeat(seat_row, seat_col)

    def freeSeat(self, seat_row, seat_col):
        cost = self.seats_matrix[seat_row][seat_col]
        self.total_time -= cost
        self.seats_matrix[seat_row][seat_col] = 0
        self.min_time -= 1

    def bookSeat(self, seat_row, seat_col):
        self.total_time += 1
        self.min_time += 1
        # Case 1: Window seat A, when B is occupied
        if seat_col == 1 and self.seats_matrix[seat_row][2]:
            self.total_time += 2
            self.seats_matrix[seat_row][seat_col] = 3
        # Case 2: Window seat D, when C is occupied
        elif seat_col == 4 and self.seats_matrix[seat_row][3]:
            self.total_time += 2
            self.seats_matrix[seat_row][seat_col] = 3
        else:
            self.seats_matrix[seat_row][seat_col] = 1

    def convert_seat_letter(self, seat: str) -> int:
        seat_letter = seat[0]
        if seat_letter == 'A':
            return 1
        elif seat_letter == 'B':
            return 2
        elif seat_letter == 'C':
            return 3
        else:
            return 4

    def getTotalTime(self) -> int:
        return self.total_time

    def getMinTime(self) -> int:
        return self.min_time


# Your BusBooking object will be instantiated and called as such:
# obj = BusBooking(n)
# obj.toggle(seat)
# param_2 = obj.getTotalTime()
# param_3 = obj.getMinTime()
