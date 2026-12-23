class StudentManagementSystem:
    def __init__(self):
        self.students = {}
        self.grader = {}
        self.course = {}

    def input_validation(self, id:str, name:str,age:int)->bool:
        if not name.strip():
            return False
        if age <= 0:
            return False
        if not id.strip():
            return False
        return True

    def grader_vlaidation(self, id:str, subject:str,score:int)->bool:
        if not id.strip():
            return False
        if not subject.strip():
            return False
        if score > 100 or score < 0:
            return False
        return True

            

    # LEVEL 1
    def add_student(self, student_id: str, name: str, age: int) -> bool:
        if student_id not in self.students and self.input_validation(student_id,name,age):
            self.students[student_id] = {"name":name, "age":age}
            self.grader[student_id] = {}
            return True
        return False

    def get_student(self, student_id: str) -> dict | None:
        if student_id not in self.students:
            return None
        return self.students.get(student_id).copy()

    def update_student(self, student_id: str, name: str, age: int) -> bool:
        if student_id in self.students and self.input_validation(student_id,name,age):
            self.students[student_id].update({"name":name,"age":age})
            return True
        return False

    def delete_student(self, student_id: str) -> bool:
        if student_id in self.students:
            del self.students[student_id]
            self.grader.pop(student_id)

            for students in self.course.values():
                students.discard(student_id)
            return True

        return False

    def student_exists(self, student_id: str) -> bool:
        return student_id in self.students

    def get_student_count(self) -> int:
        return len(self.students)

    def get_all_student_ids(self) -> list[str]:
        if not self.students:
            return []
        return sorted(
            s_id
            for s_id,student in self.students.items()
        )


    # LEVEL 2
    def add_grade(self, student_id: str, subject: str, score: int) -> bool:
        if student_id not in self.students:
            return False
        if subject in self.grader[student_id]:
            return False
        if not self.grader_vlaidation(student_id,subject,score):
            return False
        self.grader[student_id][subject] = score
        return True   

    def update_grade(self, student_id: str, subject: str, score: int) -> bool:
        if student_id not in self.students:
            return False
        if not self.grader_vlaidation(student_id,subject,score):
            return False
        if subject not in self.grader[student_id]:
            return False
        self.grader[student_id][subject] = score
        return True

    def remove_grade(self, student_id: str, subject: str) -> bool:
        if student_id not in self.grader:
            return False
        if subject not in self.grader[student_id]:
            return False
        del self.grader[student_id][subject]
        return True

    def get_grade(self, student_id: str, subject: str) -> int | None:
        if student_id not in self.grader:
            return None
        if subject not in self.grader[student_id]:
            return None
        return self.grader[student_id][subject]

    def get_grades(self, student_id: str) -> dict[str, int] | None:
        if student_id in self.grader:
            return self.grader[student_id].copy()
        return None

    def get_average_grade(self, student_id: str) -> float | None:
        if student_id not in self.grader:
            return None
        if not self.grader[student_id]:
            return None
        if student_id in self.grader:
            total = sum(
                self.grader[student_id].values()
            )
            return total / len(self.grader[student_id])
        return None

    def get_subjects(self, student_id: str) -> list[str]:
        if student_id not in self.grader:
            return []
        if not self.grader[student_id]:
            return []
        return sorted(
            self.grader[student_id]
        )


    # LEVEL 3
    def search_students(self, query: str) -> list[str]:
        return sorted(
            [
                s_id
                for s_id, student in self.students.items()
                if query.lower() in student["name"].lower()
            ]
        )

    def filter_students_by_age(self, min_age: int, max_age: int) -> list[str]:
        if min_age > max_age: return []
        return sorted([
            s_id
            for s_id,student in self.students.items()
            if min_age <= student["age"] <= max_age
        ])

    def get_top_students(self, limit: int) -> list[str]:
        if limit <= 0:
            return []
        order_list = {}
        for s_id,grades in self.grader.items():
            if not grades:
                continue
            order_list[s_id] = sum(grades.values())/len(grades)
        ranked = sorted(
            order_list.items(),
            key=lambda x:(-x[1],x[0])
        )
        return [s_id for s_id,score in ranked[:limit]]
        

    def get_subject_ranking(self, subject: str) -> list[str]:
        order_list = {}
        for s_id, grades in self.grader.items():
            if subject in grades:
                order_list[s_id] = grades[subject]
        ranked = sorted(
            order_list.items(),
            key= lambda x: (-x[1],x[0])
        )
        return [s_id for s_id,score in ranked]

    def get_subject_average(self, subject: str) -> float | None:
        count = 0
        total = 0
        for s_id,grades in self.grader.items():
            if subject in grades:
                total += grades[subject]
                count += 1

        if count == 0: return None
        return total/count

    def get_grade_distribution(self, subject: str) -> dict[int, int]:
        res = {}
        for s_id,grades in self.grader.items():
            if subject in grades:
                if grades[subject] in res:
                    res[grades[subject]] += 1
                else:
                    res[grades[subject]] = 1
        return res

    def get_subject_counts(self) -> dict[str, int]:
        res = {}
        for grades in self.grader.values():
            for subject in grades:
                if subject in res:
                    res[subject] += 1
                else:
                    res[subject] = 1
        return res


    # LEVEL 4
    def add_course(self, course_id: str) -> bool:
        if not course_id.strip():
            return False
        if course_id in self.course:
            return False
        self.course[course_id] = set()
        return True
        

    def delete_course(self, course_id: str) -> bool:
        if course_id not in self.course:
            return False
        del self.course[course_id]
        return True

    def enroll_student(self, student_id: str, course_id: str) -> bool:
        if not student_id.strip() or not course_id.strip():
            return False
        if student_id not in self.students:
            return False
        if course_id not in self.course:
            return False
        if student_id in self.course[course_id]:
            return False
        self.course[course_id].add(student_id)
        return True

    def unenroll_student(self, student_id: str, course_id: str) -> bool:
        if not student_id.strip() or not course_id.strip():
            return False
        if student_id not in self.students:
            return False
        if course_id not in self.course:
            return False
        if student_id not in self.course[course_id]:
            return False
        self.course[course_id].remove(student_id)
        return True
                

    def get_course_students(self, course_id: str) -> set[str] | None:
        if not course_id.strip():
            return None
        if course_id not in self.course:
            return None
        return self.course[course_id].copy()

    def get_student_courses(self, student_id: str) -> set[str] | None:
        if not student_id.strip():
            return None
        if student_id not in self.students:
            return None
        return {
            c_id
            for c_id,students in self.course.items()
            if student_id in students
        }
        

    def get_common_students(self, course_a: str, course_b: str) -> set[str] | None:
        if not course_a.strip() or not course_b.strip():
            return None
        if course_a not in self.course or course_b not in self.course:
            return None

        return self.course[course_a] & self.course[course_b]

    def get_unique_students(self, course_ids: list[str]) -> set[str] | None:
        res = set()
        for course_id in course_ids:
            if not course_id.strip() or course_id not in self.course:
                return None
            res |= self.course[course_id]
        return res
        

    def transfer_student(self, student_id: str, from_course: str, to_course: str) -> bool:
        if not student_id.strip() or not from_course.strip() or not to_course.strip():
            return False
        if student_id not in self.students:
            return False
        if from_course not in self.course or to_course not in self.course:
            return False
        if student_id not in self.course[from_course]:
            return False
        if student_id in self.course[to_course]:
            return False
        self.course[to_course].add(student_id)
        self.course[from_course].remove(student_id)
        return True

    def get_course_counts(self) -> dict[str, int]:
        res = {}

        for c_id,students in self.course.items():
            if c_id not in res:
                res[c_id] = len(students)

        return res



