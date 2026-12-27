from django.contrib.auth.models import User
from django.test import TestCase
from .models import Subject
from .services import required_sgpa, summary

class GradeTests(TestCase):
    def setUp(self):
        self.a = User.objects.create_user("a", password="x")
        self.s = Subject.objects.create(user=self.a, semester=1, name="Maths", credits=4, grade="O")
        Subject.objects.create(user=self.a, semester=1, name="Physics", credits=4, grade="A")

    def test_maths(self):
        rows = Subject.objects.all()
        self.assertEqual(summary(rows)["cgpa"], 9.0)
        self.assertEqual(required_sgpa(rows, 9.0, 8), 9.0)

    def test_other_user_cannot_delete(self):
        self.client.force_login(User.objects.create_user("b", password="x"))
        self.assertEqual(self.client.post(f"/delete/{self.s.pk}/").status_code, 404)
