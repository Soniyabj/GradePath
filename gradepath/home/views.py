import csv, io
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import PercentageConverterForm, SubjectForm, TargetForm
from .models import Subject
from .services import cgpa_to_percentage, required_sgpa, summary

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("dashboard")
    return render(request, "registration/register.html", {"form": form})

@login_required
def dashboard(request, pk=None):
    mine = Subject.objects.filter(user=request.user)
    subject = get_object_or_404(mine, pk=pk) if pk else Subject(user=request.user)
    form = SubjectForm(request.POST or None, instance=subject)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Subject saved.")
        return redirect("dashboard")
    subjects = mine.all()
    data = summary(subjects)
    target = TargetForm(request.GET if "target" in request.GET else None)
    needed = None
    if target.is_valid():
        needed = required_sgpa(subjects, **target.cleaned_data)
    converter = PercentageConverterForm(request.GET if "convert_cgpa" in request.GET else None)
    converted_percentage = None
    if converter.is_valid():
        converted_percentage = cgpa_to_percentage(
            converter.cleaned_data["convert_cgpa"],
            converter.cleaned_data["percentage_offset"],
        )
    chart = {k: [s[k] for s in data["semesters"]] for k in ("number", "sgpa", "cgpa")}
    return render(request, "dashboard.html", {**data, "form": form, "target": target,
                  "needed": needed, "converter": converter,
                  "converted_percentage": converted_percentage, "chart": chart, "editing": pk})

@login_required
@require_POST
def delete(request, pk):
    get_object_or_404(Subject, pk=pk, user=request.user).delete()
    messages.success(request, "Subject deleted.")
    return redirect("dashboard")

@login_required
def export_csv(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="grades.csv"'
    out = csv.writer(response)
    out.writerow(["semester", "name", "credits", "grade"])
    for s in Subject.objects.filter(user=request.user):
        name = "'" + s.name if s.name.startswith(("=", "+", "-", "@")) else s.name
        out.writerow([s.semester, name, s.credits, s.grade])
    return response

@login_required
@require_POST
def import_csv(request):
    try:
        upload = request.FILES["file"]
        if upload.size > 100_000:
            raise ValueError("file is larger than 100 KB")
        rows = csv.DictReader(io.StringIO(upload.read().decode("utf-8-sig")))
        with transaction.atomic():   # all rows or none
            for line, row in enumerate(rows, start=2):
                old = Subject.objects.filter(user=request.user, semester=int(row["semester"]),
                                             name=row["name"].strip()).first()
                form = SubjectForm(row, instance=old or Subject(user=request.user))
                if not form.is_valid():
                    raise ValueError(f"line {line} is invalid")
                form.save()
        messages.success(request, "CSV imported.")
    except (KeyError, ValueError, AttributeError, csv.Error) as e:
        messages.error(request, f"Import failed, nothing was saved: {e}")
    return redirect("dashboard")
