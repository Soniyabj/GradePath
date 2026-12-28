from django.conf import settings

def gpa(subjects):
    credits = sum(s.credits for s in subjects)
    return round(sum(s.points for s in subjects) / credits, 2) if credits else 0


def cgpa_to_percentage(cgpa, offset=0.0):
    return round(min(100, max(0, (cgpa - offset) * 10)), 2)


def summary(subjects):
    subjects = list(subjects)
    sems = []
    for n in sorted({s.semester for s in subjects}):
        rows = [s for s in subjects if s.semester == n]
        sems.append({"number": n, "rows": rows, "sgpa": gpa(rows),
                     "cgpa": gpa([s for s in subjects if s.semester <= n])})
    cgpa = gpa(subjects)
    return {"semesters": sems, "cgpa": cgpa,
            "percentage": cgpa_to_percentage(cgpa, settings.PERCENT_OFFSET) if subjects else 0,
            "credits": sum(s.credits for s in subjects),
            "backlogs": sum(s.grade == "F" for s in subjects)}

def required_sgpa(subjects, target, remaining):
    subjects = list(subjects)
    done = sum(s.credits for s in subjects)
    return round((target * (done + remaining) - sum(s.points for s in subjects)) / remaining, 2)
