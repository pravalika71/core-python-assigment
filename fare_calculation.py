def calculate_fare(distance):
    base_fare = 50
    distance_fare = 10 * distance
    return base_fare + distance_fare

trips = [5, 10, 3]
total = 0

for i, d in enumerate(trips, 1):
    fare = calculate_fare(d)
    print(f"Trip {i}: ${fare}")
    total += fare

print(f"Total Fare: ${total}")
