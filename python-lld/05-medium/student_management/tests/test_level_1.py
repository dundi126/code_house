import unittest
from student_management import StudentManagementSystem


class TestLevel1(unittest.TestCase):
    def test_empty(self):
        s = StudentManagementSystem()
        self.assertEqual(s.get_student_count(), 0)
        self.assertEqual(s.get_all_student_ids(), [])
        self.assertFalse(s.student_exists("A"))
        self.assertIsNone(s.get_student("A"))

    def test_add(self):
        s = StudentManagementSystem()
        self.assertTrue(s.add_student("A", "Alex", 23))
        self.assertEqual(s.get_student("A"), {"name":"Alex","age":23})
        self.assertTrue(s.student_exists("A"))

    def test_duplicate(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        self.assertFalse(s.add_student("A","Other",99))
        self.assertEqual(s.get_student("A"), {"name":"Alex","age":23})
        self.assertEqual(s.get_student_count(),1)

    def test_invalid_id(self):
        s = StudentManagementSystem()
        for x in ("", "  ", "\t"):
            self.assertFalse(s.add_student(x,"Alex",23))
        self.assertEqual(s.get_student_count(),0)

    def test_invalid_name(self):
        s = StudentManagementSystem()
        for x in ("", "  ", "\t"):
            self.assertFalse(s.add_student("A",x,23))
        self.assertEqual(s.get_student_count(),0)

    def test_invalid_age(self):
        s = StudentManagementSystem()
        for x in (0,-1):
            self.assertFalse(s.add_student("A","Alex",x))
        self.assertEqual(s.get_student_count(),0)

    def test_update(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        self.assertTrue(s.update_student("A","Ali",24))
        self.assertEqual(s.get_student("A"), {"name":"Ali","age":24})

    def test_invalid_update(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        for name,age in [("",24),(" ",24),("Ali",0),("Ali",-1)]:
            self.assertFalse(s.update_student("A",name,age))
            self.assertEqual(s.get_student("A"),{"name":"Alex","age":23})

    def test_missing_update(self):
        s = StudentManagementSystem()
        self.assertFalse(s.update_student("A","Alex",23))
        self.assertEqual(s.get_student_count(),0)

    def test_delete(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        self.assertTrue(s.delete_student("A"))
        self.assertFalse(s.delete_student("A"))
        self.assertIsNone(s.get_student("A"))
        self.assertFalse(s.student_exists("A"))

    def test_reuse(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.delete_student("A")
        self.assertTrue(s.add_student("A","John",24))
        self.assertEqual(s.get_student("A"),{"name":"John","age":24})

    def test_sorted_ids(self):
        s = StudentManagementSystem()
        for x in ("S2","S10","S1"):
            s.add_student(x,"Alex",23)
        self.assertEqual(s.get_all_student_ids(),["S1","S10","S2"])
        self.assertEqual(s.get_student_count(),3)

    def test_copy(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        r=s.get_student("A")
        r["age"]=99
        self.assertEqual(s.get_student("A")["age"],23)
        ids=s.get_all_student_ids()
        ids.clear()
        self.assertEqual(s.get_all_student_ids(),["A"])

    def test_independent_instances(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        self.assertEqual(StudentManagementSystem().get_student_count(),0)

    def test_preserve_strings(self):
        s = StudentManagementSystem()
        self.assertTrue(s.add_student(" A "," Alex ",23))
        self.assertEqual(s.get_student(" A ")["name"]," Alex ")
        self.assertFalse(s.student_exists("A"))

    def test_count_after_delete(self):
        s = StudentManagementSystem()
        s.add_student("A","Alex",23)
        s.add_student("B","Bob",24)
        s.delete_student("A")
        self.assertEqual(s.get_student_count(),1)
        self.assertEqual(s.get_all_student_ids(),["B"])

    def test_case_sensitive(self):
        s = StudentManagementSystem()
        self.assertTrue(s.add_student("A","Alex",23))
        self.assertTrue(s.add_student("a","Alex",23))
        self.assertEqual(s.get_student_count(),2)

    def test_missing_delete(self):
        s = StudentManagementSystem()
        self.assertFalse(s.delete_student("X"))

    def test_missing_get(self):
        s = StudentManagementSystem()
        self.assertIsNone(s.get_student("X"))


if __name__ == "__main__":
    unittest.main()
