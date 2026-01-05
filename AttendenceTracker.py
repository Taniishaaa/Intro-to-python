attendance = [
    ("Ajay", "2026-01-01", "Present"),
    ("Ajay", "2026-01-02", "Absent"),
    ("Ajay", "2026-01-03", "Present"),
    ("Rahul", "2026-01-01", "Present"),
    ("Rahul", "2026-01-02", "Present")
]

records = {}

# Build attendance record
for name, date, status in attendance:
    records.setdefault(name, []).append(status)

# Calculate attendance & streaks
for student, logs in records.items():
    total = len(logs)
    present_days = logs.count("Present")
    percentage = (present_days / total) * 100

    # Longest present streak
    max_streak = 0
    current = 0
    for status in logs:
        if status == "Present":
            current += 1
            max_streak = max(max_streak, current)
        else:
            current = 0

    print(f"\nStudent: {student}")
    print("Attendance %:", round(percentage, 2))
    print("Longest Present Streak:", max_streak)

    if percentage < 75:
        print("Low Attendance")
