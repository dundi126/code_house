students = {
    "S101": "Alex",
    "S102": "John",
    "S103": "David"
}

# 1. Add a student with ID S104 and name Mike.
# 2. Update John’s name to James.
# 3. Check whether S105 exists.
# 4. Retrieve S106 without raising an exception.
# 5. Delete S103 without raising an exception if the record does not exist.
# 6. Print all student IDs and names using a single loop.
# 7. Return the total number of students.

students['S104'] = 'Mike'

students["S102"] = "James"

if "S105" in students:
    print("Yes")

students.get("S106")

del students["S103"]

for student_id,name in students.items():
    print(student_id,name)

print(len(students))

students = {
    "S101": {
        "name": "Alex",
        "age": 23,
        "score": 85
    },
    "S102": {
        "name": "John",
        "age": 24,
        "score": 92
    },
    "S103": {
        "name": "David",
        "age": 22,
        "score": 78
    }
}

# 1. Add a new student S104, Mike, age 25, score 88.
# 2. Update Alex’s score to 95.
# 3. Retrieve John’s age.
# 4. Safely retrieve the record of a nonexistent student S105.
# 5. Print the names of students scoring above 80.
# 6. Calculate the average score of all students.
# 7. Find the name of the student with the highest score.
# 8. Create a list containing the IDs of students aged 23 or older.
# 9. Sort the students by score in descending order.
# 10. Sort the students by age in ascending order. If two students have the same age, sort them by name alphabetically.

students["S104"] = {
    "name" : "Mike",
    "age":25,
    "score" : 88
}

students["S101"]["score"] = 95

print(students["S102"]["age"])

if "S105" in students:
    print(students.get("S105"))

for student_id in students:
    if students[student_id]["score"] > 80:
        print(students[student_id]["name"])


for student in students.values():
    print(student)
    if student["score"] > 80:
        print(student["name"])



total = 0
for s_id in students:
    total += students[s_id]["score"]

total = sum( student["score"] for student in students.values())
print(total/len(students))


score_order = sorted(students.items(),key = lambda students:students[1]["score"], reverse=True )
print(score_order,score_order[0])

new_list = []

for student in students:
    if students[student]["age"] > 23:
        new_list.append(student)
print(new_list)

score_order_1 = sorted(students.items(),key = lambda students:(students[1]["age"],students[1]["name"]))
print(score_order_1)

employees = {
    "E101": {"name": "Alex", "salary": 75000, "age": 25},
    "E102": {"name": "John", "salary": 90000, "age": 28},
    "E103": {"name": "David", "salary": 75000, "age": 24},
    "E104": {"name": "Mike", "salary": 90000, "age": 26},
    "E105": {"name": "Bob", "salary": 60000, "age": 25},
    "E106": {"name": "Chris", "salary": 75000, "age": 25}
}


# 1. Sort employees by salary in descending order.
print(
    sorted(
        employees.items(),
        key = lambda employee:-employee[1]["salary"]
    )
)
# 2. Sort employees by name alphabetically.
print(
    sorted(
        employees.items(),
        key = lambda e:e[1]["name"],
    )
)
# 3. Find the youngest employee without sorting.
print(
    min(
        employees.items(),
        key = lambda e:e[1]["age"]
    )
)
# 4. Find the highest-paid employee without sorting. If salaries are equal, either employee is acceptable.
print(
    max(
        employees.items(),
        key=lambda e:e[1]['salary'],
    )
)

# 5. Sort employees by salary descending, then age ascending.

print(
    sorted(
        employees.items(),
        key = lambda e:(-e[1]["salary"], e[1]["age"])
    )
)

# 6. Sort employees by salary descending, then age ascending, then name alphabetically.
print(
    sorted(
        employees.items(),
        key = lambda e:(-e[1]["salary"], e[1]["age"], e[1]["name"])
    )
)
# 7. Return a list of employee IDs whose salary is at least $75,000.
return_list = [
    e_id
    for e_id, employee in employees.items()
    if employee["salary"] >= 75000
]
# 8. Return the names of the top three highest-paid employees, breaking salary ties alphabetically.
salary_order = sorted(
    employees.items(),
    key = lambda e:(-e[1]["salary"],e[1]["name"])
)
print(salary_order[:3])

top_names = [
    employee["name"]
    for e_id,employee in salary_order[0:3]
]
print(top_names)

courses = {
    "CS101": {"S101", "S102", "S103"},
    "CS102": {"S102", "S104", "S105"},
    "CS103": {"S101", "S103", "S105"}
}


# 1. Enroll student S106 in CS101.
courses["CS101"].add("S106")
# 2. Safely remove student S107 from CS102.
if "S107" in courses["CS102"]:
    courses["CS102"].remove("S107")
# 3. Check whether S104 is enrolled in CS102.
if "S104" in courses["CS102"]:
    print("True")
# 4. Find all students enrolled in both CS101 and CS102.
print(courses["CS101"] & courses["CS102"])
# 5. Find all unique students enrolled across all three courses.
print(courses["CS101"] | courses["CS102"] | courses["CS103"])
# 6. Find students enrolled in CS101 but not in CS103.
print(courses["CS101"] - courses["CS103"])
# 7. Find students enrolled in exactly one of CS101 and CS102.
print(courses["CS101"] ^ courses["CS102"])
# 8. Find all course IDs that student S101 is enrolled in.
course_id = [
    c_id 
    for c_id, students in courses.items()
    if "S101" in students
]
print(course_id)


roles = {
    "admin": {"read", "write", "delete", "manage_users"},
    "editor": {"read", "write"},
    "viewer": {"read"}
}

user_roles = {
    "U101": {"editor", "viewer"},
    "U102": {"admin"},
    "U103": {"viewer"}
}

required_permissions = {"read", "write"}

# 1. Find all effective permissions of U101 by combining the permissions from all their assigned roles. Use a loop so the logic works for any number of roles.
user_perm = set()
for role in user_roles["U101"]:
    user_perm |= roles[role]
print(user_perm)
# 2. Check whether U101 has all the required permissions.
print(required_permissions <= user_perm)
# 3. Find the permissions an admin has that an editor doesn’t.
print(roles['admin'] - roles['editor'])
# 4. Find the permissions common to an admin and an editor.
print(roles["admin"] & roles["editor"])
# 5. Check whether the editor’s permissions are entirely contained within the admin’s permissions.
print(roles["editor"] <= roles["admin"])
# 6. Find the permissions that U103 is missing from required_permissions.
print(required_permissions - roles[user_roles["U103"]])