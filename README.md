# Day 1: Attendance planner

Tells a student how many classes they can miss, or how many they must attend,
to keep the attendance their college requires (75% by default).

**Level:** beginner. **Uses:** Python, Django, HTML, CSS.

## Run it

Double-click `start.bat`. Or, in a terminal in this folder:

```
pip install -r requirements.txt
python manage.py runserver
```

Open http://127.0.0.1:8000/. Run the tests with `python manage.py test`.

## What you practise

- How a request travels: `config/urls.py` → `planner/urls.py` → `planner/views.py` → `home.html`
- A Django form with its own check (`clean` in `forms.py`)
- Sessions: remembering a visitor's list without a database or login
- Redirect after POST, so refreshing the page does not add a subject twice
- Keeping calculations in their own file (`attendance.py`) so they are easy to test

## Be ready to explain

1. Why does removing a subject use POST and not a normal link?
2. What does `{% csrf_token %}` protect against?
3. Why does `attendance.py` use whole numbers and not `0.75`?
4. Where is the subject list stored, and why is it limited to 12 subjects?

## Try it yourself

- Add an "Edit" button to a subject.
- Ask how many classes are left this term, and warn when the target can't be reached.

Built with AI assistance (Claude).
