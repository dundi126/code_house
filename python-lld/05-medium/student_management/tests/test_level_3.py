import unittest
from student_management import StudentManagementSystem


class TestLevel3(unittest.TestCase):
    def test_search(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        self.assertEqual(s.search_students("AL"),["A","C"])
        self.assertEqual(s.search_students(""),["A","B","C","D"])
        self.assertEqual(s.search_students("missing"),[])

    def test_age_filter(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        self.assertEqual(s.filter_students_by_age(23,24),["A","B","C"])
        self.assertEqual(s.filter_students_by_age(25,23),[])
        self.assertEqual(s.filter_students_by_age(23,23),["A","C"])

    def test_top(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        self.assertEqual(s.get_top_students(2),["A","B"])
        self.assertEqual(s.get_top_students(99),["A","B","C"])
        self.assertEqual(s.get_top_students(0),[])
        self.assertEqual(s.get_top_students(-1),[])

    def test_subject_ranking(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        self.assertEqual(s.get_subject_ranking("Math"),["A","B","C"])
        self.assertEqual(s.get_subject_ranking("Unknown"),[])

    def test_subject_average(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        self.assertAlmostEqual(s.get_subject_average("Math"),260/3)
        self.assertIsNone(s.get_subject_average("Unknown"))

    def test_distribution(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        self.assertEqual(s.get_grade_distribution("Math"),{90:2,80:1})
        self.assertEqual(s.get_grade_distribution("Unknown"),{})

    def test_subject_counts(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        self.assertEqual(s.get_subject_counts(),{"Math":3,"Art":2})

    def test_updates_reflected(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        s.update_grade("C","Math",100)
        self.assertEqual(s.get_subject_ranking("Math"),["C","A","B"])
        self.assertEqual(s.get_top_students(1),["A"])

    def test_deletion_reflected(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        s.delete_student("A")
        self.assertEqual(s.get_subject_counts(),{"Math":2,"Art":1})
        self.assertEqual(s.get_top_students(10),["B","C"])

    def test_empty_system(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        s=StudentManagementSystem()
        self.assertEqual(s.search_students(""),[])
        self.assertEqual(s.get_top_students(3),[])
        self.assertEqual(s.get_subject_counts(),{})
        self.assertIsNone(s.get_subject_average("Math"))

    def test_zero_score_ranked(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        s.add_grade("D","Math",0)
        self.assertEqual(s.get_top_students(10),["A","B","C","D"])

    def test_last_subject_removed(self):
        s = StudentManagementSystem()
        for sid,name,age in [("C","Alice",23),("B","Bob",24),("A","Alex",23),("D","Dan",25)]:
            s.add_student(sid,name,age)
        for sid,subject,score in [("A","Math",90),("B","Math",90),("C","Math",80),("A","Art",90),("C","Art",80)]:
            s.add_grade(sid,subject,score)
        s.remove_grade("A","Art")
        s.remove_grade("C","Art")
        self.assertEqual(s.get_subject_counts(),{"Math":3})


if __name__ == "__main__":
    unittest.main()
