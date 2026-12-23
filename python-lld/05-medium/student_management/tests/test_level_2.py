import unittest
from student_management import StudentManagementSystem


class TestLevel2(unittest.TestCase):
    def test_empty_grades(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        self.assertEqual(s.get_grades("A"),{})
        self.assertIsNone(s.get_average_grade("A"))
        self.assertEqual(s.get_subjects("A"),[])

    def test_add_grade(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        self.assertTrue(s.add_grade("A","Math",90))
        self.assertEqual(s.get_grade("A","Math"),90)
        self.assertEqual(s.get_grades("A"),{"Math":90})

    def test_duplicate(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_grade("A","Math",90)
        self.assertFalse(s.add_grade("A","Math",80))
        self.assertEqual(s.get_grade("A","Math"),90)

    def test_boundaries(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        self.assertTrue(s.add_grade("A","Math",0))
        self.assertTrue(s.add_grade("A","Science",100))
        self.assertEqual(s.get_grade("A","Math"),0)
        self.assertEqual(s.get_average_grade("A"),50.0)

    def test_invalid_score(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        for score in (-1,101):
            self.assertFalse(s.add_grade("A","Math",score))
        self.assertEqual(s.get_grades("A"),{})

    def test_blank_subject(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        for subject in ("","  ","\t"):
            self.assertFalse(s.add_grade("A",subject,50))

    def test_unknown_student(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        self.assertFalse(s.add_grade("X","Math",90))
        self.assertIsNone(s.get_grades("X"))
        self.assertIsNone(s.get_grade("X","Math"))
        self.assertIsNone(s.get_average_grade("X"))
        self.assertEqual(s.get_subjects("X"),[])

    def test_update(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_grade("A","Math",90)
        self.assertTrue(s.update_grade("A","Math",80))
        self.assertEqual(s.get_grade("A","Math"),80)

    def test_invalid_update(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_grade("A","Math",90)
        self.assertFalse(s.update_grade("A","Math",101))
        self.assertFalse(s.update_grade("A","Science",80))
        self.assertFalse(s.update_grade("X","Math",80))
        self.assertEqual(s.get_grades("A"),{"Math":90})

    def test_remove(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_grade("A","Math",90)
        self.assertTrue(s.remove_grade("A","Math"))
        self.assertFalse(s.remove_grade("A","Math"))
        self.assertFalse(s.remove_grade("X","Math"))
        self.assertIsNone(s.get_grade("A","Math"))

    def test_average(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        for subject,score in [("Math",90),("Science",80),("Art",81)]:
            s.add_grade("A",subject,score)
        self.assertAlmostEqual(s.get_average_grade("A"),251/3)

    def test_sorted_subjects(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_grade("A","Science",80)
        s.add_grade("A","Art",90)
        self.assertEqual(s.get_subjects("A"),["Art","Science"])

    def test_copy(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_grade("A","Math",90)
        r=s.get_grades("A")
        r.clear()
        self.assertEqual(s.get_grade("A","Math"),90)

    def test_update_student_preserves_grades(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_grade("A","Math",90)
        s.update_student("A","Ali",24)
        self.assertEqual(s.get_grades("A"),{"Math":90})
        self.assertEqual(s.get_student("A"),{"name":"Ali","age":24})

    def test_delete_cleans_grades(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_grade("A","Math",90)
        s.delete_student("A")
        self.assertIsNone(s.get_grades("A"))
        s.add_student("A","New",20)
        self.assertEqual(s.get_grades("A"),{})

    def test_independent_students(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.add_grade("A","Math",90)
        self.assertEqual(s.get_grades("B"),{})


if __name__ == "__main__":
    unittest.main()
