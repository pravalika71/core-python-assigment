def calculate_average_marks(students):
    averages = {}
    for name, marks in students.items():
        avg = sum(marks) / len(marks)
        averages[name] = round(avg, 2)
    return averages


def find_top_performer(averages):
    # Get student with the highest average
    top_student = max(averages, key=averages.get)
    return top_student


# Example Input
students = {
    "John": [85, 78, 92],
    "Alice": [88, 79, 95],
    "Bob": [70, 75, 80]
}

# Calculations
average_marks = calculate_average_marks(students)
top_performer = find_top_performer(average_marks)

# Output
print("Average Marks:", average_marks)
print(f'Top Performer: "{top_performer}"')
