from django.contrib.auth.models import User
from django.test import TestCase
from .models import Subject
from .services import cgpa_to_percentage, required_sgpa, summary

class GradeTests(TestCase):
    def setUp(self):
        self.a = User.objects.create_user("a", password="x")
        self.s = Subject.objects.create(user=self.a, semester=1, name="Maths", credits=4, grade="O")
        Subject.objects.create(user=self.a, semester=1, name="Physics", credits=4, grade="A")

    def test_maths(self):
        rows = Subject.objects.all()
        self.assertEqual(summary(rows)["cgpa"], 9.0)
        self.assertEqual(required_sgpa(rows, 9.0, 8), 9.0)

    def test_cgpa_percentage_conversion(self):
        self.assertEqual(cgpa_to_percentage(9.0, 0.0), 90.0)
        self.assertEqual(cgpa_to_percentage(9.0, 0.75), 82.5)
        self.assertEqual(cgpa_to_percentage(0.0, 0.75), 0)

    def test_cgpa_percentage_converter_page(self):
        self.client.force_login(self.a)
        response = self.client.get("/", {"convert_cgpa": "9", "percentage_offset": "0.75"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "82.5%")

    def test_other_user_cannot_delete(self):
        self.client.force_login(User.objects.create_user("b", password="x"))
        self.assertEqual(self.client.post(f"/delete/{self.s.pk}/").status_code, 404)
