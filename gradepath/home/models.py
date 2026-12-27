from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

class Subject(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    semester = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(8)])
    name = models.CharField(max_length=120)
    credits = models.PositiveSmallIntegerField(validators=[MaxValueValidator(20)])
    grade = models.CharField(max_length=2, choices=[(g, g) for g in settings.GRADE_POINTS])

    class Meta:
        ordering = ["semester", "name"]
        constraints = [models.UniqueConstraint(fields=["user", "semester", "name"], name="one_subject_per_sem")]

    @property
    def points(self):
        return settings.GRADE_POINTS[self.grade] * self.credits
