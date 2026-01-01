from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .attendance import make_report
from .forms import SubjectForm

MAX_SUBJECTS = 12  # The session cookie can hold only about 4 KB.


def home(request):
    subjects = request.session.get("subjects", [])

    if request.method == "POST":
        form = SubjectForm(request.POST)
        if len(subjects) >= MAX_SUBJECTS:
            form.add_error(None, f"You can track {MAX_SUBJECTS} subjects. Remove one to add another.")
        if form.is_valid():
            # Saving a new list tells Django that the session changed.
            request.session["subjects"] = subjects + [form.cleaned_data]
            messages.success(request, f"{form.cleaned_data['name']} added.")
            # Redirecting stops a page refresh from adding the subject twice.
            return redirect("planner:home")
    else:
        form = SubjectForm()

    reports = [make_report(subject) for subject in subjects]
    return render(request, "planner/home.html", {"form": form, "reports": reports})


@require_POST
def remove_subject(request, position):
    subjects = request.session.get("subjects", [])
    if position < len(subjects):
        name = subjects[position]["name"]
        request.session["subjects"] = subjects[:position] + subjects[position + 1:]
        messages.success(request, f"{name} removed.")
    return redirect("planner:home")
