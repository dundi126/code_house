import unittest
from student_management import StudentManagementSystem


class TestLevel4(unittest.TestCase):
    def test_create_course(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        self.assertTrue(s.add_course("Z"))
        self.assertEqual(s.get_course_students("Z"),set())
        self.assertFalse(s.add_course("Z"))
        self.assertFalse(s.add_course("  "))

    def test_enroll(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        self.assertTrue(s.enroll_student("A","X"))
        self.assertEqual(s.get_course_students("X"),{"A"})
        self.assertEqual(s.get_student_courses("A"),{"X"})
        self.assertFalse(s.enroll_student("A","X"))

    def test_invalid_enroll(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        self.assertFalse(s.enroll_student("Missing","X"))
        self.assertFalse(s.enroll_student("A","Missing"))
        self.assertEqual(s.get_course_counts(),{"X":0,"Y":0})

    def test_unenroll(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        self.assertTrue(s.unenroll_student("A","X"))
        self.assertFalse(s.unenroll_student("A","X"))
        self.assertFalse(s.unenroll_student("Missing","X"))
        self.assertEqual(s.get_student_courses("A"),set())

    def test_unknown_queries(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        self.assertIsNone(s.get_course_students("Missing"))
        self.assertIsNone(s.get_student_courses("Missing"))
        self.assertIsNone(s.get_common_students("X","Missing"))
        self.assertIsNone(s.get_unique_students(["X","Missing"]))

    def test_common_and_union(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        s.enroll_student("A","Y")
        s.enroll_student("B","Y")
        self.assertEqual(s.get_common_students("X","Y"),{"A"})
        self.assertEqual(s.get_common_students("X","X"),{"A"})
        self.assertEqual(s.get_unique_students(["X","Y","X"]),{"A","B"})
        self.assertEqual(s.get_unique_students([]),set())

    def test_copy(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        s.get_course_students("X").clear()
        s.get_student_courses("A").clear()
        s.get_common_students("X","X").clear()
        s.get_unique_students(["X"]).clear()
        self.assertEqual(s.get_course_students("X"),{"A"})
        self.assertEqual(s.get_student_courses("A"),{"X"})

    def test_transfer(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        self.assertTrue(s.transfer_student("A","X","Y"))
        self.assertEqual(s.get_course_students("X"),set())
        self.assertEqual(s.get_course_students("Y"),{"A"})
        self.assertEqual(s.get_student_courses("A"),{"Y"})

    def test_invalid_transfer_atomic(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        for source,dest in [("X","X"),("X","Missing"),("Y","X"),("Missing","Y")]:
            self.assertFalse(s.transfer_student("A",source,dest))
            self.assertEqual(s.get_student_courses("A"),{"X"})
        self.assertFalse(s.transfer_student("Missing","X","Y"))
        s.enroll_student("A","Y")
        self.assertFalse(s.transfer_student("A","X","Y"))
        self.assertEqual(s.get_student_courses("A"),{"X","Y"})

    def test_delete_course(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        s.add_grade("A","Math",90)
        self.assertTrue(s.delete_course("X"))
        self.assertFalse(s.delete_course("X"))
        self.assertEqual(s.get_student_courses("A"),set())
        self.assertEqual(s.get_grade("A","Math"),90)
        self.assertTrue(s.add_course("X"))
        self.assertEqual(s.get_course_students("X"),set())

    def test_delete_student(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        s.enroll_student("A","Y")
        s.add_grade("A","Math",90)
        s.delete_student("A")
        self.assertEqual(s.get_course_counts(),{"X":0,"Y":0})
        s.add_student("A","New",20)
        self.assertEqual(s.get_student_courses("A"),set())
        self.assertEqual(s.get_grades("A"),{})

    def test_update_preserves_enrollment(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        s.update_student("A","New",20)
        self.assertEqual(s.get_student_courses("A"),{"X"})

    def test_counts(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        s.enroll_student("B","X")
        self.assertEqual(s.get_course_counts(),{"X":2,"Y":0})
        s.unenroll_student("A","X")
        self.assertEqual(s.get_course_counts(),{"X":1,"Y":0})

    def test_independent_instances(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_course("X")
        s.add_course("Y")
        s.enroll_student("A","X")
        t=StudentManagementSystem()
        self.assertEqual(t.get_course_counts(),{})


if __name__ == "__main__":
    unittest.main()
