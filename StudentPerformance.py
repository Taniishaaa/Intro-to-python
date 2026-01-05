students = [
    ("Ajay", [78, 85, 90]),
    ("Kumar", [65, 70, 60]),
    ("Rahul", [88, 92, 95])
]

results = {}
topper = ""
highest_avg = 0

for name, marks in students:
    avg = round(sum(marks) / len(marks), 2)

    if avg >= 85:
        status = "Distinction"
    elif avg >= 50:
        status = "Pass"
    else:
        status = "Fail"

    results[name] = {"average": avg, "status": status}

    if avg > highest_avg:
        highest_avg = avg
        topper = name

print("\nStudent Performance:")
for student, data in results.items():
    print(student, "->", data)

print("\nTopper:", topper)
