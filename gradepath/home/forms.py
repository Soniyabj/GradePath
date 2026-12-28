from django import forms
from .models import Subject

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ["semester", "name", "credits", "grade"]
        widgets = {
            "semester": forms.NumberInput(attrs={"class": "form-control gp-input"}),
            "name": forms.TextInput(attrs={"class": "form-control gp-input"}),
            "credits": forms.NumberInput(attrs={"class": "form-control gp-input"}),
            "grade": forms.Select(attrs={"class": "form-select gp-input"}),
        }

    def clean(self):
        data = super().clean()
        clash = Subject.objects.filter(user=self.instance.user, semester=data.get("semester"),
                                       name=data.get("name")).exclude(pk=self.instance.pk)
        if clash.exists():
            raise forms.ValidationError("This subject is already in that semester. Edit it instead.")
        return data

class TargetForm(forms.Form):
    target = forms.FloatField(min_value=0, max_value=10, label="Target CGPA", widget=forms.NumberInput(attrs={"class": "form-control gp-input"}))
    remaining = forms.IntegerField(min_value=1, max_value=200, label="Credits left", widget=forms.NumberInput(attrs={"class": "form-control gp-input"}))


class PercentageConverterForm(forms.Form):
    convert_cgpa = forms.FloatField(min_value=0, max_value=10, label="CGPA", widget=forms.NumberInput(attrs={"class": "form-control gp-input", "step": "0.01"}))
    percentage_offset = forms.TypedChoiceField(
        choices=((0.0, "Standard - offset 0.0"), (0.75, "VTU-style - offset 0.75")),
        coerce=float,
        initial=0.0,
        label="Conversion rule",
        widget=forms.Select(attrs={"class": "form-select gp-input"}),
    )
