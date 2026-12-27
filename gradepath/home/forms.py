from django import forms
from .models import Subject

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ["semester", "name", "credits", "grade"]

    def clean(self):
        data = super().clean()
        clash = Subject.objects.filter(user=self.instance.user, semester=data.get("semester"),
                                       name=data.get("name")).exclude(pk=self.instance.pk)
        if clash.exists():
            raise forms.ValidationError("This subject is already in that semester. Edit it instead.")
        return data

class TargetForm(forms.Form):
    target = forms.FloatField(min_value=0, max_value=10, label="Target CGPA")
    remaining = forms.IntegerField(min_value=1, max_value=200, label="Credits left")
