employees = [
    ("Alice", 5000),
    ("David", 3000),
    ("Bob", 7000)
]

res = sorted(employees, key = lambda x: x[0], reverse = True)
print(res)

employees = [
    {"name": "Alice", "salary": 5000},
    {"name": "David", "salary": 3000},
    {"name": "Bob", "salary": 7000}
]

result = sorted(
    employees,
    key=lambda x: x['salary'],
    reverse=True
)
print(result)