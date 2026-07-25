def calculate_average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)p
avg = calculate_average([85, 90, 78, 92, 88])
print(f"the average marks are: {avg}")
