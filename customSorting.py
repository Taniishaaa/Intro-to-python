employees = [
    {"name": "Ajay", "age": 22, "salary": 25000},
    {"name": "Rahul", "age": 25, "salary": 40000},
    {"name": "Kiran", "age": 21, "salary": 30000}
]

# Sort by salary (descending)
salary_sorted = sorted(employees, key=lambda x: x["salary"], reverse=True)

# Sort by age, then salary
age_salary_sorted = sorted(employees, key=lambda x: (x["age"], x["salary"]))

# Dynamic sort (user-defined key)
sort_key = "name"
dynamic_sorted = sorted(employees, key=lambda x: x[sort_key])

print("Sorted by Salary (Desc):", salary_sorted)
print("Sorted by Age then Salary:", age_salary_sorted)
print("Dynamically Sorted by", sort_key, ":", dynamic_sorted)
