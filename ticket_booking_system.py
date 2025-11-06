def book_seat(booked_seats, total_seats, seat_number):
    if seat_number in booked_seats:
        print(f"Seat {seat_number} is already booked.")
    elif seat_number < 1 or seat_number > total_seats:
        print(f"Seat {seat_number} is invalid.")
    else:
        booked_seats.append(seat_number)
        print(f"Seat {seat_number} has been successfully booked.")


def cancel_seat(booked_seats, seat_number):
    if seat_number in booked_seats:
        booked_seats.remove(seat_number)
        print(f"Seat {seat_number} booking has been cancelled.")
    else:
        print(f"Seat {seat_number} was not booked.")


def get_available_seats(total_seats, booked_seats):
    return [seat for seat in range(1, total_seats + 1) if seat not in booked_seats]


# Example Input
total_seats = 10
booked_seats = [2, 5, 7]
book_seat_num = 3
cancel_seat_num = 5

# Perform operations
book_seat(booked_seats, total_seats, book_seat_num)
cancel_seat(booked_seats, cancel_seat_num)

# Show available seats
available_seats = get_available_seats(total_seats, booked_seats)
print("Available seats:", available_seats)
