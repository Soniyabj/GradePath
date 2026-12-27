from django.contrib import admin
from .models import Subject
admin.site.register(Subject, list_display=["user", "semester", "name", "credits", "grade"], list_filter=["semester", "grade"])
