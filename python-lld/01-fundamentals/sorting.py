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

employees = [
    ("David", 5000),
    ("Alice", 5000),
    ("Bob", 7000),
    ("Charlie", 3000)
]

result = sorted(
    employees,
    key=lambda x: (-x[1], x[0]),
)
print(result)


transactions = [
    {"id": "T1", "amount": 500, "type": "deposit", "status": "success"},
    {"id": "T2", "amount": 200, "type": "withdraw", "status": "success"},
    {"id": "T3", "amount": 800, "type": "deposit", "status": "failed"},
    {"id": "T4", "amount": 1000, "type": "deposit", "status": "success"},
    {"id": "T5", "amount": 300, "type": "withdraw", "status": "success"}
]



sorted_transactions = sorted(
    transactions,
    key=lambda x: (x['amount'])
)
minValue = sorted_transactions[0]['amount']
print(minValue)

employees = [
    {"id": "E1", "name": "John", "score": 85, "experience": 3, "active": True},
    {"id": "E2", "name": "Alice", "score": 95, "experience": 2, "active": True},
    {"id": "E3", "name": "Bob", "score": 95, "experience": 5, "active": True},
    {"id": "E4", "name": "David", "score": 98, "experience": 4, "active": False},
    {"id": "E5", "name": "Charlie", "score": 95, "experience": 5, "active": True},
    {"id": "E6", "name": "Emma", "score": 80, "experience": 6, "active": True}
]

def rank_employees(
    employees: list[dict],
    k: int
) -> list[str]:

    if k <= 0: return []

    active_employees = [
        employee for employee in employees if employee['active']
    ]
    res = sorted(
        active_employees,
        key=lambda x: (x['score'], x['experience'], x['name']),
        reverse=True
    )

    return [x['id'] for x in res[:k]]